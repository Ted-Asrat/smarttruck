# SmartTruck Architecture Traceability Matrix

## Document Control

| Field | Value |
| --- | --- |
| Project | SmartTruck Unloading System |
| Engineering OS phase | Phase 3 — System Architecture and Interface Design |
| Document | Architecture Traceability Matrix |
| Version | 0.1 |
| Status | Draft |
| Date | 2026-08-14 |
| Owner | Tewodros Asrat |

## 1. Purpose

This document provides architecture-level traceability for SmartTruck Phase 3 — System Architecture and Interface Design.

It connects approved Phase 2 requirements, governing engineering decisions, and Phase 2 gate conditions to the Phase 3 architecture that implements their design intent.

The traceability relationship is:

```text
approved requirement, decision, or gate condition
        ↓
Phase 3 architectural component, interface, or spatial convention
        ↓
planned verification method
        ↓
later implementation, test, evaluation, inspection, or demonstration evidence
```

This matrix supports:

- Confirmation that architecture-driving requirements are represented by the Phase 3 design
- Confirmation that governing engineering decisions remain reflected in the architecture
- Confirmation that Phase 2 gate conditions remain enforced during Phase 3
- Identification of the architecture artifact and section responsible for each mapped concern
- Planning of later verification without fabricating implementation evidence
- `NFR-TEST-03` requirement-to-verification traceability
- Phase 3 gate review and later implementation readiness

This document does not replace or duplicate the complete Phase 2 requirements traceability matrix.

The approved Phase 2 requirements baseline remains authoritative for the full set of stakeholder needs, use cases, functional requirements, non-functional requirements, priorities, and original verification methods.

This Phase 3 matrix focuses on the requirements and decisions that materially constrain:

- System decomposition
- Module and interface boundaries
- RGB-D spatial processing
- Coordinate frames and units
- Camera back-projection
- Camera-to-arm-base transformation
- Controller-ready output
- Synthetic ground truth
- Evaluation
- Validity and failure behavior
- Configuration
- Verification architecture
- MVP scope boundaries

Architecture traceability does not constitute executable verification evidence.

Implementation, testing, quantitative evaluation, and demonstration evidence shall be added only when those activities have actually occurred and are authorized by the applicable Engineering OS phase gate.

## 2. Traceability Scope and Rules

### 2.1 Authoritative Sources

Architecture traceability shall be derived from the repository artifacts that define the approved SmartTruck baseline and current Phase 3 architecture.

Primary sources include:

- `phase_02_requirements/traceability_matrix.md`
- `phase_02_requirements/phase_gate.md`
- `decision_log.md`
- `phase_03_architecture/system_architecture.md`
- `phase_03_architecture/interface_contracts.md`
- `phase_03_architecture/coordinate_systems.md`

Repository evidence is authoritative when it conflicts with conversational memory.

### 2.2 Selective Architecture-Driving Scope

This matrix shall not reproduce every approved Phase 2 requirement.

It shall include requirements that materially constrain the current Phase 3 architecture as identified by the completed Phase 3 artifacts.

The current architecture-driving requirement set is the union of the governing requirements declared by:

- `system_architecture.md`
- `interface_contracts.md`
- `coordinate_systems.md`

The current selective set contains:

- 18 functional requirements
- 8 non-functional requirements

All other approved Phase 2 requirements remain valid and authoritative even when they do not receive a separate row in this Phase 3 matrix.

### 2.3 Governing Decision Scope

The matrix shall include approved engineering decisions that materially constrain the current architecture.

The current decision set is the union of the governing decisions declared by the three completed Phase 3 architecture artifacts.

The current selective set contains 13 governing decisions.

A decision may map to more than one architecture artifact or section.

### 2.4 Phase 2 Gate-Condition Scope

All nine conditions attached to the approved Phase 2 gate shall be traced through Phase 3.

Gate-condition traceability shall confirm that Phase 3 continues to preserve:

- Architecture-before-implementation sequencing
- Requirement and decision traceability
- Explicit coordinate frames, units, transformations, validity, and uncertainty
- Separation of controller-ready output from physical actuator commands
- Exclusion of robotics-control implementation from the current MVP
- Separation of synthetic quantitative evidence from later real-image observations
- Evidence requirements for operational, ergonomic, safety, and real-time claims
- Employer-neutral public materials
- Later traceability updates when implementation or verification evidence becomes available

### 2.5 Requirement Identity

Every mapped functional and non-functional requirement shall retain its authoritative Phase 2 identifier.

Requirement identifiers shall not be renamed, renumbered, or reinterpreted in this matrix.

The Phase 2 requirements artifacts remain authoritative for the complete normative requirement wording.

### 2.6 Requirement Priority and Source

Where requirement priority or originating source is shown, it shall remain consistent with the approved Phase 2 requirements traceability matrix.

This Phase 3 artifact shall not silently change:

- `Must`
- `Should`
- Requirement source
- Governing Phase 2 decision references

Any material requirement change shall follow the Engineering OS requirements and decision process.

### 2.7 Architecture Mapping

Each traceability row shall identify the Phase 3 artifact and section or architectural element that materially addresses the mapped requirement, decision, or gate condition.

Applicable architecture references may include:

- System subsystem or component
- End-to-end data-flow section
- Module or configuration boundary
- Interface contract
- Coordinate-system convention
- Error or validity rule
- Controller boundary
- Synthetic ground-truth boundary
- Evaluation architecture
- Verification section

A row may reference multiple architecture locations when the concern crosses subsystem boundaries.

### 2.8 Mapping Specificity

Architecture references shall be specific enough for a reviewer to locate the relevant design definition.

References should identify:

- Artifact name
- Section number
- Section title or architectural responsibility when useful

A filename alone should not be used when a more precise section reference is available.

### 2.9 Governing Decision Mapping

Requirement rows shall preserve governing decision references when those decisions materially constrain the architecture.

Phase 3 decisions introduced after the Phase 2 baseline may also be included when they clarify architecture without silently rewriting approved Phase 2 requirements.

In particular, `DEC-016` shall be traced where Euclidean representative-range semantics materially affect:

- Back-projection
- Ground truth
- Evaluation
- Spatial metadata
- Validity behavior

### 2.10 Verification Method

Each architecture-driving requirement shall identify at least one applicable verification method.

Verification methods may include:

- Document inspection
- Requirement traceability review
- Decision consistency review
- Interface walkthrough
- Schema review
- Mathematical review
- Spatial-semantics review
- Failure-path walkthrough
- Synthetic-reference walkthrough
- Controlled executable test
- Quantitative evaluation
- Demonstration evidence

The method shall describe how the mapped architecture or later implementation can be checked without implying that the check has already occurred.

### 2.11 Architecture Evidence Versus Implementation Evidence

Completed Phase 3 architecture documents are valid architecture evidence.

They may demonstrate that a requirement or decision has been represented in the design.

They do not by themselves demonstrate that the future software implementation satisfies that requirement.

The matrix shall distinguish:

- Architecture evidence that currently exists
- Planned executable verification
- Later implementation, test, evaluation, inspection, or demonstration evidence

### 2.12 No Fabricated Evidence

Missing implementation or verification evidence shall be recorded explicitly as pending or planned.

The matrix shall not invent:

