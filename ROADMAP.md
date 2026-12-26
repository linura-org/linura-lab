# Linura Lab roadmap

**Status:** proposed architecture and delivery plan. No slice or gate is currently recorded as passed. The [stage ledger](contracts/roadmap.toml) is canonical for slice IDs, dependencies, scope, deliverables, qualification families and exit tests. This document explains the sequencing and support boundaries; do not maintain a second set of stage definitions here.

The aim is an advanced, complete, general-purpose, efficient and production-ready **qualification infrastructure within explicitly supported profiles**. Complete means the end-to-end test lifecycle (submission through verified cleanup/evidence), automated virtual, interactive virtual and real maintained physical test mechanisms, independent consumer handoff, secure distributed operations, portability and support closure. It does not imply every hardware model, RTOS, OS, cloud, device protocol or enterprise feature is supported.

## 1. Delivery spine

| Target milestone | Slices | Capability and exit theme |
|---|---|---|
| v0.0 — architectural foundation | L00 | Responsibility, trust, proof and implementation sequencing reviewed. |
| v0.1 — isolated automated lab | L01–L07 | Versioned request, durable controller, resources, bounded execution, VM and evidence path; actual automated VM reference with existing product runner where ready. |
| v0.2 — remote interactive lab | L08–L09 | Authenticated API/CI bridging, remote console and interactive test automation, genuine protected human checkpoint; real interactive VM. |
| v0.3 — physical lab | L10–L14 | Independent physical fixture control, boot/reimage, peripherals, measured real faults, existing maintained-workstation runner integration and recovery. |
| v0.4 — generalized distributed laboratory | L15–L18 | Non-Linura virtual/physical reference, multi-node topology, actual remote site/fenced authority, qualified isolation, provider conformance and additional device classes. |
| v1.0 — first production qualification | L19–L20 | Measured performance/budget and soak, threat/security/operations and exact-source release closure on named profiles. |

These are target versions, not existing releases or time estimates. Parallel work is permitted only across satisfied dependencies with shared interface review. Do not claim an entire milestone if its mandatory lab capability is blocked. Separate source-complete implementation from real fixture qualification. If upstream consumer prerequisites are missing, Lab can implement its mechanism and qualify a generic profile independently, but corresponding consumer integration remains blocked. Planned v1 reference integration includes the real A/B/C path; any explicit revision of this support scope requires owner review, not silent omission.

## 2. Immediate execution priorities

1. **Review and accept L00.** Establish a single PR, review boundary/no duplication, dependencies, security, engineering gates and scope. No code activation. Adopt the proposed license choice consistently without overwriting the existing license.
2. **Implement minimum safe standalone controller (L01–L04).** Contracts, durability, deterministic allocation/fences, enrollment/worker isolation. Start with diagnostic adapters for failure model tests; they are not real qualification.
3. **Reuse the virtual lane before adding physical drivers (L05–L07).** Establish exact-source A integration using existing runner with independently reproduced upstream evidence. A generic synthetic/simple VM reference need not depend on a product's development schedule.
4. **Expose guarded CI and operator services (L08–L09).** Real interactive VM and legitimate protected human checkpoints. Do not create another consumer CI or product release path.
5. **Prepare the physical lab in parallel after enrollment/control/evidence contract (L10 onward).** The physical procurement/location/setup must be separately agreed. Independent console, dedicated target, boot/recovery and read-only sensing before any destructive fault. Add two physical outputs and measured physical switching for the workstation profile. Integrate upstream cases only after their prerequisites.
6. **Prove generality and distribution (L15–L18).** Real independent consumer, another physical target class, hybrid topology and real second site; secure isolation before unrelated tenants. No universal workflow/agent, cloud or production management platform.
7. **Qualify efficiency, operability and release (L19–L20).** Measure capacity and tail latency against declared representative profiles; actual operation, failover, backup/restore, incident drill, security review and published supported matrices.

The dependency-facing ledger permits L06 evidence work in parallel with L05 virtualization after interfaces, and independent physical fixture bring-up L10 after L04/L06 instead of waiting for complete interactive qualification. Physical risk, not speed, governs activation. Later distributed/portability work can use a generic fixture while a consumer's missing case implementation remains blocked. No duplicated work in product or general orchestration repos.

## 3. Covered capability areas

The stage ledger has detailed deliverables and exits. These coverage groups are an explicit review checklist.

| Capability area | Owning slices |
|---|---|
| Domain protocol, typed manifests, identity, deterministic effects | L01–L04 |
| Resource topology, fair allocation, limits, safe fencing, recovery | L02–L04, L10, L13, L16 |
| Source-pinned artifact lifecycle, immutable caching, VMs | L05–L07 |
| Independent verification, evidence, private custody, replay | L06–L07, L09, L14, L20 |
| Local CLI, CI, remote operator UX and diagnostics | L08–L09, L20 |
| Physical enrollment, electrical/device safety, independent recovery | L10–L13 |
| Actual physical provisioning, reinstallation, boot/firmware preflight | L11, L14 |
| Display/input/USB/network/storage/radio/audio adapters and calibration/faults | L12–L13, L18 |
| Linura A/B/C integration without second product authority | L07, L09, L14 |
| Generic external workloads, hybrid/multiple device profiles | L15, L18 |
| Secure remote labs, distributed leases, partition cleanup and HA | L16, L20 |
| Separate tenants, roles, secret isolation, quotas and retention | L04, L06, L17 |
| Provider/SDK compatibility and plugin conformance | L01, L18 |
| Resource/CI efficiency, scalability, measurement and performance | L05, L08, L19 |
| Governance, packaging, upgrades, DR, supply-chain and support closure | L00, L19–L20 |

## 4. Source and qualification governance

Each slice tracks design status, implementation status, real-profile execution status and production readiness independently. Before coding, identify exact predecessor outputs and contracts; if missing, do not emulate their authority or evidence. Define milestone contract tests, negative/fault cases, resource limits and reviewed acceptance profile. When completed, create an exact-source evidence/review record that binds case and fixture identities and any blocked item; never claim results before execution or reuse from older source. The initial ledger sets design to proposed and implementation/qualification to not started. Architecture checker confirms ledger structure only. Use the [engineering standard](docs/ENGINEERING.md) and [qualification gates](docs/QUALIFICATION.md); independently verify the actual deployment/proof.

**Not required dependencies:** Linura or any product runtime, proprietary service, agent planner, generic execution engine, fixed cloud provider, distributed consensus implementation or universal hardware database. Consumer-specific integration is optional for standalone Lab operation. Specific consumer support requires its own actual evidence and activation. No generalized production fleet administration, autonomous privileged execution, unrestricted command runner, universal CI replacement, private source import, or automatic upstream release promotion. Post-v1 breadth includes new targets/protocols, precision instruments, additional site/HA deployment profiles, approved analytics or scheduling optimization only after the same conformance/measurement review.

## 5. Architecture changes

Update the ledger and this interpretation in one coherent change when dependencies, coverage or release scope change. ADR includes alternative, authority/data impact, security/fixture safety, compatibility/migration, tests, evidence and resource implications. Preserve released support contracts and historical result records; no retrospective redefinition. No milestone is marked complete by a roadmap revision alone.
