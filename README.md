# pxv

![pxv — Pixel provisioning toolkit, with the ekiM logo](assets/pxv-readme-poster.png)

[![Validation](https://github.com/ekim-pl/pxv/actions/workflows/validate.yml/badge.svg)](https://github.com/ekim-pl/pxv/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Node.js: 24.22.0](https://img.shields.io/badge/node-24.22.0-339933?logo=node.js&logoColor=white)](package.json)
[![pnpm: 12.11.2](https://img.shields.io/badge/pnpm-12.11.2-F69220?logo=pnpm&logoColor=white)](package.json)

A local CLI and MCP toolkit for preparing one Google Pixel or a small fleet with
GrapheneOS, predefined Android user profiles, pinned apps and reviewed configuration.
Linux x86_64 is the initial platform. pxv is free under the [MIT license](LICENSE).

A fleet is a local inventory with bounded parallel execution, independent phone
state and inspected recovery. It does not provide remote MDM or cross-workstation
locking. OS installation is a separate destructive phase; private app setup and
physical confirmations remain explicit checkpoints.

## Documentation

| Audience | Start here |
| --- | --- |
| Operators | [Single device](docs/operators/single-device.md) or [fleet](docs/operators/fleet.md), through [per-device guides and inserts](docs/operators/guides-and-inserts.md) |
| End users | [Security, privacy, ordinary credentials, and duress](docs/endusers/README.md) |
| Developers | [Build pxv and create extensions](docs/developers/README.md) |
| AI integrations | [Run MCP and use supported operations](docs/ai-agents/README.md) |

The [documentation index](docs/README.md) links the complete audience sections.

## GitHub Pages

The public landing page and HTML guides are published in English by
`.github/workflows/pages.yml`. The GTranslate globe translates those pages in the
browser. After creating the
GitHub repository, select **Settings → Pages → Build and deployment → GitHub
Actions**, then run the **GitHub Pages** workflow manually. Check the site's
visibility before deploying, since a private repository does not necessarily
make its Pages site private. The
workflow publishes a fresh, separate output directory; it does not include local
projects, device records or private credential inserts. Guides on the site are
generic blank templates, not an accepted device configuration.

## Printable guides

Preparing and using your own phone? Follow the English
[self-managed phone guide](docs/operators/single-device.md) for one person acting as both
operator and end user, with Owner-only or multiple Android profiles. For a complete
one-person test with five profiles, use the [five-profile acceptance procedure](docs/operators/acceptance.md#five-profile-self-service-acceptance).

| Audience | English | Polski |
| --- | --- | --- |
| Operator: single phone and fleet | [Operator guide](guides/source/markdown/operator-en.md) | [Instrukcja operatora](guides/source/markdown/operator-pl.md) |
| Recipient | [User guide](guides/source/markdown/user-en.md) | [Instrukcja użytkownika](guides/source/markdown/user-pl.md) |
| Phone-sized guide supplied with each device | [Quick start](guides/source/markdown/quickstart-en.md) | [Szybki start](guides/source/markdown/quickstart-pl.md) |
| Private phone-sized insert template | [Credential insert](guides/source/markdown/credentials-en.md) | [Wkładka z danymi dostępu](guides/source/markdown/credentials-pl.md) |

Attach the phone-sized quick start and accepted handoff report to every device. Complete the
credential insert privately, or use `pxv registry print-insert` for a prefilled private
A4 cut-and-fold PDF from the encrypted registry. Match the asset label and seal it for the recipient.
For exact-size packaging inserts, use `pxv registry print-card` for 68 × 100 mm
credential cards and `pxv inventory print-label` for a 40 × 15 mm asset sticker in
PDF and PNG. See [device box inserts](docs/operators/guides-and-inserts.md#device-box-cards-and-asset-stickers).
Build with `pxv guides rebuild --policy FILE --output-dir DIRECTORY --chromium PATH`
to adapt the phone-sized booklet and blank credential/recovery sheets to the installation's
GrapheneOS user profiles. Profile details describe the intended policy; compare
them with the actual phone and accepted report before packing.
Use `--project-root DIRECTORY` instead of `--policy FILE` to apply the project's
policy, project name and support contact across all English and Polish guide editions.
See [packing and printing](docs/operators/guides-and-inserts.md) for the complete handoff process.

Start with the operator guide and a disposable canary. Starter packs describe
profile layouts; they need deployment-specific OS pins, app trust and configuration.
They are not certified hardening policies. The [documentation index](docs/README.md)
links the focused references, recovery procedures and verification boundaries.

## Build and check

Use **Node 24.22.0**, **pnpm 12.11.2**. Android helper
and cryptographic checks need Java 17+, Android platform 35, Build Tools 35.0.0 and
OpenSSH. See [host dependencies](docs/operators/host-setup.md).

The official Node binary is the explicit upstream Rust exception: it includes a Rust-derived TypeScript parser. Tests use esbuild through synchronous module hooks instead. Project-managed Rust payloads are prohibited, including optional and transitive development dependencies.

```sh
pnpm install --frozen-lockfile
pnpm quality:setup
pnpm build
PXV_REQUIRE_CRYPTO=1 pnpm quality
pnpm pxv host doctor
```

Setup downloads checksum-pinned analysis tools explicitly. The strict quality gate
retains evidence for the exact source identity; it does not qualify a physical phone
or production policy. See [testing](docs/developers/testing.md) and [verification](docs/operators/acceptance.md).

## Prepare a project

Keep live projects outside the checkout. This example creates private state and an
empty inventory; it does not contact or flash a phone:

```sh
pnpm pxv project init --path /absolute/private/fleet \
  --policy policy-packs/fleet-nerd/policy.json
pnpm pxv policy validate --project-root /absolute/private/fleet
```

Policies define each app once, share app IDs across profiles, separate global
device settings and map exact GrapheneOS releases by Pixel codename. Follow the
[policy reference](docs/operators/policy-reference.md) and operator guide to enroll observed
physical identities, pin artifacts, lock the policy, review OS installation and
provision profiles/apps. Plans identify automated and assisted steps, complete app
configuration before VPN lockdown and retain per-phone pause/recovery state.

The [encrypted phone registry](docs/operators/registry.md) records operator-confirmed
phone/profile credentials, Session messenger IDs, Oblivion keys, Proton VPN accounts
and phone numbers. It retains encrypted history, exposes presence/state metadata in
ordinary views and reveals values only to a chosen private file. Registry commands
operate offline. Optional `device collect-oblivion`, `device collect-sessionid` and
`device collect-simcards` commands collect profile wipe keys/account IDs and device
SIM numbers before finalization, with private fallback entry and explicit retention
confirmation. Both `registry print-insert` and `guides rebuild --private-insert-output`
reuse saved values for a separate private PDF; see the registry documentation.

## Automation and distributions

[CLI jobs and MCP](docs/ai-agents/workflow-and-recovery.md) use the same engine, exact review text,
physical-device ownership and durable recovery checks. Fleet selectors are explicit;
attestation, finalization and recovery require one exact asset. [Docker](docs/operators/host-setup.md)
supports direct USB and an existing host ADB server; host-ADB mode cannot flash.

CLI commands show readable summaries by default. Use `--json` for structured
automation output; progress and diagnostics go to stderr. Run `pxv COMMAND --help`
for a command's supported flags. Run history is paginated, so follow `nextCursor`
when reading `agent runs --json` or MCP `list_runs` results.

From a source checkout, run `./pxv install` to add `~/.local/bin/pxv`, or
`./pxv install --global` to add `/usr/local/bin/pxv`. Remove the matching link with
`pxv uninstall` or `pxv uninstall --global`; global operations need write access
to `/usr/local/bin`.

```sh
pnpm build:preview
pnpm build:preview --formats portable,oci
```

Portable is the supported default. OCI is explicit; Debian/npm and experimental SEA
are optional compatibility formats. Formats derive from a frozen candidate with
checksums, provenance and notices. Ordinary builds do not publish or install globally.
See [publication](docs/developers/distribution.md).

pxv disables trusted extensions and experimental Seedvault recovery in its
product descriptor. Explicitly enabled products retain those optional workflows;
retained records remain available for inspection and recovery. [Optional source
tooling](tools/optional/README.md) covers branding and guide publishing.

The [architecture](docs/developers/architecture.md), [security boundaries](SECURITY.md) and
[contribution guide](CONTRIBUTING.md) describe the controls that changes must preserve.
