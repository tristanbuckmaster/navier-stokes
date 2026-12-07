const std = @import("std");

pub const abi_version: u32 = 1;
pub const max_parallel_jobs_per_plugin: u8 = 1;
pub const max_wall_clock_seconds: u32 = 3600;

pub const ModuleState = enum {
    active,
    quiescing,
    drained,
    candidate_loaded,
    verified,
    smoke_tested,
    switched,
    rollback_window,
    retired,
};

pub const SwapError = error{
    InvalidTransition,
    ActiveCallsRemain,
    ActiveLeasesRemain,
};

pub const Architecture = enum {
    aarch64_linux,
    x86_64_linux,
};

/// Content-addressed plugin metadata. The manifest is not itself an
/// authorization token: a trusted control plane must authenticate its
/// signature and bind it to a fenced task lease before loading code.
pub const PluginManifest = struct {
    name: []const u8,
    version: []const u8,
    abi: u32,
    architecture: Architecture,
    module_sha256: [32]u8,
    source_git_revision: []const u8,
    input_schema_version: u32,
    output_schema_version: u32,
    deterministic: bool,
    capabilities: u64,
    cpu_quota_pct: u8,
    memory_limit_pct: u8,
    max_parallel_jobs: u8,
    wall_clock_seconds: u32,
};

fn tokenChar(c: u8) bool {
    return (c >= 'a' and c <= 'z') or
        (c >= 'A' and c <= 'Z') or
        (c >= '0' and c <= '9') or
        c == '-' or c == '_' or c == '.';
}

fn validToken(value: []const u8) bool {
    if (value.len == 0) return false;
    for (value) |c| {
        if (!tokenChar(c)) return false;
    }
    return true;
}

fn hexChar(c: u8) bool {
    return (c >= '0' and c <= '9') or
        (c >= 'a' and c <= 'f') or
        (c >= 'A' and c <= 'F');
}

fn validGitRevision(revision: []const u8) bool {
    if (revision.len != 40 and revision.len != 64) return false;
    for (revision) |c| {
        if (!hexChar(c)) return false;
    }
    return true;
}

fn allZero(bytes: []const u8) bool {
    for (bytes) |byte| {
        if (byte != 0) return false;
    }
    return true;
}

/// Verify the immutable bytes against the SHA-256 pinned in the manifest.
/// This checks content identity, not publisher authenticity.
pub fn verifyArtifactSha256(expected: [32]u8, artifact: []const u8) bool {
    var actual: [32]u8 = undefined;
    std.crypto.hash.sha2.Sha256.hash(artifact, &actual, .{});
    return std.mem.eql(u8, actual[0..], expected[0..]);
}

/// Structural and host-policy validation. The caller supplies budgets from
/// the admitted host/lease; plugin-declared budgets cannot raise those caps.
pub fn validatePlugin(
    manifest: PluginManifest,
    host_abi: u32,
    host_architecture: Architecture,
    allowed_capabilities: u64,
    host_cpu_quota_pct: u8,
    host_memory_limit_pct: u8,
    require_deterministic: bool,
) bool {
    return validToken(manifest.name) and
        validToken(manifest.version) and
        manifest.abi == host_abi and
        manifest.architecture == host_architecture and
        !allZero(manifest.module_sha256[0..]) and
        validGitRevision(manifest.source_git_revision) and
        manifest.input_schema_version > 0 and
        manifest.output_schema_version > 0 and
        (!require_deterministic or manifest.deterministic) and
        (manifest.capabilities & ~allowed_capabilities) == 0 and
        manifest.cpu_quota_pct > 0 and
        manifest.cpu_quota_pct <= host_cpu_quota_pct and
        manifest.memory_limit_pct > 0 and
        manifest.memory_limit_pct <= host_memory_limit_pct and
        manifest.max_parallel_jobs == max_parallel_jobs_per_plugin and
        manifest.wall_clock_seconds > 0 and
        manifest.wall_clock_seconds <= max_wall_clock_seconds;
}

