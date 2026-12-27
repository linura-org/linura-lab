# Lab deployment and operating model

**Status:** design/runbook requirements, not executable installation instructions. No lab assets have been provisioned or remotely accessed as part of this foundation. Never run destructive tests on a development or production workstation.

## 1. Minimum reference setup

```mermaid
flowchart TB
    CI[Git / CI or local CLI] --> CT[Lab controller + private run/artifact state]
    CT --> SITE[Site gateway on isolated management network]
    SITE --> VMHOST[Dedicated virtualization host]
    VMHOST --> A[Disposable automated VM]
    VMHOST --> B[Disposable interactive VM]
    SITE --> OOB[Independent control: console / power / boot / switching]
    OOB --> DUT[Dedicated workstation under test]
    OOB --> SENSOR[Independent display / power / port / audio sensing]
    SITE --> PEER[Generic reference target when qualified]
    PERSON[Remote authenticated operator and independent verifier] --> CT
    PERSON --> SITE
```

One control instance may run on a modest existing cloud VM or dedicated local controller, if verified CPU/RAM/storage/network and isolation are sufficient; cloud virtualization support is not assumed. Start with one disposable guest at a time on an eligible existing KVM host with dedicated scratch and evidence capacity. The current Linura interactive profile requires genuine KVM and its reviewed 4-vCPU/6144-MiB guest, not a lowered spec or silent TCG fallback. Measure actual concurrent resource demands, artifact/video space and reserve before buying/sizing. The cloud control host is never the destructive DUT.

Size by [measured demand](RESOURCE-EXPERIMENTS.md). Separate build peaks from
guest runs where possible. If serial runs preserve the contract but queue
delay exceeds the reviewed target, compare verified on-demand capacity for
occasional peaks with a larger host for sustained demand. Prefer older or
inexpensive dedicated physical devices when they meet the exact fixture,
instrumentation, safety and recovery requirements.

For C, use a **separate dedicated workstation** (not the A/B host or personal machine); independently powered site gateway and recovery console, actual multi-output GPU/display setup (two identified physical outputs for Linura S21), Ethernet/Wi-Fi/Bluetooth, audio, USB/removable media, dedicated resettable disk and appropriate fixture instrumentation. Initial controller can be a separate small PC/SBC; remote console device may serve as an actuator/capture adapter, not the trust root. Verify out-of-band power/boot access and reset before any physical fault. For non-Linura generality, add an independently maintained server/edge/board fixture with its own generic profile and oracle; multi-site needs a second actual site endpoint. Generic hardware must not replace the workstation fixture.

| Equipment class | Required for | Evidence and constraints |
|---|---|---|
| Verified virtualization host, pinned images, scratch volume | A/B | KVM check against real device/API if required; actual guest, sufficient storage, clean reset and SSH/console; no fallback to fake acceleration. |
| Remote console / video capture / virtual media | B/C | Independently reachable, bounded sessions and capture; approved protected input redaction; true boot recovery. |
| Separate site gateway and hard stop | C | Independently powered/accounted, survives test target power/OS failure; local operator/emergency stop; exclusive actuator control and authenticated readback. |
| Rated managed power / ATX controller | C power/reset | Actual capability and independent readback, appropriate electrical ratings and safe-state limit; use qualified personnel for installation if required. |
| Programmable USB/HDMI/DP link control and real displays | C port/hotplug | Observe actual link/HPD/data or power state, identify both ends and generations, capture actual frame/sensor; switches vary and cannot promise true disconnect. |
| Network/AP, radio/audio/storage fixtures | C domain tests | Isolated LAN/RF environment where appropriate, resettable removable media, independent loopback/instrumentation, allowed fault duration. |
| Optional measurement equipment | Timing/security/power evidence | Calibrated sensor and timestamp uncertainty; retain calibration metadata; no unsupported precision claims. |
| Private artifact store and offline backups | All | Bounded capacity, verified mount and access, encrypted/approved private evidence lane, continuity of state on restore. |

Possible existing tools for remote console, automation and hardware control are evaluated under [boundary policy](BOUNDARIES.md). Actual chosen models, site addresses, keys, MAC/IP/serial topology, operator identities and private machine records live in protected instance inventory, never in Git. Use a simulated harness before connecting an actuator; only real execution qualifies real equipment. Commission each actual mechanism using the [fixture model](FIXTURES.md), including alias-aware conflict closure, capability/observer grade, calibration, independent failure-domain and recovery proofs.

## 2. Provisioning and enrollment

1. Authenticate the owner/operator and verify the asset is dedicated, permitted to erase/restart, has no production/customer data, and meets site safety limits.
2. Inventory and isolate management network, control endpoint, target network, artifact storage, power and shared dependency groups. No public console or guest password service; controller credentials must never enter DUT/guest. Enroll site/gateway through scoped one-use credentials and record independent identity & recovery route.
3. Provision pinned host packages/tools once through a reviewed image/config; verify actual CPU, virtualization, storage mount/UUID, private directory ownership, capability inventory, clocks, network isolation, limits and app versions. Do not install mutable tools during untrusted jobs.
4. Enroll fixture identity and generation, ports, actuator scope, observer/calibration, physical class, reset image, applicable profile, policy and operator requirements. A root-owned fixture label alone is insufficient; validate consumer-specific fixture contract as required.
5. Run read-only preflight; simulate bounded operations; independently prove controlled low-risk actual operation, recovery/boot, capture, hard stop, credential separation and reset. Obtain explicit approval for destructive/hazard classes and verify local safe limits before activation.
6. Register eligible profile(s) with independent operator/verifier review and health TTL; any material hardware, cable, firmware/OS, tools, gateway key or isolation change invalidates eligibility until reassessed. Keep proof in private instance records.