- Test results
- Accuracy results
- Runtime measurements
- Safety evidence
- Operational evidence
- Physical robot evidence
- Real-time performance evidence

### 2.13 Traceability Direction

The matrix shall support forward traceability:

```text
requirement / decision / gate condition
        ↓
architecture
        ↓
verification
        ↓
evidence
```

It shall also support reverse review from a Phase 3 architectural element back to the approved requirement, decision, or gate condition that justifies it.

### 2.14 Multiple Mappings

A single requirement or decision may map to multiple Phase 3 architecture sections.

Likewise, one architecture section may satisfy or constrain multiple requirements and decisions.

Traceability shall represent these relationships explicitly rather than forcing an artificial one-to-one mapping.

### 2.15 Scope Boundary

A traceability row shall not imply capabilities beyond the approved MVP.

In particular, architecture mappings shall not be interpreted as evidence of:

- Robotic reachability
- Inverse-kinematics feasibility
- Collision-free motion
- Grasp feasibility
- Actuator execution
- Safety certification
- Physical unloading performance
- Verified real-time operation

### 2.16 Prediction and Ground-Truth Separation

Traceability involving synthetic evaluation shall preserve the distinction between:

- Perception inputs
- Perception predictions
- Blender-authoritative ground truth

Architecture evidence shall not imply that ground-truth answer data is part of the normal prediction path.

### 2.17 Evidence Updates

When implementation, tests, controlled experiments, evaluations, inspections, or demonstrations later produce evidence, the applicable traceability rows shall be updated with references to the actual repository artifacts.

Existing architecture references shall remain unless the architecture itself changes through the Engineering OS process.

### 2.18 Phase 3 Gate Use

This matrix shall support the Phase 3 gate by allowing reviewers to determine whether:

- Architecture-driving requirements are represented
- Governing decisions are preserved
- Phase 2 gate conditions remain satisfied
- Planned verification is identifiable
- Unsupported implementation claims have not been introduced
- Remaining evidence obligations are explicit

## 3. Verification-Evidence Status

The following status vocabulary shall be used consistently in this Phase 3 traceability matrix.

| Status | Meaning |
| --- | --- |
| Architecture Defined | The requirement, decision, or gate condition is represented explicitly in the completed Phase 3 architecture artifacts |
| Planned | A later executable test, evaluation, inspection, demonstration, or other verification activity has been identified but has not yet been performed |
| Pending | Required implementation or verification evidence does not yet exist |
| Verified | Actual implementation, test, evaluation, inspection, or demonstration evidence exists and is referenced |
| Deferred | Verification or evidence is intentionally postponed under an approved scope or phase decision |
| Not Applicable | The evidence category does not apply to the specific traceability row |

### 3.1 Architecture Evidence

`Architecture Defined` means that the current Phase 3 design contains an explicit architectural representation of the mapped concern.

Applicable architecture evidence may include:

- `system_architecture.md`
- `interface_contracts.md`
- `coordinate_systems.md`
- `architecture_traceability.md`
- `decision_log.md`
- The approved Phase 2 gate and requirements artifacts where they remain governing inputs

This status verifies design representation only.

It does not prove that later implementation behaves correctly.

### 3.2 Planned Verification

`Planned` shall be used when the architecture identifies how a requirement, decision, or gate condition should later be verified.

Examples include:

- Controlled unit or integration test
- JSON schema validation
- Synthetic spatial evaluation
- Transformation round-trip test
- Failure-path test
- Configuration inspection
- Source-code inspection
- Demonstration review

A planned activity shall not be reported as completed evidence.

### 3.3 Pending Evidence

`Pending` shall be used when implementation or executable verification evidence is still required but has not yet been produced.

During Phase 3, many rows are expected to contain:

```text
Architecture Status = Architecture Defined
Implementation / Verification Evidence = Pending
```

This is the expected state before implementation is authorized.

### 3.4 Verified Evidence

`Verified` shall be used only when actual evidence exists in the repository or another explicitly referenced approved evidence location.

Applicable evidence references may include:

- Automated test result
- Test file and passing execution record
- Evaluation report
- Controlled experiment result
- Inspection record
- Demonstration record
- Schema-validation result
- Quantitative metric artifact

A verification claim shall not be marked `Verified` solely because the architecture describes the intended behavior.

### 3.5 Deferred Evidence

`Deferred` shall be used only when the missing verification activity or evidence is intentionally postponed under an approved decision, phase boundary, or scope constraint.

The traceability row shall identify the applicable reason or decision when material.

Deferred shall not be used to hide incomplete work that is required for the current phase gate.

### 3.6 Evidence Integrity

Evidence status shall remain conservative.

When uncertain between two states, the matrix shall use the state that makes fewer claims.

In particular:

- Defined architecture is not implementation evidence.
- Planned testing is not executed testing.
- Synthetic evaluation is not real-world validation.
- A coordinate transform definition is not proof of spatial accuracy.
- Controller-ready data is not proof of physical robot execution.
- No unsupported safety, operational, or real-time outcome shall be marked verified.

### 3.7 Status Evolution

A typical requirement may progress through:

```text
Architecture Defined
        ↓
Planned
        ↓
Pending implementation / execution
        ↓
Verified
```

The exact sequence may vary by requirement.

Status changes shall be based on new repository evidence rather than elapsed time or conversational assertion.

## 4. Phase 2 Gate-Condition Traceability

The Phase 2 requirements gate was approved with nine conditions.

All nine conditions remain governing constraints during Phase 3.