/// Combined metadata and byte-integrity check. A true result is still only a
/// preflight result; it does not replace signature, identity, route or lease
/// verification by the trusted control plane.
pub fn validatePluginArtifact(
    manifest: PluginManifest,
    host_abi: u32,
    host_architecture: Architecture,
    allowed_capabilities: u64,
    host_cpu_quota_pct: u8,
    host_memory_limit_pct: u8,
    require_deterministic: bool,
    artifact: []const u8,
) bool {
    return validatePlugin(
        manifest,
        host_abi,
        host_architecture,
        allowed_capabilities,
        host_cpu_quota_pct,
        host_memory_limit_pct,
        require_deterministic,
    ) and verifyArtifactSha256(manifest.module_sha256, artifact);
}

/// Advance one step in the hot-swap state machine. The old module remains
/// resident until calls and task leases have both drained and the rollback
/// window has closed.
pub fn advance(
    current: ModuleState,
    next: ModuleState,
    active_calls: usize,
    active_leases: usize,
) SwapError!ModuleState {
    const allowed = switch (current) {
        .active => next == .quiescing,
        .quiescing => next == .drained,
        .drained => next == .candidate_loaded,
        .candidate_loaded => next == .verified,
        .verified => next == .smoke_tested,
        .smoke_tested => next == .switched,
        .switched => next == .rollback_window,
        .rollback_window => next == .retired,
        .retired => false,
    };
    if (!allowed) return error.InvalidTransition;

    if ((current == .quiescing and next == .drained) or
        (current == .rollback_window and next == .retired))
    {
        if (active_calls != 0) return error.ActiveCallsRemain;
        if (active_leases != 0) return error.ActiveLeasesRemain;
    }
    return next;
}

/// Roll back to the prior known-good module only when no call or task lease
/// can still reference the candidate module.
pub fn rollback(
    current: ModuleState,
    active_calls: usize,
    active_leases: usize,
) SwapError!ModuleState {
    const candidate_was_loaded = switch (current) {
        .candidate_loaded, .verified, .smoke_tested, .switched, .rollback_window => true,
        else => false,
    };
    if (!candidate_was_loaded) return error.InvalidTransition;
    if (active_calls != 0) return error.ActiveCallsRemain;
    if (active_leases != 0) return error.ActiveLeasesRemain;
    return .active;
}

const test_sha256_abc = [_]u8{
    0xba, 0x78, 0x16, 0xbf, 0x8f, 0x01, 0xcf, 0xea,
    0x41, 0x41, 0x40, 0xde, 0x5d, 0xae, 0x22, 0x23,
    0xb0, 0x03, 0x61, 0xa3, 0x96, 0x17, 0x7a, 0x9c,
    0xb4, 0x10, 0xff, 0x61, 0xf2, 0x00, 0x15, 0xad,
};

fn testManifest() PluginManifest {
    return .{
        .name = "ns-dss-kernel",
        .version = "1.0.0",
        .abi = abi_version,
        .architecture = .aarch64_linux,
        .module_sha256 = test_sha256_abc,
        .source_git_revision = "0123456789abcdef0123456789abcdef01234567",
        .input_schema_version = 1,
        .output_schema_version = 1,
        .deterministic = true,
        .capabilities = 0b0011,
        .cpu_quota_pct = 20,
        .memory_limit_pct = 30,
        .max_parallel_jobs = 1,
        .wall_clock_seconds = 3600,
    };
}

test "hot swap drains active calls and task leases before loading or retiring" {
    try std.testing.expectError(
        error.InvalidTransition,
        advance(.active, .candidate_loaded, 0, 0),
    );
    try std.testing.expectError(
        error.ActiveCallsRemain,
        advance(.quiescing, .drained, 1, 0),
    );
    try std.testing.expectError(
        error.ActiveLeasesRemain,
        advance(.quiescing, .drained, 0, 1),
    );
    try std.testing.expectEqual(
        ModuleState.drained,
        try advance(.quiescing, .drained, 0, 0),
    );
    try std.testing.expectError(
        error.ActiveCallsRemain,
        advance(.rollback_window, .retired, 1, 0),
    );
    try std.testing.expectError(
        error.ActiveLeasesRemain,
        advance(.rollback_window, .retired, 0, 1),
    );
    try std.testing.expectEqual(
        ModuleState.retired,
        try advance(.rollback_window, .retired, 0, 0),
    );
}