Never commandeer or alter another project’s self-hosted runners, shared data, disk volumes or protected CI environments. Measure spare capacity; use separate identities and storage roots. No generic production fleet credentials. Existing CI may remain the submission layer but a public PR may not run privileged host workflows directly.

## 3. Normal run and fault/recovery procedure

- Queue a source-pinned immutable request; preflight reports *eligible/blocked* plus reason. Confirm required resource identity and budget, separate operator approval if necessary. Reserve exclusive topology dependencies. Stage immutable image/artifacts on private run scratch; independently verify before boot/install.
- Fresh fixture boot/generation, baseline, recovering capability and measurement availability precede dispatch. Run finite case inventory and real independent observers; record original deadlines. For human cases notify operator, broker time-limited protected interaction, wait only within bounds; operator denial/expiry is recorded, not circumvented.
- On network loss, stale lease, lost acknowledgement, unknown identity or missing observer, stop new unsafe operations. Execute only specifically preauthorized local safe containment; do not blindly replay. Retain raw bounded failure capture separately, reconcile with independent OOB observations, quarantine when uncertainty remains. If lab controller is down, local safe-state/hard-stop capability remains available.
- Finalize immutable evidence or explicit missing/failure markers and independently admit provenance. An attempt may close with a separate quarantined resource/recovery obligation; verified reset is still required before resource availability. Product semantic verifier remains separate. Cleanup destroys disposable virtual guest or restores physical target to declared clean image and topology, including sensitive-data sanitization. Verify reset/ownership before release; damaged or ambiguous equipment stays quarantined. Missing hardware cannot be manufactured into a passing result.

Illustrative Level C S21 sequence: exact source and required two actual outputs → begin existing product case request → approved link-disconnect operation at external gateway → independent link/identity/first-frame capture plus product oracle → reconnect/reobserve → finalize existing product case through its own Q11 runner; Lab returns its acquisition receipt. This is a future workflow, not evidence that the case ran.

## 4. Maintenance, recovery and scale

Provide a local-first CLI and optional web/operator UI (after core) for doctor, inventory, maintenance, queue reasons, logs, artifacts, operator actions, quarantine, drain, reset/recovery and audit. Support manual step when equipment cannot safely automate physical change. Never infer a manual operation from button click alone; record accountable human action and requisite independent measurement.

- **Storage:** separate immutable base/cache, private scratch, state volume and evidence destination; quotas + reserve space; no fallback to root/shared product volume; checked atomic publication, reference-aware retention, redaction and private access. Keep backup outside the controller/fixture failure domain, test restore and verify provenance before resuming allocation. Use the [artifact availability contract](ARTIFACTS.md) for reviewed exact-byte recovery, protected closure retention, source health, offline staging and cache loss; do not treat a CI cache as the durable copy.
- **Observability:** structured trace IDs, no credentials in logs, telemetry per stage/site/profile; queue age, capacity, health/staleness, deadline misses, unexpected effects, quarantine time, evidence upload failures, retention and budgets; actionable alert routes.
- **Failure runbooks:** revoke grant/key, drain site, stop unsafe effects or hard stop, independently inspect physical state, preserve failure evidence, restore controller state and independently reconcile all leases/epochs and last-gateway operation identities before reallocating; manual reimage/re-enroll only after authorized incident disposition. A restored snapshot is not a restoration of live hardware authority.
- **Upgrade:** reviewed versioned manifests, provider compatibility and migrations, signed packages, rollback and migration recovery; do not upgrade mid-run (unless explicitly the test). Requalify affected profiles; never auto-enroll previously quarantined hardware.
- **Distributed:** qualify one site before adding sites; separate management/data plane, scoped outbound connections, healthy storage durability and lease/fence proof, per-site power/control independent of global controller. No new hazardous work during partition. Before production HA profile, test failover and independent restore across actual controllers/sites. Multi-tenant isolation requires separate review and real isolation evidence before onboarding unrelated parties.
- **Cost/efficiency:** size by measured queue/concurrency, actual RAM/disk/capture and fixture duty cycle, reuse pinned image/build bytes and optional on-demand hosts for compatible virtual lanes, retain all required qualification; no forced purchase or paid service, no fixed universal cost promise. Resource selector never trades required safety/evidence grade for price.

## 5. Suggested execution order for the first lab

Provisioning decisions can proceed concurrently with source work, only after operator agreement on hardware/location/budget. First use locally isolated A harness then bring up remote A/B with actual qualified KVM. Independently set up out-of-band control and safe test-only C machine; provision C from a clean supported installer, prove control and recovery with non-hazardous cases before peripheral/fault cases. Product runner/oracle prerequisites are upstream. Keep existing product CI operational until exact-source parity and independently reviewed handover. Track missing equipment, operator slots, product prerequisites and acquisition lead times as blocked dependencies, not fake successes. 