| Gate Condition | Phase 2 Constraint | Phase 3 Architecture Mapping | Planned Verification | Architecture Status | Later Evidence Status |
| --- | --- | --- | --- | --- | --- |
| GC-01 | Phase 3 remains architecture and interface design; perception implementation does not begin during Phase 2 closure or Phase 3 architecture definition. | `system_architecture.md` §2 Architecture Scope; §15 Phase 3 Architecture Status; `interface_contracts.md` §2 Interface Design Scope; §20 Phase 3 Interface Status; `coordinate_systems.md` §2 Scope; §19 Phase 3 Coordinate-System Status | Inspect Phase 3 artifacts and Git history; confirm no perception implementation is introduced before Phase 3 gate approval. | Architecture Defined | Pending |
| GC-02 | Phase 3 architecture remains traceable to approved Phase 2 requirements and decisions. | `system_architecture.md` §13.3 Architecture Traceability and §14.4 Requirement and Decision Traceability; `interface_contracts.md` §19.8 Requirement-to-Evidence Traceability; `coordinate_systems.md` §18.26 Requirement and Decision Traceability; this matrix | Verify all declared architecture-driving FR/NFR/DEC identifiers resolve and map to explicit architecture locations and planned verification. | Architecture Defined | Pending |
| GC-03 | Coordinate frames, units, transformations, validity states, and uncertainty handling remain explicit in interface definitions. | `system_architecture.md` §10 Error, Validity, and Uncertainty Propagation; `interface_contracts.md` §5 Shared Interface Conventions, §10 Coordinate-Transformation Interface, §18 Validity, Error, and Unavailable-Value Semantics; `coordinate_systems.md` §§5–17 | Perform spatial-semantics review, frame/unit consistency inspection, transform-direction review, and validity/failure walkthroughs. | Architecture Defined | Pending |
| GC-04 | Controller-ready output remains separated from physical actuator commands. | `system_architecture.md` §11 Perception-to-Controller Boundary; `interface_contracts.md` §13 Controller-Ready Output Interface; controller-output scope statements excluding physical actuator execution | Inspect controller-facing architecture and representative later JSON schema; confirm outputs remain perception data and contain no physical actuator commands. | Architecture Defined | Pending |
| GC-05 | Physical actuation, reachability, inverse kinematics, collision avoidance, motion planning, grasp execution, and safety-rated control remain outside the current MVP implementation boundary. | `system_architecture.md` §2 Architecture Scope and §11 Perception-to-Controller Boundary; `interface_contracts.md` interface scope and robotics-control exclusion rules; `coordinate_systems.md` §§4, 8, 12, 15, 19 scope-boundary statements | Perform scope-boundary inspection and later source-code dependency review; confirm perception modules do not implement or depend on robotics-control functionality. | Architecture Defined | Pending |
| GC-06 | Synthetic quantitative results and later real-image or recorded observations remain clearly distinguished. | `system_architecture.md` §12.6 Synthetic Quantitative Evaluation and §12.7 Real or Recorded Data Evaluation; `interface_contracts.md` §15.16 Synthetic Quantitative Evidence Contract and §15.17 Real or Recorded Data Boundary; §14.14 Prediction and Ground-Truth Separation Contract | Inspect evaluation records and later reports; confirm synthetic quantitative metrics are labeled separately from real/recorded qualitative observations. | Architecture Defined | Pending |
| GC-07 | Operational, ergonomic, safety, and real-time claims require appropriate measured evidence before being presented as verified outcomes. | `system_architecture.md` §14.5 Architecture Consistency Checks and §14.6 Verification Boundary; `interface_contracts.md` §19.9 Artifact Completion Checks and §19.10 Verification Boundary; `coordinate_systems.md` §18.27 Artifact Completion Checks and §18.28 Verification Boundary | Review public-facing reports and evaluation artifacts; confirm outcome claims are supported by actual measured evidence and are not inferred from architecture alone. | Architecture Defined | Pending |
| GC-08 | Public project materials remain employer-neutral. | `system_architecture.md` §14.5 Architecture Consistency Checks; `interface_contracts.md` §19.9 Artifact Completion Checks; `coordinate_systems.md` §18.27 Artifact Completion Checks | Run employer-specific/proprietary-content scans and manually inspect public-facing artifacts before Phase 3 gate approval and publication. | Architecture Defined | Pending |
| GC-09 | Requirements traceability is updated when later implementation, test, evaluation, inspection, or demonstration evidence becomes available. | `system_architecture.md` §13.3 Architecture Traceability and §14.4 Requirement and Decision Traceability; `interface_contracts.md` §19.8 Requirement-to-Evidence Traceability; this document §2.17 Evidence Updates and §3 Verification-Evidence Status | At later phase gates, verify actual evidence artifacts are linked to applicable requirement rows and statuses are updated conservatively. | Architecture Defined | Pending |

### 4.1 Gate-Condition Coverage

Current Phase 3 architecture coverage:

```text
Phase 2 gate conditions traced: 9 / 9
```

All nine Phase 2 approval conditions have an explicit Phase 3 architecture mapping and planned verification method.

### 4.2 Gate-Condition Evidence Boundary

The current `Architecture Defined` status means the Phase 3 artifacts explicitly preserve each gate condition.

The `Pending` later-evidence status remains appropriate because:

- Implementation has not yet been authorized.
- Executable verification has not yet been completed.
- Operational evidence has not yet been produced.
- Physical robot behavior is outside the current MVP boundary.
- Public claims shall remain limited to evidence actually produced.

Final satisfaction of conditions that depend on implementation or later evidence shall be assessed at the applicable future Engineering OS gate.

## 5. Functional Requirement Architecture Traceability

The following functional requirements are the architecture-driving FRs explicitly identified by the completed Phase 3 artifacts.

The authoritative requirement wording remains in the approved Phase 2 requirements baseline.

