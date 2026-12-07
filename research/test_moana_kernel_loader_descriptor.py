"""A leased generation owns its validated ABI table and kernel name."""
import ctypes
import gc
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from moana_kernel_loader import KernelError, KernelManager, KernelV1, RunFn, SelfTestFn
from test_moana_kernel_loader import FakeLibrary


class DescriptorSnapshotTests(unittest.TestCase):
    def manager(self, libraries):
        return KernelManager(
            library_loader=lambda path: libraries[path],
            manifest_verifier=lambda path: path in libraries,
        )

    def test_active_descriptor_does_not_alias_exported_fields(self):
        library = FakeLibrary("original-generation")
        manager = self.manager({"one": library})
        manager.swap("one")
        replacement = RunFn(lambda _context: -73)
        replacement_test = SelfTestFn(lambda: -74)
        library._api.run = replacement
        library._api.self_test = replacement_test
        library._api.name = b"changed-generation"
        library._api.abi_version = 99
        library._api.struct_size = 0
        with manager.lease() as handle:
            self.assertEqual(handle.api.abi_version, 1)
            self.assertEqual(handle.api.struct_size, ctypes.sizeof(KernelV1))
            self.assertEqual(handle.api.name, b"original-generation")
            self.assertEqual(handle.api.self_test(), 0)
            self.assertEqual(handle.run(b"a\0b"), b"a\0b")
        self.assertEqual(manager.current_name, "original-generation")
        self.assertEqual(manager.activation_epoch, 1)

    def test_name_storage_is_owned_by_snapshot(self):
        library = FakeLibrary("unused")
        name_storage = ctypes.create_string_buffer(b"owned-original")
        library._api.name = ctypes.cast(name_storage, ctypes.c_char_p)
        manager = self.manager({"one": library})
        manager.swap("one")
        with manager.lease() as handle:
            original_address = ctypes.addressof(name_storage)
            snapshot_address = ctypes.cast(
                ctypes.byref(handle.api, KernelV1.name.offset),
                ctypes.POINTER(ctypes.c_void_p),
            ).contents.value
            self.assertNotEqual(snapshot_address, original_address)
            name_storage.value = b"now-modified"
            library._api.name = None
            del name_storage
            gc.collect()
            self.assertEqual(handle.api.name, b"owned-original")
            self.assertEqual(handle.name, "owned-original")
            self.assertEqual(handle.run(b"still-live"), b"still-live")

    def test_self_test_descriptor_mutations_preserve_active_and_rollback(self):
        libraries = {"old": FakeLibrary("old"), "current": FakeLibrary("current")}
        manager = self.manager(libraries)
        manager.swap("old")
        manager.swap("current")
        replacement = RunFn(lambda _context: -77)
        replacement_test = SelfTestFn(lambda: 0)
        mutations = {
            "version": lambda api: setattr(api, "abi_version", 99),
            "size": lambda api: setattr(api, "struct_size", 0),
            "name-pointer": lambda api: setattr(api, "name", b"different-name"),
            "run-address": lambda api: setattr(api, "run", replacement),
            "null-run": lambda api: setattr(api, "run", RunFn()),
            "self-test-address": lambda api: setattr(api, "self_test", replacement_test),
        }
        for label, mutate in mutations.items():
            with self.subTest(field=label):
                candidate = FakeLibrary("candidate")

                def self_test(candidate=candidate, mutate=mutate):
                    mutate(candidate._api)
                    return 0

                candidate._self_test_callback = SelfTestFn(self_test)
                candidate._api.self_test = candidate._self_test_callback
                libraries[label] = candidate
                with self.assertRaisesRegex(KernelError, "descriptor changed"):
                    manager.swap(label)
                self.assertEqual(manager.current_name, "current")
                self.assertEqual(manager.activation_epoch, 2)
                self.assertTrue(manager.rollback_available)
                self.assertEqual(manager.retired_count, 0)
                self.assertEqual(manager.run(b"still-current"), b"still-current")
        self.assertEqual(manager.rollback(expected_epoch=2), "old")
        self.assertEqual(manager.run(b"restored"), b"restored")

    def test_self_test_in_place_name_change_is_rejected(self):
        candidate = FakeLibrary("unused")
        name_storage = ctypes.create_string_buffer(b"original-name")
        candidate._api.name = ctypes.cast(name_storage, ctypes.c_char_p)

        def self_test():
            name_storage.value = b"changed-name"
            return 0

        candidate._self_test_callback = SelfTestFn(self_test)
        candidate._api.self_test = candidate._self_test_callback
        manager = self.manager({"bad": candidate})
        with self.assertRaisesRegex(KernelError, "name changed"):
            manager.swap("bad")
        self.assertIsNone(manager.current_name)
        self.assertEqual(manager.activation_epoch, 0)
        self.assertFalse(manager.rollback_available)

    def test_old_lease_and_rollback_keep_original_entrypoint(self):
        old_library = FakeLibrary("old")
        manager = self.manager({"old": old_library, "new": FakeLibrary("new")})
        manager.swap("old")
        replacement = RunFn(lambda _context: -81)
        with manager.lease() as old:
            manager.swap("new")
            old_library._api.run = replacement
            old_library._api.name = b"not-old"
            self.assertEqual(old.run(b"leased"), b"leased")
            self.assertEqual(manager.rollback(expected_epoch=2), "old")
            self.assertEqual(manager.run(b"rollback"), b"rollback")
            self.assertEqual(old.api.name, b"old")
        self.assertEqual(manager.retired_count, 0)