test "rollback waits for calls and leases" {
    try std.testing.expectError(error.InvalidTransition, rollback(.active, 0, 0));
    try std.testing.expectError(error.ActiveCallsRemain, rollback(.switched, 1, 0));
    try std.testing.expectError(error.ActiveLeasesRemain, rollback(.switched, 0, 1));
    try std.testing.expectEqual(ModuleState.active, try rollback(.verified, 0, 0));
}

test "plugin manifest binds ABI, architecture, schemas, capabilities and host budgets" {
    const manifest = testManifest();
    try std.testing.expect(validatePlugin(
        manifest,
        abi_version,
        .aarch64_linux,
        0b0111,
        25,
        35,
        true,
    ));
    try std.testing.expect(!validatePlugin(
        manifest,
        abi_version + 1,
        .aarch64_linux,
        0b0111,
        25,
        35,
        true,
    ));
    try std.testing.expect(!validatePlugin(
        manifest,
        abi_version,
        .x86_64_linux,
        0b0111,
        25,
        35,
        true,
    ));
    try std.testing.expect(!validatePlugin(
        manifest,
        abi_version,
        .aarch64_linux,
        0b0001,
        25,
        35,
        true,
    ));
    try std.testing.expect(!validatePlugin(
        manifest,
        abi_version,
        .aarch64_linux,
        0b0111,
        15,
        35,
        true,
    ));
    try std.testing.expect(!validatePlugin(
        manifest,
        abi_version,
        .aarch64_linux,
        0b0111,
        25,
        25,
        true,
    ));

    var non_deterministic = manifest;
    non_deterministic.deterministic = false;
    try std.testing.expect(!validatePlugin(
        non_deterministic,
        abi_version,
        .aarch64_linux,
        0b0111,
        25,
        35,
        true,
    ));
    try std.testing.expect(validatePlugin(
        non_deterministic,
        abi_version,
        .aarch64_linux,
        0b0111,
        25,
        35,
        false,
    ));

    var sha256_revision = manifest;
    sha256_revision.source_git_revision = "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef";
    try std.testing.expect(validatePlugin(
        sha256_revision,
        abi_version,
        .aarch64_linux,
        0b0111,
        25,
        35,
        true,
    ));

    var bad_schema = manifest;
    bad_schema.output_schema_version = 0;
    try std.testing.expect(!validatePlugin(
        bad_schema,
        abi_version,
        .aarch64_linux,
        0b0111,
        25,
        35,
        true,
    ));

    var bad_name = manifest;
    bad_name.name = "invalid plugin name";
    try std.testing.expect(!validatePlugin(
        bad_name,
        abi_version,
        .aarch64_linux,
        0b0111,
        25,
        35,
        true,
    ));

    var bad_revision = manifest;
    bad_revision.source_git_revision = "not-a-git-revision";
    try std.testing.expect(!validatePlugin(
        bad_revision,
        abi_version,
        .aarch64_linux,
        0b0111,
        25,
        35,
        true,
    ));

    var zero_digest = manifest;
    zero_digest.module_sha256 = [_]u8{0} ** 32;
    try std.testing.expect(!validatePlugin(
        zero_digest,
        abi_version,
        .aarch64_linux,
        0b0111,
        25,
        35,
        true,
    ));
}

test "artifact SHA-256 is checked against the immutable bytes" {
    const manifest = testManifest();
    try std.testing.expect(verifyArtifactSha256(test_sha256_abc, "abc"));
    try std.testing.expect(!verifyArtifactSha256(test_sha256_abc, "abd"));
    try std.testing.expect(validatePluginArtifact(
        manifest,
        abi_version,
        .aarch64_linux,
        0b0111,
        25,
        35,
        true,
        "abc",
    ));
    try std.testing.expect(!validatePluginArtifact(
        manifest,
        abi_version,
        .aarch64_linux,
        0b0111,
        25,
        35,
        true,
        "abd",
    ));
}