| Requirement | Phase 2 Source | Priority | Governing Decision(s) | Phase 3 Architecture Mapping | Planned Verification | Architecture Status | Later Evidence Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `FR-DEPTH-03` | UC-01, SN-CTRL-02, SN-CV-04, DEC-005, DEC-006 | Must | DEC-005, DEC-006, DEC-016 | `interface_contracts.md` §8.6 Representative-Range Contract and §8.11 Synthetic Evaluation Relationship; `coordinate_systems.md` §11.5–§11.11 measurement/range semantics, §15.7 Representative-Range Ground Truth, §18.5–§18.6 range verification | Use controlled synthetic objects at known camera-relative geometry; confirm mask-associated spatial samples produce Euclidean `representative_range` compatible with Blender ground truth and not silently with axial `Z_c`. | Architecture Defined | Pending |
| `FR-DEPTH-05` | UC-01, SN-CTRL-04, SN-CV-03, SN-SW-02 | Must | — | `interface_contracts.md` §8.9 Unit-Preservation Contract; `coordinate_systems.md` §10.3 Normalized Depth Input Unit, §10.4 Representative-Range Unit, §10.10–§10.12 unit metadata/conversion/validity | Provide depth input with explicit units; confirm normalized depth/range preserves or explicitly converts unit semantics and exposes the resulting unit downstream. | Architecture Defined | Pending |
| `FR-GEO-01` | UC-01, SN-CTRL-02, SN-CV-04, SN-MECH-01, DEC-006, DEC-007, DEC-008 | Must | DEC-006, DEC-007, DEC-008, DEC-016 | `interface_contracts.md` §9.2 Interface Purpose, §9.7 Visible-Geometry Contract, §9.10 Synthetic Evaluation Relationship; `coordinate_systems.md` §11 Camera Intrinsics and Back-Projection Convention, §15.3 Camera-Frame Ground Truth, §15.6 Representative Visible-Object Ground Truth | Reconstruct camera-frame XYZ for controlled synthetic objects and compare with compatible Blender-authoritative camera-frame reference positions using the same representative-position convention. | Architecture Defined | Pending |
| `FR-GEO-02` | UC-01, SN-CTRL-04, SN-MECH-06, SN-SW-02, DEC-008 | Must | DEC-008 | `interface_contracts.md` §9.5 Camera-Frame Identification Contract; `coordinate_systems.md` §7 Camera Coordinate Frame and §16.4 Camera-Frame Position Metadata | Inspect representative spatial records; confirm every valid initial XYZ position identifies the applicable `camera_frame_id` and cannot be confused with observation `frame_id`. | Architecture Defined | Pending |
| `FR-GEO-03` | UC-01, SN-CV-03, SN-CTRL-02, SN-SW-02, DEC-008 | Must | DEC-008, DEC-016 | `interface_contracts.md` §9.4 Back-Projection Contract and §9.9 Calibration Traceability; `coordinate_systems.md` §11.1–§11.9 camera model and back-projection semantics, §18.3–§18.6 back-projection verification | Use known intrinsics and synthetic geometry; verify axial-depth and Euclidean-range back-projection use the correct equations and reconstruct compatible camera-frame XYZ. | Architecture Defined | Pending |
| `FR-GEO-04` | UC-01, SN-CTRL-04, SN-CV-03, SN-SW-02 | Must | — | `interface_contracts.md` §9.6 Unit Contract; `coordinate_systems.md` §10.5 XYZ Position Units and §16.4 Camera-Frame Position Metadata | Inspect valid reconstructed XYZ records; confirm each position has an explicit physical unit consistent with the configured spatial unit system. | Architecture Defined | Pending |
| `FR-GEO-05` | UC-01, AF-03, AF-04, SN-CTRL-07, SN-SW-06 | Must | — | `interface_contracts.md` §9.8 Required Input Validity and §9.11 Failure Behavior; `coordinate_systems.md` §17.6 Camera-Reconstruction Validity, §17.7 Calibration Failure, §17.8 Coordinate-Frame Validity, §17.9 Unit Validity, §18.19 Invalid Calibration Walkthrough | Exercise valid and invalid depth/range, calibration, frame, and unit inputs; confirm invalid geometry inputs cannot produce valid camera-frame XYZ. | Architecture Defined | Pending |
| `FR-TRANS-01` | UC-01, SN-CTRL-03, SN-CTRL-04, SN-MECH-02, SN-MECH-06, DEC-008 | Must | DEC-008 | `interface_contracts.md` §10.2 Interface Purpose and §10.9 Arm-Base Position Contract; `coordinate_systems.md` §12 Camera-to-Arm-Base Transformation Relationship, §13 Transformation Direction and Notation, §18.9 Camera-to-Arm Transformation Check | Transform known synthetic camera-frame positions using authoritative camera/arm pose relationships and compare resulting arm-base coordinates with compatible Blender ground truth. | Architecture Defined | Pending |
| `FR-TRANS-02` | UC-01, AF-04, SN-CTRL-04, SN-CTRL-07, SN-SW-06 | Must | — | `interface_contracts.md` §10.5 Transformation-Data Validation Contract; `coordinate_systems.md` §12.13 Transformation Validation, §14.10–§14.12 numeric/shape/rigid-transform validation, §17.10 Transformation Validity, §18.13 Rigid-Transform Structure Check | Provide valid, malformed, incomplete, non-finite, reflected, and frame-incompatible transforms; confirm only valid rigid transformations are accepted. | Architecture Defined | Pending |
| `FR-TRANS-03` | UC-01, SN-CTRL-04, SN-MECH-06, SN-SW-02 | Must | — | `interface_contracts.md` §10.7 Coordinate-Frame Traceability Contract; `coordinate_systems.md` §12.7 Transformation Metadata, §13.10 Transformation Direction Metadata, §16.6 Arm-Base Position Metadata, §16.7 Transformation Traceability | Inspect transformed records; confirm source frame, destination frame, `transform_id`, direction, units, and original camera-frame position remain traceable. | Architecture Defined | Pending |
| `FR-TRANS-04` | UC-01, AF-04, SN-CTRL-07, SN-SW-06 | Must | — | `interface_contracts.md` §10.11 Transformation Failure Contract; `coordinate_systems.md` §12.16 Failure Behavior, §17.10–§17.15 transformation validity and propagation, §18.20–§18.21 transformation/mismatch walkthroughs | Exercise missing, invalid, and wrong-direction transforms; confirm arm-base XYZ and dependent arm-relative quantities remain unavailable and failure is explicit. | Architecture Defined | Pending |
| `FR-DIST-01` | UC-01, SN-CTRL-02, SN-CV-04 | Must | — | `interface_contracts.md` §11.4 Camera-to-Object Distance Contract; `coordinate_systems.md` §11.11 Representative Range and Position Consistency and §17.13 Distance Validity | Use synthetic objects at known camera-relative positions; calculate camera-to-object distance from valid camera-frame geometry and compare with compatible Blender ground truth. | Architecture Defined | Pending |
| `FR-DIST-02` | UC-01, SN-CTRL-03, SN-MECH-02, SN-MECH-06 | Must | — | `interface_contracts.md` §11.5 Arm-to-Object Distance Contract and §11.9 Arm-Reference Contract; `coordinate_systems.md` §12.14 Relationship to Arm-Relative Distance, §15.13 Arm Reference Ground Truth, §17.13 Distance Validity | Use known arm-base reference and object positions; confirm arm-to-object distance is calculated only from compatible valid arm-base-frame quantities and matches synthetic ground truth. | Architecture Defined | Pending |
| `FR-DIST-03` | UC-01, SN-CTRL-04, SN-SW-02 | Must | — | `interface_contracts.md` §11.7 Unit Contract; `coordinate_systems.md` §10.7 Distance Units and §16.9 Unit Traceability | Inspect reported distance records and verify explicit physical units are present and consistent with the project coordinate/unit configuration. | Architecture Defined | Pending |
| `FR-DIST-04` | UC-01, AF-04, AF-09, SN-CTRL-07, SN-SW-06 | Must | — | `interface_contracts.md` §11.8 Distance Validity Contract and §11.12 Failure Behavior; `coordinate_systems.md` §17.13–§17.15 distance and dependency validity | Exercise invalid camera positions, transforms, arm references, frame relationships, and units; confirm invalid spatial inputs do not generate misleading valid distances. | Architecture Defined | Pending |
| `FR-OUTPUT-03` | UC-01, SN-CTRL-01, SN-CTRL-02, SN-CTRL-03, SN-CTRL-04, SN-CTRL-06, SN-CTRL-07, DEC-005, DEC-006, DEC-007, DEC-008 | Must | DEC-005, DEC-006, DEC-007, DEC-008, DEC-016 | `system_architecture.md` §11 Perception-to-Controller Boundary; `interface_contracts.md` §13.4 Conceptual Controller Object Record, §13.6 One-Record-Per-Detection Contract, §13.8–§13.11 spatial/validity/target contracts; `coordinate_systems.md` §16.18 Persistent and Controller-Facing Records | Generate representative controller-ready JSON for multi-object frames; confirm one object record per detection and correct association of available masks, confidence, validity, range, camera XYZ, arm-base XYZ, frames, units, distance, and target state. | Architecture Defined | Pending |
| `FR-OUTPUT-04` | UC-01, SN-CTRL-04, SN-CTRL-06, SN-SW-02 | Must | — | `interface_contracts.md` §13.9 Coordinate-Frame and Unit Contract and §13.14 Schema Validation Contract; `coordinate_systems.md` §10 Measurement Units and §16.18 Persistent and Controller-Facing Records | Validate representative controller-ready JSON; confirm spatial fields are interpretable through explicit coordinate-frame identifiers and measurement units. | Architecture Defined | Pending |
| `FR-SYN-07` | UC-03, SN-CV-01, SN-SW-03, SN-SW-04 | Must | DEC-013 | `system_architecture.md` §9 Configuration Architecture and §12.6 Synthetic Quantitative Evaluation; `interface_contracts.md` §14.11 Reproducibility Contract | Generate the same controlled synthetic configuration with the same random seed more than once; compare object placement, metadata, and other documented deterministic outputs. | Architecture Defined | Pending |

### 5.1 Functional Requirement Coverage

Current selective Phase 3 functional-requirement coverage:

```text
Architecture-driving FRs identified: 18
Architecture-driving FRs mapped:     18
Unmapped architecture-driving FRs:    0
```

Every functional requirement explicitly identified as architecture-driving by the completed Phase 3 artifacts has:

