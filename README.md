# Linura Lab

Distributed qualification infrastructure for automated virtual, interactive, and physical system testing.

**Status: architecture proposal.** This repository does not yet provide a runnable lab, qualified hardware profile, production service, or release certification. See the [roadmap](ROADMAP.md) for implementation and qualification gates.

Linura Lab is a standalone, model-independent system for arranging reproducible experiments against isolated systems and real devices, safely controlling test fixtures, and returning independently checkable evidence. It supports local development, remote laboratories, CI and distributed hardware-in-the-loop (HIL) fleets. Linura workstation qualification is the first reference integration, not a dependency or a limitation on its design.

## Target capabilities

- Declarative, source-pinned qualification requests; capability-aware fixture discovery, reservation, and scheduling.
- Disposable automated and interactive virtual machines; remotely controlled, dedicated physical devices and mixed device topologies.
- Installation, boot, reimaging, external fault injection, protected human interactions, instrumentation, independent observation, and bounded recovery.
- Typed test profiles, adapters and case execution; evidence integrity, private retention, independent verification, and upstream verdict handoff.
- Local-first operation, distributed labs, admission and resource budgets, security boundaries, observability, and operational recovery.

No model is required. A test producer, automated interaction, recording, hardware controller, or claimed result does not establish a product qualification verdict. Physical tests never silently fall back to simulation.

## Architecture and development

- [Architecture](ARCHITECTURE.md) — domain, control, data, deployment and failure semantics.
- [Project boundaries](docs/BOUNDARIES.md) — reuse, non-duplication and integration with product-owned qualification.
- [Roadmap](ROADMAP.md), [stage ledger](contracts/roadmap.toml) and [foundation registry](contracts/foundation.toml) — dependency-ordered implementation, invariants and explicit readiness targets.
- [Control semantics](docs/CONTROL.md), [fixture model](docs/FIXTURES.md) and [evidence contract](docs/EVIDENCE.md) — separate authority, hardware grades and custody.
- [Security](SECURITY.md) — threat model and engineering requirements.
- [Qualification](docs/QUALIFICATION.md) — proof obligations, profiles and release criteria.
- [Operations](docs/OPERATIONS.md) — target lab topology, bootstrap and recovery.
- [Engineering standard](docs/ENGINEERING.md) — scope, API/compatibility, CI efficiency, exact-source review and proof.
- [Foundation decision](docs/adr/0001-foundation.md) and [engineering rules](AGENTS.md).

The initial target is Rust for the controller, protocol and bounded executor/gateway components, with existing external tools reused through explicit adapters. Provider choices must be reviewed against actual capabilities, license obligations, safety and independent evidence before activation.

## License

GNU Affero General Public License v3.0; see [LICENSE](LICENSE). The intended SPDX choice for first-party code is `AGPL-3.0-only`. Third-party tools and artifacts retain their own applicable licenses and notices. No runtime dependency on any proprietary system is required.
