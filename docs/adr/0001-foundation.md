# ADR 0001 — Independent qualification infrastructure

- Status: **Proposed for review** (architecture, not activation).
- Scope: Linura Lab foundation and release planning.
- Decision authority: repository maintainers; implementation not approved by this record alone.

## Context

Product qualification requires virtual and real device infrastructure, independently observed evidence, protected human interactions and recoverable faults. Existing product qualification systems own actual acceptance semantics and must not be weakened or cloned. General workflow and agent infrastructure can request/consume experiments but does not safely own exclusive test fixtures and physical actuation by default. A public lab repository must be independently usable without exposing any private system architecture.

## Proposed decisions

1. Define a standalone, Rust-first, bounded qualification controller with explicit gateway/worker/verifier boundaries. Use a modular monolith during local bring-up; split along actual trust/failure boundaries.
2. Preserve product-owned runners, exact-source native semantics, verifiers, publication and support gates. Lab owns fixture/resource scheduling and evidence acquisition/transport. Keep infrastructure disposition distinct from consumer qualification.
3. Treat virtual and physical evidence as distinct, with explicit measured fixture identity, topology, generation and grade; map product-specific labels through adapters.
4. Use finite, bounded case/fixture orchestration. No universal process language, generic agent platform, ECS, build system, database, hypervisor or production OS authority. Reuse existing tools/managed services behind typed reviewed adapters where they satisfy the contract.
5. Prefer proven transaction storage and content-addressed artifact backend interfaces (embedded relational state + local objects first). Select actual libraries, encodings, cryptographic algorithms, schemas and provider tools in later focused ADRs with compatibility and security tests; no bespoke distributed consensus. Local working path precedes HA.
6. Keep external actuators and independent observers outside the DUT's control. Enforce fencing, quotas, hazard interlocks and durable prepare/reconcile at the last dispatch boundary. Do not promise exactly-once external effects.
7. Keep network services, CI systems, external planners and product clients optional; ACME/vendor/CI-specific metadata is adapter data rather than domain authority. Review upstream license obligations for every dependency. Preserve existing AGPLv3 license.
8. Publish architecture status honestly; separate target-only plan/invariant/readiness registries and independent source-bound evidence records. The first planned production claim is limited to named qualified profiles after exact-source implementation, security and operational checks and actual infrastructure execution.

## Alternatives considered

- Extend the product runtime to own lab scheduling and hardware: couples independent test execution to system under test, broadens product authority, duplicates domain logic and limits general-purpose use.
- Build a full workflow/agent engine as the lab: repeats external infrastructure, introduces unneeded arbitrary execution and weakens fixture-specific control.
- Reimplement QEMU, GUI automation, remote console/power drivers or distributed storage: unnecessary cost, broader attack surface, no added evidence validity. Prefer narrow adapters with conformance tests and explicitly unsupported capabilities.
- Adopt a single off-the-shelf lab framework as architectural authority: may be useful as a mechanism but cannot on its own enforce product evidence gates, independent verdicts, all fixture grades and future provider portability.
- Make a cloud service mandatory: unnecessary trust, cost and availability dependence; local-first plus optional site/federation adapters.
- Simulate all physical effects: useful development diagnostics but incapable of satisfying maintained physical qualification.
- Start with multiple services/consensus/multi-tenant deployment: larger failure surface and cost before a single full lab run; maintain future boundaries without premature infrastructure.

## Consequences and acceptance

Implement a narrow reference path first. Add independently demonstrable profiles and mechanisms with conformance suites. Existing product CI remains valid and canonical until integration parity and upstream review. Missing hardware/runner/oracle remains blocked; no claim of B/C success or release promotion from a launcher, video or Lab receipt. Before implementation of each stage, accept its proposed contract and enforce applicable predecessor gates. Architecture review must confirm responsibility ownership, failure and recovery, real fixture prerequisites, independent observations, licensing and resource budgets; no hardware/production activation from this ADR.