- An authoritative Phase 2 identifier
- Preserved source and priority
- Applicable governing-decision references
- At least one explicit Phase 3 architecture location
- A planned verification method
- An architecture status
- A later-evidence status

### 5.2 Functional Requirement Evidence Boundary

All 18 rows currently use:

```text
Architecture Status    = Architecture Defined
Later Evidence Status  = Pending
```

This reflects the current phase correctly.

The architecture defines how these requirements are represented and how they should later be verified, but implementation and executable verification have not yet been authorized or completed.

## 6. Non-Functional Requirement Architecture Traceability

The following non-functional requirements are the architecture-driving NFRs explicitly identified by the completed Phase 3 artifacts.

The authoritative requirement wording remains in the approved Phase 2 requirements baseline.

| Requirement | Phase 2 Source | Priority | Governing Decision(s) | Phase 3 Architecture Mapping | Planned Verification | Architecture Status | Later Evidence Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `NFR-MOD-01` | SN-SW-01, SN-SW-02, SN-REV-02, DEC-004, DEC-011 | Must | DEC-004, DEC-011 | `system_architecture.md` §6 Major MVP Subsystems; §8 Module and Package Organization, especially §8.2 Proposed Package Responsibilities and §8.4 Dependency Direction | Inspect the later source-code/package structure and compare it with the approved subsystem and package architecture; confirm major pipeline responsibilities remain separated. | Architecture Defined | Pending |
| `NFR-MOD-02` | SN-SW-01, SN-SW-02, SN-CTRL-04, SN-MECH-06, DEC-008, DEC-011 | Must | DEC-008, DEC-011 | `system_architecture.md` §8.2 Proposed Package Responsibilities, §8.5 Shared Data Structures; `interface_contracts.md` §§5–18 detailed interface contracts; `coordinate_systems.md` §16 Spatial Metadata and Traceability | Inspect later module interfaces and documentation; confirm required inputs, outputs, semantic types, coordinate frames, units, validity, and failure behavior remain explicit. | Architecture Defined | Pending |
| `NFR-MOD-03` | SN-SW-03, SN-SW-04, DEC-010, DEC-011 | Should | DEC-010, DEC-011 | `system_architecture.md` §6.11 Cross-Cutting Configuration Support and §9 Configuration Architecture, especially §9.2 Separation From Processing Logic; `interface_contracts.md` §17 Configuration Interface; `coordinate_systems.md` §16.17 Configuration Traceability | Inspect later implementation and configuration artifacts; confirm major tunable parameters are externalized through documented configuration rather than scattered through processing logic. | Architecture Defined | Pending |
| `NFR-DOC-02` | SN-REV-01, SN-REV-02, SN-MECH-06, SN-SW-01, DEC-004, DEC-008, DEC-013 | Must | DEC-004, DEC-008, DEC-013 | `system_architecture.md` §6 Major MVP Subsystems, §7 End-to-End Data Flow, §13 Related Phase 3 Interface Documents, and §13.5 Public Architecture Documentation; supported by `interface_contracts.md` and `coordinate_systems.md` | Perform architecture-document inspection; confirm a technical reviewer can identify the major MVP subsystems, processing flow, interface boundaries, spatial conventions, and evaluation path without hidden assumptions. | Architecture Defined | Pending |
| `NFR-QUAL-02` | SN-CTRL-04, SN-SW-02, NFR-MOD-02, DEC-008 | Must | DEC-008, DEC-016 | `interface_contracts.md` §5.4 Spatial-Value Convention, §5.5 Measurement-Unit Convention, §§9–11 spatial interfaces; `coordinate_systems.md` §§5–17 frame, axis, unit, transform, metadata, and validity conventions; §18 coordinate-system verification | Inspect representative later spatial modules, records, tests, and controller outputs; verify frames and units are explicit, conversions are documented, camera/arm-base values remain distinct, and Euclidean range semantics remain consistent. | Architecture Defined | Pending |
| `NFR-INT-01` | SN-CTRL-04, SN-CTRL-06, SN-MECH-06, SN-SW-02, FR-OUTPUT-03, DEC-008, DEC-009 | Must | DEC-008, DEC-009 | `system_architecture.md` §11 Perception-to-Controller Boundary; `interface_contracts.md` §13 Controller-Ready Output Interface, especially §13.3–§13.14; §19.4 Controller-Ready Schema Verification; `coordinate_systems.md` §16.18 Persistent and Controller-Facing Records | Validate representative later controller-ready JSON against the documented schema; confirm required fields, semantic types, coordinate frames, units, validity, unavailable-value behavior, target state, and errors are represented consistently. | Architecture Defined | Pending |
| `NFR-INT-02` | SN-CTRL-06, SN-MECH-05, SN-MECH-06, SN-SW-02, DEC-004, DEC-009 | Must | DEC-004, DEC-009 | `system_architecture.md` §11.3 Explicitly Excluded Responsibilities, §11.4 Target-Selection Meaning, §11.5 Interface Independence, §11.6 Boundary Verification; `interface_contracts.md` §13.13 Robot-Control Independence Contract; `coordinate_systems.md` §12.15 Robotics-Control Boundary | Inspect later perception modules, dependencies, and controller schema; confirm no dependency on IK, motion planning, collision checking, grasp execution, actuator control, or reachability determination is introduced. | Architecture Defined | Pending |
| `NFR-TEST-03` | SN-REV-02, SN-REV-03, SN-SW-05 | Must | — | `system_architecture.md` §13.3 Architecture Traceability and §14.4 Requirement and Decision Traceability; `interface_contracts.md` §19.8 Requirement-to-Evidence Traceability; `coordinate_systems.md` §18.26 Requirement and Decision Traceability; this `architecture_traceability.md` | Inspect traceability at later implementation and phase gates; confirm each implemented Must requirement links to at least one documented verification method and actual evidence artifact when evidence exists. | Architecture Defined | Pending |

### 6.1 Non-Functional Requirement Coverage

Current selective Phase 3 non-functional-requirement coverage:

```text
Architecture-driving NFRs identified: 8
Architecture-driving NFRs mapped:     8
Unmapped architecture-driving NFRs:   0
```

Every non-functional requirement explicitly identified as architecture-driving by the completed Phase 3 artifacts has:

- An authoritative Phase 2 identifier
- Preserved source and priority
- Applicable governing-decision references
- At least one explicit Phase 3 architecture location
- A planned verification method
- An architecture status
- A later-evidence status

### 6.2 Non-Functional Requirement Evidence Boundary

All eight rows currently use:

```text
Architecture Status    = Architecture Defined
Later Evidence Status  = Pending
```

`NFR-MOD-03` remains a `Should` requirement exactly as approved in the Phase 2 baseline.

The current architecture defines the intended modularity, interface, configuration, documentation, spatial-quality, controller-integration, and traceability behavior.

Implementation inspection and executable evidence remain pending until the applicable later phase authorizes and performs that work.

## 7. Engineering Decision Architecture Traceability

The following engineering decisions are the governing decisions explicitly identified by the completed Phase 3 architecture artifacts.

The authoritative decision records, rationale, and consequences remain in `engineering_os/decision_log.md`.

