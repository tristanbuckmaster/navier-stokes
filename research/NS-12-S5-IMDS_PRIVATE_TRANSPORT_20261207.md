# NS-12-S5-VPC: keep the read-only fleet probe on the IMDS link-local path

## Scope and source pin

Task: `NS-12-S5-VPC`, coordinated with the master chat on 2026-12-07.
Canonical repository: `MatthewUtzig/navier-stokes`.
Base: `eac072c6536f7c567d8b5c12815bd68cc04f792a`.

This is a software boundary correction with offline regression evidence,
not a mathematical theorem or a computational blow-up certificate. It changes
only the metadata transport used by
`research/moana_x24_readonly_mount_cgroup_preflight_v2.py`.
The separate `moana-kernel/imds_identity_probe.py` at the same base already
used an explicit no-proxy, no-redirect opener; that existing implementation
motivated checking the older resource/VPC probe for consistent behavior.

## Failure addressed

The older VPC probe used the default `urllib.request.urlopen` for both the
IMDSv2 token request and subsequent metadata requests. Its URL strings were
link-local, but the default opener can use environment proxy settings and
follow HTTP redirects. A link-local string alone therefore did not enforce
the intended transport boundary. This is a code-level finding; it is not a
claim that a token actually left an instance during a prior run.

The returned MAC address was also concatenated into later metadata paths
without first checking its syntax. Only network identity metadata is needed
for this preflight, so the metadata client should reject every other path.

## Resulting behavior

The probe now creates an explicit opener with an empty proxy map and a
redirect handler that refuses redirects. Before opening a request it permits
only these method/path combinations on `http://169.254.169.254/latest/`:

- `PUT api/token`, with the existing 60-second token TTL request.
- `GET meta-data/network/interfaces/macs/`.
- `GET meta-data/network/interfaces/macs/<validated MAC>/<field>`, where field
  is one of `vpc-id`, `subnet-id`, `subnet-ipv4-cidr-block`, `local-ipv4s`, or
  `interface-id`.

IAM credentials, user data, arbitrary paths, query strings, and path traversal
are not in this allowlist. A response whose final URL differs from the
requested URL is rejected before its body is read. Each response read is
bounded to 16 KiB plus one detection byte, and oversize, empty, or invalid
UTF-8 bodies fail closed. The per-request timeout remains 0.75 seconds.

The IMDS token stays in memory and is used only in allowlisted request
headers. Control characters, whitespace, non-ASCII tokens, and oversized
tokens are rejected. Failure output remains the existing static unavailable
observation and does not include exception text or token values. Malformed
MAC metadata cannot expand the request allowlist.

## Reproducible validation

From the repository root:

```sh
python3 -m unittest discover -s research -p 'test_moana_x24_*v2.py' -v
```

The focused suite contains 12 new transport tests and the five existing route
classification tests. All 17 pass. Tests replace the opener with local fake
responses; they do not contact IMDS, a proxy, AWS, or another host, and they do
not read live credentials. Cases cover proxy-discovery suppression, redirect
refusal, changed response URLs, response size bounds, exact boundary size,
unapproved metadata paths and methods, invalid tokens and MACs, sanitized
transport failures, and the normal token-to-metadata request sequence.
The normal sequence also verifies that the token is absent from the result.

## Limits and next requirement

This fix enforces the client-side HTTP transport choice. It does not establish
the authenticity of IMDS observations, inspect the AWS routing control plane,
authenticate a worker identity, provide a signed private-route receipt,
guarantee zero transfer charges, acquire a fenced scheduler lease, or enable
dispatch. The probe continues to report `route_attestation_signed: false`;
its full snapshot continues to report `dispatch_admissible: false`.

The original first-interface-only selection is unchanged and remains an
observation limitation on multi-interface hosts. The existing mount/cgroup
and route parsers are outside this patch. The next operational requirement is
to reconcile the actual signed worker roster, service state, task lease,
fresh resource readings, and private-route/cost evidence on the control
plane. Passing this offline suite supplies none of those authorities.