NATIVE_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef struct {
    uint32_t abi_version, flags;
    const uint8_t *input_ptr;
    uint64_t input_len;
    uint8_t *output_ptr;
    uint64_t output_capacity;
    uint64_t *output_len;
} Context;
typedef struct {
    uint32_t abi_version, struct_size;
    const char *name;
    int32_t (*self_test)(void);
    int32_t (*run)(const Context *);
} Api;
static int32_t self_test(void);
static int32_t identity(const Context *ctx) {
    if (ctx->input_len > ctx->output_capacity) return -5;
    memcpy(ctx->output_ptr, ctx->input_ptr, (size_t)ctx->input_len);
    *ctx->output_len = ctx->input_len;
    return 0;
}
static int32_t failed(const Context *ctx) { (void)ctx; return -73; }
static Api api = {1, sizeof(Api), NULL, self_test, identity};
static char *owned_name = NULL;
#ifndef MUTATE_DURING_SELF_TEST
#define MUTATE_DURING_SELF_TEST 0
#endif
static int change_during_self_test = MUTATE_DURING_SELF_TEST;
static int32_t self_test(void) {
    if (change_during_self_test) api.run = failed;
    return 0;
}
const Api *moana_kernel_v1(void) {
    if (!owned_name) {
        owned_name = malloc(32);
        if (!owned_name) return NULL;
        strcpy(owned_name, "native-original");
        api.name = owned_name;
    }
    return &api;
}
void mutate_exported_descriptor(void) {
    api.run = failed;
    memset(owned_name, 'x', strlen(owned_name));
    free(owned_name);
    owned_name = NULL;
    api.name = NULL;
}
void set_self_test_mutation(void) { change_during_self_test = 1; }
"""


@unittest.skipUnless(shutil.which("cc") and sys.platform == "linux" and hasattr(os, "memfd_create"),
                     "native descriptor fixture requires cc and Linux memfd")
class NativeDescriptorSnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.directory.cleanup)
        cls.root = Path(cls.directory.name)
        source = cls.root / "descriptor.c"
        source.write_text(NATIVE_SOURCE)
        cls.template = cls.root / "descriptor.so"
        subprocess.run(
            [shutil.which("cc"), "-shared", "-fPIC", "-O2", str(source), "-o", str(cls.template)],
            check=True, capture_output=True, timeout=30,
        )
        cls.mutating_template = cls.root / "mutating-descriptor.so"
        subprocess.run(
            [shutil.which("cc"), "-shared", "-fPIC", "-O2", "-DMUTATE_DURING_SELF_TEST=1",
             str(source), "-o", str(cls.mutating_template)],
            check=True, capture_output=True, timeout=30,
        )

    def copied_library(self, name):
        path = self.root / (name + ".so")
        shutil.copyfile(self.template, path)
        return str(path)

    def test_native_freed_name_and_changed_table_do_not_change_rollback(self):
        old_path = self.copied_library("old")
        new_path = self.copied_library("new")
        approved_digest = hashlib.sha256(self.template.read_bytes()).hexdigest()
        manager = KernelManager(native_artifact_verifier=lambda identity: identity.sha256 == approved_digest)
        manager.swap(old_path)
        with manager.lease() as old:
            # Mutate the actual sealed loaded generation, not a second mapping
            # subsequently opened from the original pathname.
            control = old.library
            control.mutate_exported_descriptor.argtypes = []
            control.mutate_exported_descriptor.restype = None
            control.mutate_exported_descriptor()
            self.assertEqual(old.api.name, b"native-original")
            self.assertEqual(old.run(b"before\0swap"), b"before\0swap")
            manager.swap(new_path)
            self.assertEqual(old.run(b"leased\0old"), b"leased\0old")
            self.assertEqual(manager.rollback(expected_epoch=2), "native-original")
            self.assertEqual(manager.run(b"rolled\0back"), b"rolled\0back")
        self.assertEqual(manager.retired_count, 0)

    def test_native_self_test_cannot_replace_validated_run(self):
        candidate_path = str(self.mutating_template)
        approved_digest = hashlib.sha256(self.mutating_template.read_bytes()).hexdigest()
        manager = KernelManager(native_artifact_verifier=lambda identity: identity.sha256 == approved_digest)
        with self.assertRaisesRegex(KernelError, "descriptor changed"):
            manager.swap(candidate_path)
        self.assertIsNone(manager.current_name)
        self.assertEqual(manager.activation_epoch, 0)


if __name__ == "__main__":
    unittest.main()