| Decision | Authoritative Decision Title | Phase 3 Architecture Mapping | Planned Verification | Architecture Status | Later Evidence Status |
| --- | --- | --- | --- | --- | --- |
| `DEC-003` | Limit the initial release to perception and simulated controller output | `system_architecture.md` §2 Architecture Scope and §11 Perception-to-Controller Boundary; `interface_contracts.md` §13 Controller-Ready Output Interface | Inspect later implementation and demonstrations; confirm the MVP terminates at perception-level target selection and controller-ready output rather than physical robot actuation. | Architecture Defined | Pending |
| `DEC-004` | Confirm RGB-D spatial perception as the primary MVP architecture | `system_architecture.md` §6.2–§6.6 perception/spatial subsystems and §7.1 Primary Perception Flow; `interface_contracts.md` §§6–11 scene, segmentation, depth, reconstruction, transformation, and distance interfaces | Inspect later pipeline implementation and representative runs; confirm synchronized RGB plus depth supports the primary spatial-perception path and that segmentation alone is not treated as sufficient spatial perception. | Architecture Defined | Pending |
| `DEC-005` | Use instance segmentation masks for object-depth association | `system_architecture.md` §6.2 Object Detection and Instance Segmentation and §6.3 Depth Association and Representative Range; `interface_contracts.md` §8.4 Mask-Based Association Contract; `coordinate_systems.md` §11.12 Mask-Based Spatial Support | Exercise multi-object synthetic scenes; confirm depth samples used for an object's spatial estimate originate from its associated instance mask rather than its bounding box as the primary region. | Architecture Defined | Pending |
| `DEC-006` | Distinguish object range from full physical package dimensions | `interface_contracts.md` §8.6 Representative-Range Contract and §9.7 Visible-Geometry Contract; `coordinate_systems.md` §11.6 SmartTruck Representative-Range Semantics, §15.5 Object Pose Versus Evaluation Reference Position, §15.6 Representative Visible-Object Ground Truth, and §15.7 Representative-Range Ground Truth | Inspect spatial outputs and synthetic evaluation records; confirm reported range describes camera-to-visible-object geometry and is not labeled or interpreted as complete package depth or hidden physical dimensions. | Architecture Defined | Pending |
| `DEC-007` | Focus MVP spatial outputs on visible and measurable geometry | `system_architecture.md` §6.3–§6.6 spatial-processing subsystems; `interface_contracts.md` §9.7 Visible-Geometry Contract; `coordinate_systems.md` §11.10 Object-Level Representative Position and §15.6 Representative Visible-Object Ground Truth | Use partially visible or occluded synthetic objects; confirm spatial outputs and evaluation references remain tied to visible/measurable geometry without hidden-surface completion. | Architecture Defined | Pending |
| `DEC-008` | Make camera-to-arm coordinate transformation explicit | `system_architecture.md` §6.5 Coordinate Transformation; `interface_contracts.md` §10 Coordinate-Transformation Interface; `coordinate_systems.md` §§12–14 camera-to-arm relationship, direction, notation, and representation | Use known Blender camera and arm-base poses; verify explicit source/destination frames, transform direction, units, rigid-transform validity, and transformed arm-base coordinates. | Architecture Defined | Pending |
| `DEC-009` | Keep robotic reachability outside the perception subsystem | `system_architecture.md` §11.3 Explicitly Excluded Responsibilities, §11.4 Target-Selection Meaning, and §11.5 Interface Independence; `interface_contracts.md` §13.13 Robot-Control Independence Contract; `coordinate_systems.md` §12.15 Robotics-Control Boundary | Inspect later source dependencies, controller output, and demonstrations; confirm perception does not perform reachability, inverse kinematics, collision avoidance, motion planning, grasp execution, or actuator control. | Architecture Defined | Pending |
| `DEC-010` | Use controlled illumination as the nominal operating condition | `system_architecture.md` §6.1 Synthetic Data Generation and §9 Configuration Architecture; `interface_contracts.md` §14.13 Lighting Configuration Contract | Inspect synthetic-scene configuration and dataset metadata; confirm a documented controlled nominal illumination configuration exists and lighting variations, when used, are recorded separately. | Architecture Defined | Pending |
| `DEC-011` | Use Python as the MVP implementation language | `system_architecture.md` §8 Module and Package Organization, especially §8.1 Proposed Source Package and §8.2 Proposed Package Responsibilities | Inspect later source/package structure; confirm the MVP implementation is organized as the documented modular Python package architecture. | Architecture Defined | Pending |
| `DEC-012` | Use a local manipulation workspace for perception | `system_architecture.md` §4 Architecture Principles, §5 System Context, and §11 Perception-to-Controller Boundary; `coordinate_systems.md` §8 Mechanical-Arm Base Coordinate Frame and §12.15 Robotics-Control Boundary | Inspect later scene configuration, perception inputs, and demonstrations; confirm the MVP evaluates a bounded local manipulation workspace rather than claiming whole-trailer autonomous perception or unloading. | Architecture Defined | Pending |
| `DEC-013` | Use Blender as both simulation environment and ground-truth source | `system_architecture.md` §6.1 Synthetic Data Generation, §7.2 Synthetic Evaluation Flow, §12.1 Evaluation Inputs, and §12.6 Synthetic Quantitative Evaluation; `interface_contracts.md` §14 Synthetic Ground-Truth Interface; `coordinate_systems.md` §9 Synthetic World and Blender Coordinate Conventions and §15 Ground-Truth Coordinate Conventions | Generate controlled Blender scenes and inspect exported RGB/depth/masks/metadata; verify Blender-derived reference data is authoritative for synthetic evaluation while remaining separate from prediction outputs. | Architecture Defined | Pending |
| `DEC-015` | Define Phase 3 as System Architecture and Interface Design | `system_architecture.md` §2 Architecture Scope and §15 Phase 3 Architecture Status; `interface_contracts.md` §2 Interface Design Scope and §20 Phase 3 Interface Status; `coordinate_systems.md` §2 Scope and §19 Phase 3 Coordinate-System Status; this traceability document | Inspect the Phase 3 branch and gate package; confirm work remains architecture, interface, coordinate-system, traceability, and gate definition without perception implementation before approval. | Architecture Defined | Pending |
| `DEC-016` | Define representative object range as Euclidean camera-to-visible-object range | `coordinate_systems.md` §11.5 Spatial-Measurement Semantics, §11.6 SmartTruck Representative-Range Semantics, §11.8 Back-Projection With Euclidean Range, §11.9 Raw Depth Conversion Boundary, §15.7 Representative-Range Ground Truth, §17.5 Measurement-Semantics Validity, and §18.5–§18.6 range verification | Use controlled synthetic geometry with known camera-relative positions; confirm normalized `representative_range` is Euclidean camera-to-visible-object range, remains distinct from axial `Z_c`, and is compared only with semantically compatible ground truth. | Architecture Defined | Pending |

### 7.1 Engineering Decision Coverage

Current Phase 3 governing-decision coverage:

```text
Governing decisions identified: 13
Governing decisions mapped:     13
Unmapped governing decisions:    0
```

Every engineering decision explicitly identified as governing by the completed Phase 3 artifacts has:

- Its authoritative decision identifier
- Its authoritative decision title
- At least one explicit Phase 3 architecture location
- A planned verification method
- An architecture status
- A later-evidence status

