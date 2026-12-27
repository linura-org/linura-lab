# Ownership, reuse and interoperability

**Status:** design contract. This is a public boundary map, not an inventory of private project internals.

## 1. The three complementary layers

| Responsibility | Product / OS control (Linura) | Linura Lab | General computation / agent orchestration (external, optional) |
|---|---|---|---|
| Machine authority and real product operations | Owns native observation, mutation policy, approval, provider, executor, recovery and authoritative product state | Invokes reviewed product interfaces inside dedicated DUT; never becomes another product authority | Requests or proposes work through existing interfaces |
| Product qualification | Owns profile, applicability, complete case variants, domain oracle, exact-source evidence admission and release support | Owns real environment, access, test allocation, harness execution, transport and independent infrastructure observations | Can request experiments; does not assert product qualification |
| Test hardware | Owns product-visible hardware/compatibility semantics and expected outcomes | Owns dedicated lab fixture identity, instrumentation, external effect and safe reuse | Consumes capability description or experiment result |
| Scheduling | Product's existing runner/CI continues to own its build and test recipe | Owns lab-specific finite run dispatch, resource conflicts, leases and topology, failure recovery | Owns generic workflow/build graphs, adaptive/resource/agent coordination outside Lab |
| Evidence | Owns consumer's semantic verifier, canonical envelope/binder, publication/release authority | Owns lab acquisition record, artifact custody, infrastructure verifier and transport | Can consume immutable receipts; no self-approval |
| Computation | Owns system intelligence/authority boundary | Runs only reviewed harnesses; routes DUT code to isolated test environment | Owns universal computations, semantic data, history, organization, agent planning and learning |
| Storage | Owns product data and state | Owns operational fixture, reservation, run/attempt and retained lab evidence | Owns general-purpose storage, semantic graphs, memory and knowledge outside Lab |
| Security | Owns product runtime privilege/identity rules | Owns separate lab enrollment, namespace admission, actuator interlocks and control of lab assets | Owns its own principals and governance; cannot grant Lab capabilities |

No project is required for another to boot or perform its core duties. Shared libraries or protocol schemas require an explicit public contract, compatibility/licensing review, maintained owner and version pin. Logical separation alone does not establish licensing independence; review combined-work and distribution implications before integration. No private source, internal design, credentials or records are to be moved into this public repository on the assumption that all projects share an owner.

Infrastructure state is not an alternative Linux observation envelope, semantic knowledge store, universal ECS, version graph, distributed computer runtime, model router, CI platform, release policy engine, or agent framework. General-purpose means the same **test infrastructure** can qualify diverse products, not that it owns all their semantics.

## 2. Existing Linura qualification: reviewed baseline