### 7.2 Engineering Decision Evidence Boundary

All 13 rows currently use:

```text
Architecture Status    = Architecture Defined
Later Evidence Status  = Pending
```

`Architecture Defined` means the approved decision is explicitly reflected in the Phase 3 design.

`Pending` means implementation, executable verification, quantitative evaluation, source inspection, or later demonstration evidence has not yet been completed where such evidence is applicable.

Decision compliance shall be reassessed at the Phase 3 gate and at later Engineering OS gates as implementation and evidence become available.

## 8. Architecture Coverage Summary

This traceability matrix provides selective architecture-level coverage rather than duplicating the complete Phase 2 requirements baseline.

The current Phase 3 traceability scope consists of:

| Traceability Category | Identified | Mapped | Unmapped | Architecture Status | Later Evidence Status |
| --- | ---: | ---: | ---: | --- | --- |
| Phase 2 gate conditions | 9 | 9 | 0 | Architecture Defined | Pending |
| Architecture-driving functional requirements | 18 | 18 | 0 | Architecture Defined | Pending |
| Architecture-driving non-functional requirements | 8 | 8 | 0 | Architecture Defined | Pending |
| Governing engineering decisions | 13 | 13 | 0 | Architecture Defined | Pending |
| **Total traced items** | **48** | **48** | **0** | **Architecture Defined** | **Pending** |

### 8.1 Coverage Result

Current architecture-traceability coverage:

```text
Phase 2 gate conditions:               9 / 9
Architecture-driving FRs:             18 / 18
Architecture-driving NFRs:             8 / 8
Governing engineering decisions:      13 / 13
------------------------------------------------
Total traced architecture items:      48 / 48
Unmapped traced items:                 0
```

All items declared within the selective Phase 3 architecture-traceability scope have at least one explicit architecture mapping and at least one planned verification method.

### 8.2 Functional Coverage Boundary

The 18 FRs in Section 5 are the union of functional requirements explicitly identified as architecture-driving by:

- `system_architecture.md`
- `interface_contracts.md`
- `coordinate_systems.md`

This does not mean the remaining approved Phase 2 functional requirements are removed, superseded, or unnecessary.

They remain part of the authoritative Phase 2 requirements baseline and shall be traced to implementation and evidence when the applicable later work is authorized.

### 8.3 Non-Functional Coverage Boundary

The eight NFRs in Section 6 are the union of non-functional requirements explicitly identified as architecture-driving by the completed Phase 3 artifacts.

Other approved Phase 2 NFRs remain governing where applicable even when they do not require a dedicated architecture-level row in this document.

### 8.4 Decision Coverage Boundary

The 13 decisions in Section 7 are the union of engineering decisions explicitly identified as governing by the completed Phase 3 architecture artifacts.

Other approved decisions remain authoritative where applicable.

In particular, gate conditions may preserve project-level constraints that do not require a separate decision row in the selective architecture-driving decision set.

### 8.5 Gate-Condition Coverage

All nine conditions attached to the approved Phase 2 gate are traced because they remain explicit constraints on Phase 3 execution and later evidence.

Gate-condition traceability is therefore complete within this document:

```text
Phase 2 gate conditions mapped: 9 / 9
```

### 8.6 Architecture Versus Evidence Coverage

A mapped architecture item is not automatically a verified implementation item.

For the current Phase 3 state:

```text
Architecture definition coverage: Complete for selective scope
Executable verification coverage: Pending
Implementation evidence coverage: Pending
Synthetic quantitative evidence:  Pending
Real/recorded-data evidence:       Pending
Physical robot evidence:           Outside current MVP scope
```

The architecture artifacts define intended behavior, interfaces, spatial conventions, boundaries, and verification plans.

They do not by themselves establish implementation correctness, quantitative accuracy, operational improvement, ergonomic benefit, safety performance, real-time performance, or physical unloading capability.

### 8.7 Forward Traceability Expectation

When later implementation and verification are authorized, traceability shall evolve from:

```text
Phase 2 requirement / decision
        ↓
Phase 3 architecture location
        ↓
Planned verification
        ↓
Implementation artifact
        ↓
Test / inspection / evaluation / demonstration
        ↓
Recorded evidence
        ↓
Updated traceability status
```

Actual evidence references shall be added only after the corresponding work has been performed and preserved in the repository or other approved evidence location.

### 8.8 Coverage Readiness

The current architecture-traceability matrix is coverage-ready for Phase 3 verification because:

- All nine Phase 2 gate conditions are represented.
- All 18 architecture-driving FRs are represented.
- All eight architecture-driving NFRs are represented.
- All 13 governing engineering decisions are represented.
- No traced item is currently unmapped.
- Every traced item has a planned verification method.
- Architecture status and later-evidence status remain explicitly separated.
- Synthetic quantitative evidence remains distinct from real or recorded observations.
- Robotics-control functionality remains outside the current MVP implementation boundary.
- Unsupported operational, ergonomic, safety, real-time, and physical-performance claims are not treated as verified evidence.

Final Phase 3 gate approval still depends on the verification activities defined in Section 9 and the separate Phase 3 gate artifact.

## 9. Traceability Verification

This section defines the verification activities required before `architecture_traceability.md` can be treated as complete for the Phase 3 gate.

Verification shall establish structural completeness, identifier integrity, mapping integrity, evidence-status discipline, scope consistency, and repository hygiene.

### 9.1 Verification Objectives

The traceability artifact shall be checked to confirm that:

1. All nine Phase 2 gate conditions are represented exactly once.
2. All 18 architecture-driving functional requirements are represented exactly once.
3. All eight architecture-driving non-functional requirements are represented exactly once.
4. All 13 governing engineering decisions are represented exactly once.
5. Every FR and NFR identifier resolves to the approved Phase 2 requirements baseline.
6. Every DEC identifier resolves to the authoritative Engineering OS decision log.
7. Every traced item has at least one explicit Phase 3 architecture mapping.
8. Every traced item has a planned verification method.
9. Architecture status remains distinct from later evidence status.
10. No implementation or evaluation evidence is fabricated.
11. Synthetic quantitative evidence remains distinct from real or recorded observations.
12. Robotics-control functionality remains outside the current MVP implementation boundary.
13. Public-facing content remains employer-neutral.
14. Unsupported operational, ergonomic, safety, real-time, or physical-performance claims are not represented as verified outcomes.
15. The Markdown artifact passes repository whitespace and formatting checks.

### 9.2 Verification Methods

Phase 3 traceability verification may use:

- Automated row-count checks
- Duplicate-identifier checks
- Requirement and decision identifier-resolution checks
- Architecture-reference inspection
- Planned-verification-field inspection
- Status-vocabulary checks
- Evidence-language scans
- Robotics-control boundary scans
- Employer-specific or proprietary-content scans
- Unsupported-claim scans
- Manual architecture-consistency review
- `git diff --check`
- `git diff --cached --check` after staging

Automated checks support the review but do not replace engineering judgment where semantic consistency must be assessed manually.

### 9.3 Structural Coverage Check

The expected selective architecture-traceability population is:

```text
Gate conditions:                9
Functional requirements:       18
Non-functional requirements:    8
Engineering decisions:         13
----------------------------------
Total traced items:            48
```

Verification shall confirm:

```text
Expected traced items: 48
Mapped traced items:   48
Unmapped traced items:  0
```

Each traced identifier shall appear exactly once as the primary identifier of its applicable matrix row.

### 9.4 Identifier Resolution Check

All requirement identifiers used as primary FR or NFR rows shall resolve to the approved Phase 2 requirements artifacts.

All engineering-decision identifiers used as primary DEC rows shall resolve to:

```text
engineering_os/decision_log.md
```

Gate-condition identifiers shall resolve to the nine approval conditions recorded in the approved Phase 2 gate artifact.

The verification shall fail if a primary traced identifier is:

- Unknown
- Misspelled
- Duplicated
- Renumbered without authorization
- Referenced as authoritative when it does not exist in the governing repository artifacts

### 9.5 Architecture-Mapping Check

Every row in Sections 4 through 7 shall contain at least one Phase 3 architecture mapping.

Mappings shall refer to applicable locations in:

- `system_architecture.md`
- `interface_contracts.md`
- `coordinate_systems.md`
- This traceability artifact where traceability behavior itself is the architectural concern

A mapping shall identify the architecture location responsible for the concern rather than merely pointing to a governing-requirements list.

Where a requirement or decision spans multiple architectural responsibilities, multiple mappings may be preserved.

### 9.6 Planned-Verification Check

Every traced row shall contain a non-empty planned verification method.

Planned verification shall describe an applicable future:

- Test
- Inspection
- Walkthrough
- Schema validation
- Synthetic evaluation
- Source/dependency review
- Configuration review
- Demonstration

The method shall be specific enough to identify what later evidence would be needed to support a `Verified` status.

### 9.7 Status and Evidence-Integrity Check

The allowed traceability status vocabulary is defined in Section 3.

Current matrix rows shall preserve the distinction:

```text
Architecture Status    = Architecture Defined
Later Evidence Status  = Pending
```

unless an explicitly justified row uses another status defined in Section 3.

Verification shall confirm that no row is marked `Verified` solely because:

- An architecture document exists.
- A requirement is written clearly.
- A verification method has been planned.
- Blender can theoretically provide ground truth.
- A target metric has been defined.
- A future test appears feasible.

`Verified` requires actual preserved evidence.

### 9.8 Synthetic and Real-Data Evidence Check

Traceability verification shall confirm that the artifact does not merge:

- Controlled synthetic quantitative evidence
- Real-image observations
- Recorded-video observations
- Qualitative demonstrations

into one unsupported evidence category.

Blender-authoritative ground truth may support controlled synthetic quantitative verification when the applicable evaluation is actually performed.

Real or recorded observations shall not be represented as equivalent quantitative spatial-accuracy validation unless an independent documented ground-truth method exists.

### 9.9 Robotics-Control Scope Check

The artifact shall be reviewed for accidental expansion into:

- Reachability determination
- Inverse kinematics
- Collision avoidance
- Motion planning
- Grasp execution
- Actuator control
- Safety-rated robot control
- Physical autonomous unloading

References to these topics are permitted only when documenting boundaries, exclusions, future work, or verification that the perception subsystem remains independent from them.

### 9.10 Public-Content and Claim Check

Before Phase 3 gate approval, the artifact shall be scanned and manually reviewed for:

- Employer-specific identifiers
- Proprietary workplace details
- Unsupported operational-performance claims
- Unsupported ergonomic-benefit claims
- Unsupported safety claims
- Unsupported real-time claims
- Unsupported physical robot-performance claims

Representative design assumptions may remain where clearly identified as assumptions rather than verified real-world results.

### 9.11 Repository and Markdown Hygiene Check

Before commit, the artifact shall satisfy:

```text
No unintended trailing whitespace
Exactly one final newline
No unresolved placeholder markers
No malformed primary traceability rows
git diff --check passes
git diff --cached --check passes after staging
```

Repository status shall also be inspected to confirm that only intended tracked artifacts are staged.

### 9.12 Traceability Completion Criteria

`architecture_traceability.md` is ready for the Phase 3 gate only when:

- Structural coverage is 48 / 48.
- No primary traced identifiers are duplicated.
- All primary FR/NFR/DEC identifiers resolve.
- All nine gate conditions are represented.
- Every traced item has an explicit architecture mapping.
- Every traced item has a planned verification method.
- Status terminology is valid and conservative.
- No fabricated implementation or evaluation evidence is present.
- Synthetic and real/recorded evidence boundaries remain explicit.
- Robotics-control scope boundaries remain intact.
- Employer-neutrality and unsupported-claim checks pass.
- Repository whitespace and staged-diff checks pass.

Passing these checks establishes completion of the **architecture traceability artifact**.

It does not establish completion or correctness of the later perception implementation.

### 9.13 Verification Boundary

Phase 3 traceability verification can demonstrate that the architecture is internally traceable and that later evidence requirements are explicitly planned.

It cannot yet demonstrate:

- Perception-model accuracy
- Representative-range accuracy
- Camera-frame position accuracy
- Arm-base position accuracy
- Distance accuracy
- Runtime or real-time performance
- Operational unloading-time improvement
- Ergonomic or safety improvement
- Physical robotic capability

Those outcomes require later implementation and appropriate measured evidence.

## 10. Phase 3 Architecture Traceability Status

The Phase 3 architecture traceability artifact is complete for gate review.

Current architecture-level traceability status:

```text
Phase 2 gate conditions:               9 / 9 mapped
Architecture-driving FRs:             18 / 18 mapped
Architecture-driving NFRs:             8 / 8 mapped
Governing engineering decisions:      13 / 13 mapped
----------------------------------------------------
Total traced architecture items:      48 / 48 mapped
Unmapped traced items:                 0
Automated verification checks:        22 / 22 passed
```

The completed traceability establishes that the approved Phase 2 constraints and the architecture-driving requirements and decisions are explicitly represented in the Phase 3 design.

It also establishes planned verification paths for later implementation and evidence without treating planned work as completed evidence.

Current evidence status remains:

```text
Architecture definition:        Complete for selective Phase 3 scope
Architecture traceability:      Complete for gate review
Implementation evidence:        Pending
Executable verification:        Pending
Synthetic quantitative results: Pending
Real/recorded-data evidence:     Pending
Physical robot evidence:        Outside current MVP scope
```

Completion of this artifact does **not** authorize perception implementation by itself.

The next Engineering OS task is preparation and evaluation of the Phase 3 gate artifact.

Implementation may begin only after the applicable Phase 3 gate explicitly authorizes the next phase.

Until then:

- Approved Phase 2 requirements remain authoritative.
- Phase 3 architecture and interface contracts remain the governing design baseline.
- Coordinate-frame, unit, transformation, validity, and representative-range semantics shall remain explicit.
- Controller-ready output shall remain separate from physical robot commands.
- Robotics-control functionality shall remain outside the current MVP implementation boundary.
- Synthetic quantitative evidence shall remain separate from real or recorded observations.
- Operational, ergonomic, safety, real-time, and physical-performance claims shall remain limited to evidence actually produced.
- Public-facing project material shall remain employer-neutral.
- Later implementation, test, evaluation, inspection, and demonstration evidence shall update traceability when that evidence actually exists.

The architecture traceability artifact is therefore:

```text
COMPLETE — READY FOR PHASE 3 GATE REVIEW
```