Public baseline reviewed at Linura commit [bfa2baecdfe9795dc654984b12a423b45a882443](https://github.com/linura-org/linura/tree/bfa2baecdfe9795dc654984b12a423b45a882443). This review is documentation/source inventory, not new runtime evidence. Recheck the current exact revision and consumers each time integration changes.

| Existing product-owned surface | Preserve / integrate; never duplicate |
|---|---|
| [Architecture](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/docs/architecture.md), [roadmap](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/docs/roadmap.md) | Linura's native authority, product providers, operation semantics and support governance remain authoritative. Lab acts externally on test-only fixtures. |
| [Workstation acceptance](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/contracts/v010-workstation-acceptance.toml), [implementation/deferred qualification decision](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/docs/adr/0049-implementation-and-deferred-workstation-qualification.md) | Required exact-PR-head Level A; optional Level B with the same substrate/runtime; maintained physical Level C required for Q11. No promotion or modified gating by Lab. |
| [Development qualification](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/docs/development-qualification.md), [VM acceptance guide](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/agents/skills/vm-acceptance.md) | Existing focus runs, prepared image checks, exact-head runners, pinned tooling, cache boundaries and guest capture; a Lab adapter should allocate and call them, not reimplement their S21 matrices or evidence. Development diagnostics are not qualification. |
| [Interactive environment](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/docs/qualification/v0.10.0-level-b-environment.md) | Exact-source interactive launcher, genuine KVM, known resource profile, real authenticated operator and separate recovery/verifier. Current specification requires the full interactive case matrix; launcher readiness/video is insufficient. Hardware or operator absent means blocked; product-owned missing case runner/oracle/admission work stays product-owned. |
| [Physical runner](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/qualification/v010/workstation-acceptance/run-hardware-qualification.sh), [fixture schema](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/schemas/v010-maintained-workstation-fixture.v1.schema.json), [Q11 orchestrator](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/tools/workstation_q11_runner.py) | Keep the product's physical nonvirtual proof, root-owned fixture contract, bounded case request and state, capture, attestation, candidate finalization, complete case inventory, and support non-promotion. Lab adds actual enrolled fixture + external controls, not a second Q11 orchestrator or case verifier. |
| [Execution envelopes](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/docs/qualification/execution-envelopes.md), [evidence binding](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/docs/qualification/evidence-binding.md) | Retain authentic native format, original source/runner/guest identities, exact component manifest and required artifacts. Product-owned semantic verifier/binder must independently rederive acceptance. Lab receipt cannot set those fields. |
| [Publication threat model](https://github.com/linura-org/linura/blob/bfa2baecdfe9795dc654984b12a423b45a882443/docs/qualification/evidence-publication-threat-model.md) | Current selected private Level A publication explicitly excludes B/C, releases and raw/failed runs; do not send them through that publisher or broaden retention/visibility. Lab retains private lab evidence under independent policy; product publication remains a separately authorized route. |

The existing product qualification gate is not migrated merely by creating Lab. Until a reviewed product integration PR and parity evidence exist, its current workflow remains canonical. Lab implementation may use sanitized synthetic reference fixtures and an isolated generic test first.

## 3. Integration sequence

1. The consumer supplies a versioned manifest reference plus an exact source/candidate and expected case runner/verifier identity. For Linura use **its exact source revision**, not a stale copy of case lists in this repo.
2. A pinned, reviewed adapter translates only the infrastructure constraints (fixture class, capabilities, topology, transport, resource budget, timeouts, protected operator requirements, artifact destinations). Unsupported semantics refuse admission.
3. Lab reserves suitable actual resources and prepares isolated process/guest/physical fixture. Full product candidate and prerequisite checks remain in the product runner.
4. Lab invokes the product-owned reviewed case entry points. This is not permission to run arbitrary commands through the lab gateway; DUT payload executes only in its declared isolated boundary.
5. Lab records actual acquisition provenance, external actuator events and observations. Exact artifact bytes flow to the existing product capture/semantic verifier/binder through its reviewed interface.
6. Product verifier independently derives case acceptance, exact-head matrix and release verdict. Lab records its own execution/evidence disposition and references any returned consumer verdict without rewriting it.
7. CI connector reports lab status under a separately named check. A required product check is emitted only by its owner, after its own verification. Retain blocked/failure and unknown outcomes. Release/support change requires upstream governance.

Before activation compare the integrated path with the original independently verified run on the same candidate/profile. The [foundation registry](../contracts/foundation.toml) records separate standalone Lab and consumer readiness targets; unavailable upstream case prerequisites block the corresponding consumer target rather than Lab mechanism development. Planned v1 includes actual A/B/C, but no new product release condition; product B remains optional under its own contract. Prove complete case and required artifact inventory, denied/failed/recovery behavior, original timing/clock windows, native identities, exact substrate, and independently reproduced verdict. Explicitly document gaps. An optional Lab run must not become a hard merge gate without product owner approval.

### Linura launch sequence

- **A:** allocate qualified virtualization host and disposable guest; call existing exact-source runner/launcher; verify it receives expected image, source, case selection and capture. Route focused regression runs as diagnostics; final exact-head results require the complete applicable matrix.
- **B:** same contract/source/substrate, separately scoped console/recovery access and real protected human checkpoints when required. Call the existing interactive launcher and later product-owned case runner/semantic oracle; do not treat automation as human authentication. Complete original negative/interruption variants are necessary for a claimed pass.
- **C:** enroll dedicated physical workstation; product's root-owned fixture and independent nonvirtual checks, maintained-hardware prerequisites and run state remain in its control. Lab manages external power/boot/ports/input/instrumentation, obtains actual observations and transports evidence. The product runner retains Q11 cases, candidate finalization and checker; it cannot promote release support itself. Missing physical hardware, unmet product slices or absent observer means blocked.

The case inventories, concrete native operations, proprietary recovery timing and decision rules are intentionally not cloned into Lab. Versioned consumer integration descriptors may identify them by immutable reference, with the authority to change them remaining upstream.

## 4. Reusing existing mechanisms and avoiding execution-engine overlap

Prefer existing reviewed tool adapters: QEMU/libvirt for virtualization, openQA/os-autoinst where useful for graphical test interaction, labgrid where suitable for remote hardware control, PiKVM or another qualified KVM-over-IP device for remote console/power/virtual media, established power/network/USB/instrument protocols and standard CI artifact systems. These are candidates, not endorsed dependencies or capability claims. Evaluate actual behavior, isolation, interface stability, license/NOTICE obligations, supported fixtures, failure semantics and evidence grades before selecting; integrate at an external narrow port rather than copying an implementation. Do not require all of them or force a new abstraction for a tool that already meets the bounded interface.

For generalized workflow/orchestration systems, use a versioned request/response contract: immutable candidate, profile, limits, signed/authorized submission; status, cancellation, immutable evidence descriptors. Their own processes, scheduling, memory, data and agents stay external. If an external workflow or build engine already implements a suitable capability, call it without duplicating its semantics; Lab remains responsible for **exclusive test fixture allocation, local safety and evidence acquisition** which cannot be delegated to a generic planner. Lab is not hard-dependent on that system; the minimal standalone path invokes bounded case runners in order and accepts supplied candidate artifacts.

## 5. Non-duplication enforcement

- Each new stage declares the responsible layer and a concrete unmet need. Before coding, check current upstream public contracts and relevant approved integrations; document the decision to reuse, adapt, move or implement the narrow gap. Do not copy existing case inventories or recreate general schedulers, build engines, DBs, hypervisors or agent stacks.
- No dependency from Lab core to a product/agent repo, no direct privileged production APIs from Lab adapters, no consumer-owned support flag writable by Lab.
- Consumer-specific paths must be isolated integration packages/configuration with version pin, supported adapter contract and conformance tests. If a needed product runner/oracle is incomplete, record the upstream prerequisite; do not paper over it by implementing parallel domain logic.
- Maintain backward-compatible public interfaces or explicit migration in both repos. Upstream contract changes force adapter review and new exact-source evidence, not stale pass reuse.
- Publish no private source or environment topology, external service credentials, operator personally identifying information or unresolved private dependency design into this public repository.

## 6. Incremental migration of Linura test infrastructure

This is a proposed handoff plan for the public revision in section 2. No component has moved. The [stage ledger](../contracts/roadmap.toml) controls dependencies and the [qualification families](QUALIFICATION.md) control required evidence. Section 3 defines the integration protocol. The work packages below group related handoffs. Stage ranges identify owners. Only the ledger determines which predecessors must finish first.

Start with one approved image on an isolated host. Follow [artifact admission and recovery](ARTIFACTS.md) to stage a private copy from retained bytes with an empty cache and upstream retrieval disabled. Compare the result with the product's independently verified input. This pilot requires no guest boot, production access or change to a required check. If the approved image is unavailable, record that profile as blocked. Other profiles can proceed with their own approved inputs.

Keep the standalone product path available throughout. Prefer calling the reviewed runner in place. Extract a mechanism only when it can serve multiple consumers and would otherwise require a second implementation. Before moving code, review redistribution rights, dependency direction, operational ownership, supported versions and standalone operation. Keep product configuration in the versioned adapter and leave inseparable or unqualified code with the current owner.

### Work packages and proof of equivalence

Paths below are relative to the [pinned Linura tree](https://github.com/linura-org/linura/tree/bfa2baecdfe9795dc654984b12a423b45a882443). Recheck the tree and all callers before each handoff. The references locate existing behavior without copying the case matrix or product policy.

#### L01–L04, request and capacity

`scripts/prepare_qualification_storage.sh`, `tools/development_storage.py` and `tools/development_workspace.py` keep their source, volume and private-directory guards. Operator provisioning stays separate.

Bind a typed request to enrolled storage, host, network and recovery capacity. Reserve the full shared resource set. Compare concurrent attempts, wrong volume, insufficient reserve, stale epoch and interrupted cleanup. Verify disjoint scratch paths and no fallback to a shared root.

#### L05, exact base images

`tools/qualification_base_image.py` and `.github/actions/verified-ubuntu-image/action.yml` own approved Ubuntu identity, transport restrictions and independent checks. The Arch input has its own reviewed origin and digest.

Supply retained bytes by approved identity into private staging. Exercise Ubuntu and Arch independently with a cold cache. Compare byte length, digest, format, trusted input policy and final staged readback. Exercise missing origin, wrong bytes, unsafe links, transfer interruption and simultaneous publication.

#### L05, dependencies and prepared media

`.github/actions/dependency-input-cache-policy.toml`, `tools/arch_qualification_package_inputs.py`, `contracts/v010-shell-runtime-substrate.toml`, `qualification/v010/shell-runtime/prepare-substrate.sh` and `qualification/v010/shell-runtime/verify-substrate.py` retain dependency resolution, signatures, sanitization, cache eligibility and installed identity checks.

Provide verified immutable storage and private overlays where allowed. Compare cold and warm runs after eviction, a changed build recipe, wrong package set and a dirty overlay. Preserve mandatory cache-miss failures in the existing route until an upstream change qualifies another route.

#### L05–L07, build-to-run handoff

`tools/hyprland_display_build.py`, `tools/hyprland_display_candidate.py`, `tools/qualification_build_artifacts.py` and `.github/workflows/v010-shell-runtime-qualification.yml` own source builds, candidate selection and attempt binding.

Transport the authorized attempt's exact output and retain required private replay bytes. Test missing producer output, an older attempt, regular versus fault-injection builds and a lost upload. A retry needing fresh output must include its required producers. Never use the input cache to recover a prior attempt's build.

#### L05–L07, automated guests

`tools/vm.py`, `tools/acceptance.py`, `.github/workflows/vm-acceptance.yml`, `.github/workflows/v06-managed-lifecycle-vm.yml` and `qualification/v010/shell-runtime/start-vm.sh` retain launch parameters, source binding and product scenarios.

Allocate a qualified host and invoke each reviewed launcher with isolated ports, image, overlay and fresh guest identity. Check Ubuntu acceptance under TCG and the managed lifecycle under KVM. Verify actual acceleration, boot identity, teardown, residue and timeouts in each profile. Arch Level A additionally requires its pinned KVM configuration, exact PR head, complete applicable cases and recording.

#### L06–L08, capture, custody and CI

`tools/qualification_guest_identity.py`, `tools/qualification_envelope.py`, `tools/qualification_evidence.py` and `tools/qualification_evidence_verifiers.py` retain the execution context, admission and semantic verdict. `contracts/evidence-publication.toml` and `tools/evidence_publication.py` retain publication policy.

Collect independent infrastructure observations and transfer unchanged private bytes under the approved policy. Link the Lab receipt externally by digest. Leave the product envelope and sealed inventory intact. Replay the product verifier against each original bundle. Test missing shards, mismatched guest, mixed attempts, changed artifacts, interrupted transfer, restore and unauthorized export. Keep B/C and failed raw captures out of the selected Level A publisher.

#### L08–L09, interactive access

`qualification/v010/workstation-acceptance/launch-interactive.sh`, `qualification/v010/workstation-acceptance/run-live-session.sh` and `qualification/v010/workstation-acceptance/record-session.sh`, plus `tools/workstation_acceptance.py`, retain interactive prerequisites, recording rules and product decisions.

Provide a separately authorized console, protected operator checkpoints and independent recovery. Keep the pinned runtime and substrate. Exercise real operator checkpoints, timeout, missing operator, lost console and redaction. Record only when permitted. Missing required human or oracle evidence blocks that comparison. Level B remains optional under Linura's policy.

#### L10–L14, physical fixtures and faults

`tools/workstation_capture_lock.py`, `tools/workstation_q11_runner.py`, `qualification/v010/workstation-acceptance/run-hardware-qualification.sh` and `qualification/v010/workstation-acceptance/capture-hardware-session.sh` keep the product lock, physicality checks, complete Q11 inventory and finalization.

Enroll and fence dedicated equipment. Qualify boot recovery before peripheral changes and single faults before combinations. Compare actual external observations with native evidence, including replacement, observer loss, uncertain dispatch and reset failure. Reserve the fixture in Lab before invoking the product runner. Preserve the product’s run-state and capture locks for their original lifetimes. A Lab reservation cannot replace either lock. Refuse the affected step if a required lock or lease is unavailable. On unexpected loss during an effect, stop ordinary effects and quarantine until reconciled. Release Lab ownership only after independently verified cleanup. Only maintained physical hardware can satisfy Level C.

#### L13–L19, instrumentation and portability

`qualification/v010/session-security/`, `scripts/qualification/v09-adversarial-guest.sh`, `tools/qualification_development.py` and `tools/s21_development.py` keep product triggers, denial expectations, timing rules and the distinction between diagnostics and acceptance.

Reuse bounded measurement and disturbance mechanisms where an adapter can preserve their safety and timing. Run the [resource experiments](RESOURCE-EXPERIMENTS.md) with matched controls and an independent consumer. Compare measured exposure, overhead, relief, reset and uncertainty. A synthetic or sampled case cannot replace required coverage.

### Decisions retained by Linura

Product architecture, image and package approval, authority, service implementations, security audits, build recipes, native regression cases, semantic verification, applicability, release proof and support decisions stay with their owners. In particular, preserve `contracts/qualification-gate-matrix.toml`, `contracts/qualification-execution-envelopes.toml`, `contracts/qualification-evidence-binding.toml`, `contracts/v010-workstation-acceptance.toml`, `tools/applicable_qualification.py` and the protected workflows. A dependency update or an unavailable approved image can be fixed in Linura while the Lab stages are being developed. Lab availability never becomes a prerequisite for that repair.

### Pilot, cutover and rollback

1. **Inventory the affected route.** Record the product commit/tree, Lab and adapter revisions, contract and launcher digests, actual callers, input policy, expected case and artifact inventory references, operator requirements, limits, privacy, predecessor evidence and rollback owner. Identify the one mechanism eligible to move and the paths that must remain callable. Recheck upstream changes before proceeding.
2. **Prove the mechanism in isolation.** Use a generic reference and the applicable family tests. Test loss of the source separately from corruption or a revoked identity. Preserve adverse findings. Require independent recovery and an eligible fixture before any real fixture effects. Keep product CI routing unchanged.
3. **Compare with the canonical route.** Use the same product revision, profile, approved workload and verifier in distinct attempts with clean baselines. For each attempt, establish candidate identity under the original build rules. When fresh builds are required, verify each build independently against the same approved inputs and recipe. Investigate any unexplained output difference. Compare required coverage, identity bindings, expected denials, actual deadlines, outcomes, evidence completeness, resource overhead, recovery and cleanup. Expect distinct boot IDs, timestamps and attempt IDs. Validate each against its own observations. Keep the original evidence for every attempt, including retries. Never run concurrent writers on a shared fixture or repeat an uncertain effect for comparison.
4. **Decide separately for each profile.** Require complete applicable cases, no unexplained differences, no weakened gates, no missing required evidence, successful negative controls and demonstrated recovery within the reviewed limits. Matching failures establish no positive coverage. An expected denial can satisfy its negative case. Infrastructure failure or indeterminacy cannot satisfy a positive case. Record gaps against the affected profile only. A product-owned integration review explicitly selects the qualified version and opt-in route. Release and branch-protection changes follow existing independent governance.
5. **Rehearse rollback before activation.** On drift, lost evidence, failed reset, revoked eligibility or unexplained divergence, stop new assignments on the affected route. Fence the old owner, preserve pending records and reconcile effects and holds before releasing anything. Keep uncertain fixtures quarantined. Verify the standalone route against current policy, inputs and recovery readiness before resuming with fresh attempts on eligible resources. If it no longer qualifies, keep that profile blocked. No replay of active jobs, grants or verdicts.
6. **Retire only proven duplication.** After a successful rollback exercise and review of all callers, remove obsolete glue in a separate product change. Keep the standalone invocation, compatibility obligations and historical evidence accessible. Where one shared implementation cannot serve both routes safely, continue calling the product launcher and defer extraction. Changes to either contract invalidate the affected comparison. Repeat it before adopting the new version.

Use the [existing review and evidence records](ENGINEERING.md) for each decision. Link both routes and all attempt IDs, actual source trees, verifier results, private artifact references, measured differences, adverse cases, recovery observations, review and decision owner. Keep this map free of mutable status, copied checklists of product cases and acceptance results. L20 uses the existing readiness targets and retains unresolved scope explicitly.
