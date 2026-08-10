# SmartTruck Requirements Traceability Matrix

## Document Control

| Field | Value |
| --- | --- |
| Project | SmartTruck Unloading System |
| Engineering OS phase | Phase 2 — Requirements Analysis |
| Document | Requirements Traceability Matrix |
| Version | 0.1 |
| Status | Draft |
| Date | 2026-08-10 |
| Owner | Tewodros Asrat |

## 1. Purpose

This document provides bidirectional traceability across the SmartTruck Phase 2 requirements baseline.

It connects:

- Stakeholder needs
- Use cases
- Functional requirements
- Non-functional requirements
- Governing engineering decisions
- Verification methods
- Verification evidence as implementation progresses

The matrix supports `NFR-TEST-03 — Preserve Requirement-to-Test Traceability`.

Verification evidence may remain `Pending` during Phase 2 when implementation or testing has not yet occurred.

## 2. Traceability Rules

The following rules apply:

1. Every functional and non-functional requirement shall retain its authoritative requirement identifier.
2. Requirement sources shall remain consistent with the originating requirements document.
3. Governing engineering decisions shall be identified where they materially constrain a requirement.
4. Every Must requirement shall identify at least one applicable verification method.
5. Verification evidence shall reference actual artifacts when they exist.
6. Missing implementation evidence during requirements analysis shall be recorded as `Pending`, not fabricated.
7. Traceability shall not imply capabilities outside the approved MVP scope.
8. Repository artifacts are authoritative when they conflict with conversational memory.

## 3. Verification-Evidence Status

| Status | Meaning |
| --- | --- |
| Pending | Requirement defined but implementation/verification evidence does not yet exist |
| Planned | Verification artifact or test has been explicitly planned |
| Verified | Requirement has supporting verification evidence |
| Deferred | Requirement or evidence is intentionally deferred under an approved scope decision |
| Not Applicable | Verification evidence is not applicable to the particular traceability row |

## 4. Stakeholder-Need Coverage

| Stakeholder Need | Priority | Related Use Case(s) | Derived FR/NFR Coverage | Status |
| --- | --- | --- | --- | --- |
| SN-OPS-01 | Should | — | Project-level operational outcome; no direct FR/NFR verification in the perception MVP. Future controlled operational evaluation required. | Deferred |
| SN-OPS-02 | Must | UC-01 | FR-DET-01 | Pending |
| SN-OPS-03 | Must | UC-01 | FR-SELECT-01, FR-SELECT-02, FR-SELECT-03, FR-VIS-04 | Pending |
| SN-OPS-04 | Must | UC-01 | FR-DET-06, FR-DEPTH-02, FR-DEPTH-04, FR-SELECT-04, FR-OUTPUT-05, NFR-REL-01 | Pending |
| SN-OPS-05 | Should | — | FR-VIS-01, FR-VIS-03, FR-VIS-04, FR-VIS-05 | Pending |
| SN-SAFE-01 | Should | — | NFR-SAFE-01, NFR-SAFE-02 | Pending |
| SN-SAFE-02 | Should | — | Project-level worker-exposure outcome; no direct FR/NFR verification in the perception MVP. Future physical-system and ergonomic evaluation required. | Deferred |
| SN-SAFE-03 | Must | — | FR-DET-05, FR-OUTPUT-05, FR-ERROR-03 | Pending |
| SN-SAFE-04 | Must | — | NFR-SAFE-01, NFR-SAFE-02 | Pending |
| SN-SAFE-05 | Must | — | NFR-SAFE-01, NFR-SAFE-02 | Pending |
| SN-CTRL-01 | Must | UC-01 | FR-DET-01, FR-DET-02, FR-DET-03, FR-OUTPUT-03 | Pending |
| SN-CTRL-02 | Must | UC-01 | FR-DATA-02, FR-DEPTH-01, FR-DEPTH-03, FR-GEO-01, FR-GEO-03, FR-DIST-01, FR-OUTPUT-03, FR-VIS-03, NFR-ACC-03 | Pending |
| SN-CTRL-03 | Must | UC-01 | FR-DATA-05, FR-TRANS-01, FR-DIST-02, FR-OUTPUT-03, FR-VIS-03, FR-VIS-05, FR-SYN-04, NFR-ACC-04, NFR-ACC-05 | Pending |
| SN-CTRL-04 | Must | UC-01 | FR-DATA-04, FR-DEPTH-05, FR-GEO-02, FR-GEO-04, FR-TRANS-01, FR-TRANS-02, FR-TRANS-03, FR-DIST-03, FR-OUTPUT-03, FR-OUTPUT-04, NFR-ACC-04, NFR-MOD-02, NFR-QUAL-02, NFR-INT-01 | Pending |
| SN-CTRL-05 | Must | UC-01 | FR-DET-06, FR-SELECT-01, FR-SELECT-02, FR-SELECT-03, FR-SELECT-04, FR-OUTPUT-06, FR-VIS-04, FR-ERROR-03 | Pending |
| SN-CTRL-06 | Must | UC-01 | FR-OUTPUT-01, FR-OUTPUT-02, FR-OUTPUT-03, FR-OUTPUT-04, NFR-INT-01, NFR-INT-02, NFR-SAFE-02 | Pending |
| SN-CTRL-07 | Must | UC-01 | FR-DATA-03, FR-DATA-06, FR-DET-04, FR-DET-05, FR-DET-06, FR-DET-07, FR-DEPTH-02, FR-DEPTH-04, FR-DEPTH-06, FR-GEO-05, FR-TRANS-02, FR-TRANS-04, FR-DIST-04, FR-SELECT-04, FR-OUTPUT-03, FR-OUTPUT-05, FR-OUTPUT-06, FR-ERROR-01, FR-ERROR-02, FR-ERROR-03, FR-ERROR-04, NFR-REL-01, NFR-REL-02, NFR-ROB-02, NFR-SAFE-02 | Pending |
| SN-CV-01 | Must | UC-03 | FR-DATA-01, FR-DATA-02, FR-DET-03, FR-DEPTH-01, FR-VIS-02, FR-SYN-01, FR-SYN-03, FR-SYN-05, FR-SYN-06, FR-SYN-07, FR-SYN-09, NFR-REP-01, NFR-REP-02, NFR-IMPL-03 | Pending |
| SN-CV-02 | Must | UC-03 | FR-DET-01 | Pending |
| SN-CV-03 | Must | UC-01, UC-03 | FR-DATA-04, FR-DEPTH-05, FR-GEO-03, FR-GEO-04, FR-SYN-02 | Pending |
| SN-CV-04 | Must | UC-01, UC-02, UC-03 | FR-DEPTH-03, FR-GEO-01, FR-DIST-01, FR-VIS-02, FR-EVAL-01, FR-EVAL-02, FR-EVAL-03, FR-EVAL-04, FR-EVAL-05, FR-SYN-03, FR-SYN-08, FR-SYN-09, FR-EVAL-08, FR-EVAL-09, FR-EVAL-10, FR-EVAL-11, NFR-ACC-01, NFR-ACC-02, NFR-ACC-03, NFR-ACC-04, NFR-ACC-05, NFR-REP-02, NFR-IMPL-03, NFR-TEST-02, NFR-DATA-02, NFR-ROB-01, NFR-ROB-03, NFR-EVAL-01 | Pending |
| SN-CV-05 | Must | UC-02 | FR-DET-04, FR-DEPTH-06, FR-EVAL-02, FR-EVAL-03, FR-EVAL-04, FR-EVAL-05, FR-EVAL-07, FR-SYN-08, FR-EVAL-09, FR-EVAL-11, NFR-ACC-01, NFR-ACC-02, NFR-ACC-03, NFR-ACC-04, NFR-ACC-05, NFR-EVAL-01, NFR-EVAL-02 | Pending |
| SN-CV-06 | Should | UC-02 | FR-DET-07, FR-VIS-01, FR-EVAL-06, FR-ERROR-05, NFR-REL-03, NFR-ROB-01, NFR-ROB-02, NFR-ROB-03, NFR-EVAL-02 | Pending |
| SN-CV-07 | Should | UC-02 | NFR-ACC-06 | Pending |
| SN-MECH-01 | Must | UC-03 | FR-GEO-01, FR-SYN-02, NFR-IMPL-02, NFR-ROB-03 | Pending |
| SN-MECH-02 | Must | UC-01, UC-03 | FR-DATA-05, FR-TRANS-01, FR-DIST-02, FR-VIS-05, FR-SYN-04, NFR-IMPL-02, NFR-ROB-03 | Pending |
| SN-MECH-03 | Should | UC-03 | FR-SYN-03 | Pending |
| SN-MECH-04 | Must | UC-01 | FR-SELECT-01, FR-SELECT-02, FR-ERROR-03 | Pending |
| SN-MECH-05 | Must | — | NFR-DOC-03, NFR-INT-02, NFR-SAFE-01 | Pending |
| SN-MECH-06 | Should | — | FR-GEO-02, FR-TRANS-01, FR-TRANS-03, FR-DIST-02, NFR-MOD-02, NFR-IMPL-02, NFR-DOC-02, NFR-INT-01, NFR-INT-02, NFR-SAFE-02 | Pending |
| SN-SW-01 | Must | — | NFR-PERF-02, NFR-MOD-01, NFR-MOD-02, NFR-IMPL-01, NFR-DOC-02, NFR-DOC-06, NFR-QUAL-01 | Pending |
| SN-SW-02 | Must | UC-01, UC-03 | FR-DATA-04, FR-DEPTH-05, FR-GEO-02, FR-GEO-03, FR-GEO-04, FR-TRANS-03, FR-DIST-03, FR-OUTPUT-01, FR-OUTPUT-02, FR-OUTPUT-04, FR-SYN-02, FR-SYN-03, FR-SYN-04, FR-SYN-05, NFR-MOD-01, NFR-MOD-02, NFR-DATA-02, NFR-QUAL-01, NFR-QUAL-02, NFR-INT-01, NFR-INT-02 | Pending |
| SN-SW-03 | Should | UC-03 | FR-DET-05, FR-SYN-07, NFR-REP-01, NFR-REP-02, NFR-MOD-03, NFR-PORT-01, NFR-SEC-01 | Pending |
| SN-SW-04 | Must | UC-03 | FR-SYN-01, FR-SYN-07, NFR-PERF-01, NFR-PERF-02, NFR-REP-01, NFR-REP-02, NFR-REP-03, NFR-MOD-03, NFR-IMPL-01, NFR-DOC-01, NFR-DOC-06, NFR-PORT-01, NFR-PORT-02 | Pending |
| SN-SW-05 | Must | UC-02 | NFR-TEST-01, NFR-TEST-02, NFR-TEST-03 | Pending |
| SN-SW-06 | Must | UC-01, UC-02, UC-03 | FR-DATA-03, FR-DATA-06, FR-DEPTH-02, FR-DEPTH-04, FR-GEO-05, FR-TRANS-02, FR-TRANS-04, FR-DIST-04, FR-OUTPUT-05, FR-OUTPUT-06, FR-SYN-05, FR-SYN-06, FR-ERROR-01, FR-ERROR-02, FR-ERROR-04, FR-ERROR-05, FR-EVAL-08, FR-EVAL-10, FR-EVAL-11, NFR-REL-01, NFR-REL-02, NFR-REL-03, NFR-TEST-01 | Pending |
| SN-SW-07 | Should | UC-03 | NFR-DATA-01, NFR-SEC-01 | Pending |
| SN-REV-01 | Must | — | NFR-DOC-02, NFR-DOC-04, NFR-PRIV-01 | Pending |
| SN-REV-02 | Must | UC-02, UC-03 | NFR-MOD-01, NFR-TEST-01, NFR-TEST-03, NFR-DOC-01, NFR-DOC-02, NFR-DOC-06, NFR-QUAL-01 | Pending |
| SN-REV-03 | Must | UC-02, UC-03 | FR-EVAL-01, FR-EVAL-02, FR-EVAL-03, FR-EVAL-04, FR-EVAL-05, FR-EVAL-07, FR-SYN-08, FR-EVAL-08, FR-EVAL-09, FR-EVAL-10, NFR-PERF-01, NFR-PERF-02, NFR-PERF-03, NFR-ACC-01, NFR-ACC-06, NFR-TEST-02, NFR-TEST-03, NFR-DOC-05, NFR-DATA-02, NFR-EVAL-01, NFR-EVAL-02 | Pending |
| SN-REV-04 | Must | UC-02 | FR-EVAL-06, FR-ERROR-05, NFR-PERF-03, NFR-ACC-06, NFR-REL-03, NFR-DOC-03, NFR-DOC-04, NFR-DOC-05, NFR-EVAL-02, NFR-SAFE-01, NFR-PRIV-01 | Pending |
| SN-REV-05 | Must | — | FR-VIS-01, FR-VIS-02, FR-VIS-03, FR-VIS-04, FR-VIS-05, FR-EVAL-07, NFR-REP-03, NFR-DOC-01, NFR-DOC-05, NFR-DOC-06, NFR-PORT-01, NFR-PORT-02, NFR-DATA-01, NFR-QUAL-01, NFR-SEC-01 | Pending |
| SN-REV-06 | Should | — | NFR-DOC-06 | Pending |
| SN-REV-07 | Must | — | NFR-DOC-03, NFR-DOC-04, NFR-PRIV-01 | Pending |

## 5. Use-Case Traceability

| Use Case | Priority | Related Stakeholder Needs | Derived FR/NFR Coverage | Governing Decision(s) | Status |
| --- | --- | --- | --- | --- | --- |
| UC-01 | Must | SN-OPS-02, SN-OPS-03, SN-OPS-04, SN-CTRL-01, SN-CTRL-02, SN-CTRL-03, SN-CTRL-04, SN-CTRL-05, SN-CTRL-06, SN-CTRL-07, SN-CV-03, SN-CV-04, SN-MECH-02, SN-MECH-04, SN-SW-02, SN-SW-06 | FR-DATA-01 through FR-DATA-06; FR-DET-01 through FR-DET-07; FR-DEPTH-01 through FR-DEPTH-06; FR-GEO-01 through FR-GEO-05; FR-TRANS-01 through FR-TRANS-04; FR-DIST-01 through FR-DIST-04; FR-SELECT-01 through FR-SELECT-04; FR-OUTPUT-01 through FR-OUTPUT-06; FR-VIS-01 through FR-VIS-05; FR-ERROR-01 through FR-ERROR-05 | DEC-004, DEC-005, DEC-006, DEC-007, DEC-008, DEC-009, DEC-012 | Pending |
| UC-02 | Must | SN-CV-04, SN-CV-05, SN-CV-06, SN-CV-07, SN-SW-05, SN-SW-06, SN-REV-02, SN-REV-03, SN-REV-04 | FR-EVAL-01 through FR-EVAL-11; FR-ERROR-05 | DEC-006, DEC-007, DEC-008, DEC-013 | Pending |
| UC-03 | Must | SN-CV-01, SN-CV-02, SN-CV-03, SN-CV-04, SN-MECH-01, SN-MECH-02, SN-MECH-03, SN-SW-02, SN-SW-03, SN-SW-04, SN-SW-06, SN-SW-07, SN-REV-02, SN-REV-03 | FR-SYN-01 through FR-SYN-09; FR-ERROR-01; FR-ERROR-05 | DEC-010, DEC-012, DEC-013 | Pending |
## 6. Functional Requirement Traceability

| Requirement | Source | Priority | Governing Decision(s) | Verification Method | Verification Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-DATA-01 | UC-01, SN-CV-01 | Must | — | Test the system with a valid RGB input and confirm that the image is loaded without modification to its expected dimensions and channel structure. | Pending | Pending |
| FR-DATA-02 | UC-01, SN-CV-01, SN-CTRL-02 | Must | — | Test the system with a valid RGB-depth pair and confirm that the depth map is loaded with the expected dimensions, numeric data type, units, and frame identifier. | Pending | Pending |
| FR-DATA-03 | UC-01, AF-10, SN-CTRL-07, SN-SW-06 | Must | — | Provide matching and mismatched RGB-depth pairs. Confirm that matching pairs are accepted and mismatched pairs are rejected with a clear synchronization error. | Pending | Pending |
| FR-DATA-04 | UC-01, SN-CV-03, SN-CTRL-04, SN-SW-02 | Must | — | Provide a valid metadata file and confirm that all required fields are loaded. Then remove one required field and confirm that the system rejects the input with a clear validation error. | Pending | Pending |
| FR-DATA-05 | UC-01, SN-CTRL-03, SN-MECH-02 | Must | — | Provide valid arm-reference metadata and confirm that the position or pose is loaded with its coordinate-frame name and units. Then remove the arm-reference data and confirm that arm-relative distance calculation is disabled with a clear error status. | Pending | Pending |
| FR-DATA-06 | UC-01, SN-CTRL-07, SN-SW-06 | Must | — | Run the system with a complete valid input set and confirm that processing begins. Then remove each required input individually and confirm that processing stops with a clear error identifying the missing or invalid data. | Pending | Pending |
| FR-DET-01 | UC-01, SN-OPS-02, SN-CV-02, SN-CTRL-01 | Must | — | Run the system on controlled synthetic scenes containing packages, bins, and both classes together. Confirm that supported objects are detected and assigned the correct class label. | Pending | Pending |
| FR-DET-02 | UC-01, SN-CTRL-01 | Must | — | Run the system on a synthetic scene containing multiple packages and bins. Confirm that every detected instance receives one unique identifier and that no identifier is duplicated within the frame. | Pending | Pending |
| FR-DET-03 | UC-01, SN-CTRL-01, SN-CV-01, DEC-005 | Must | DEC-005 | Run the system on a controlled synthetic scene and confirm that every detected object used for spatial processing has an instance segmentation mask associated with the correct object identifier. Confirm that any bounding-box output is treated only as auxiliary information. | Pending | Pending |
| FR-DET-04 | UC-01, AF-06, SN-CTRL-07, SN-CV-05 | Must | — | Run the system on a controlled synthetic scene and confirm that every detected object includes a numeric confidence value associated with its object identifier. | Pending | Pending |
| FR-DET-05 | UC-01, AF-06, SN-SAFE-03, SN-CTRL-07, SN-SW-03 | Must | — | Run the system with detections above and below the configured threshold. Confirm that detections below the threshold are marked uncertain or excluded from target selection, while detections above the threshold remain eligible for further processing. | Pending | Pending |
| FR-DET-06 | UC-01, AF-01, SN-OPS-04, SN-CTRL-05, SN-CTRL-07 | Must | — | Run the system on a valid synthetic frame containing no supported objects. Confirm that the system completes without crashing, returns an empty object list, produces the status `NO_OBJECTS_DETECTED`, and does not select a target. | Pending | Pending |
| FR-DET-07 | UC-01, SN-CTRL-07, SN-CV-06, DEC-006, DEC-007 | Must | DEC-006, DEC-007 | Run the system on synthetic scenes containing fully visible and partially occluded objects. Confirm that each detected object receives the appropriate visibility or occlusion status and that the status is associated with the correct object identifier. | Pending | Pending |
| FR-DEPTH-01 | UC-01, SN-CTRL-02, SN-CV-01, DEC-005 | Must | DEC-005 | Run the system on a synthetic scene containing adjacent or partially overlapping objects at different known depths. Confirm that the depth samples associated with each object come from its instance-mask region and are not contaminated by background pixels or neighboring objects inside the bounding box. | Pending | Pending |
| FR-DEPTH-02 | UC-01, AF-02, SN-OPS-04, SN-CTRL-07, SN-SW-06 | Must | — | Provide depth maps containing valid and invalid values. Confirm that invalid values are excluded from spatial calculations, the affected object is marked invalid when insufficient valid depth remains, and no invalid value is silently replaced with a valid measurement. | Pending | Pending |
| FR-DEPTH-03 | UC-01, SN-CTRL-02, SN-CV-04, DEC-005, DEC-006 | Must | DEC-005, DEC-006 | Run the system on synthetic objects positioned at known camera-relative distances. Confirm that the representative object range is calculated from valid mask-associated depth samples and can be compared with Blender-generated camera-to-visible-object ground truth. | Pending | Pending |
| FR-DEPTH-04 | UC-01, AF-02, SN-OPS-04, SN-CTRL-07, SN-SW-06, DEC-006 | Must | DEC-006 | Run the system with objects containing both sufficient valid mask-associated range data and insufficient or invalid range data. Confirm that each object receives the correct range-validity status and that objects with invalid range are excluded from subsequent XYZ-position and target-selection calculations. | Pending | Pending |
| FR-DEPTH-05 | UC-01, SN-CTRL-04, SN-CV-03, SN-SW-02 | Must | — | Run the system with valid depth input whose units are explicitly defined. Confirm that the same units are carried into the representative object-depth output and are available to downstream XYZ-position and distance calculations. | Pending | Pending |
| FR-DEPTH-06 | UC-01, AF-02, SN-CTRL-07, SN-CV-05 | Should | — | Run the system on synthetic objects with complete, partial, and sparse valid depth coverage. Confirm that each object receives a depth-coverage value and that the reported value reflects the proportion of valid depth samples within the object region. | Pending | Pending |
| FR-GEO-01 | UC-01, SN-CTRL-02, SN-CV-04, SN-MECH-01, DEC-006, DEC-007, DEC-008 | Must | DEC-006, DEC-007, DEC-008 | Run the system on synthetic scenes for which Blender provides a ground-truth camera-frame reference position defined using the same representative-position convention as the perception algorithm. Confirm that each valid detected object receives a camera-frame XYZ position that can be compared directly with that corresponding ground-truth reference. | Pending | Pending |
| FR-GEO-02 | UC-01, SN-CTRL-04, SN-MECH-06, SN-SW-02, DEC-008 | Must | DEC-008 | Run the system on a valid synthetic scene and confirm that every initially reconstructed XYZ object position includes or references the expected camera coordinate-frame identifier. | Pending | Pending |
| FR-GEO-03 | UC-01, SN-CV-03, SN-CTRL-02, SN-SW-02, DEC-008 | Must | DEC-008 | Run the system on synthetic scenes with known camera intrinsics and known object positions. Confirm that the reconstructed camera-frame XYZ coordinates correspond to Blender-generated ground truth within the defined tolerance. | Pending | Pending |
| FR-GEO-04 | UC-01, SN-CTRL-04, SN-CV-03, SN-SW-02 | Must | — | Run the system on a valid synthetic scene and confirm that every calculated XYZ object position is associated with an explicit measurement unit consistent with the configured spatial measurement system. | Pending | Pending |
| FR-GEO-05 | UC-01, AF-03, AF-04, SN-CTRL-07, SN-SW-06 | Must | — | Run the system with valid and invalid combinations of depth, camera calibration, and coordinate-frame data. Confirm that valid inputs produce XYZ output, while invalid inputs produce a clear error or invalid-status result without generating misleading coordinates. | Pending | Pending |
| FR-TRANS-01 | UC-01, SN-CTRL-03, SN-CTRL-04, SN-MECH-02, SN-MECH-06, DEC-008 | Must | DEC-008 | Run the system on synthetic scenes with known Blender camera pose, arm-base pose, and object positions. Confirm that transformed arm-base-frame object coordinates match the corresponding Blender-generated ground-truth coordinates within the defined tolerance. | Pending | Pending |
| FR-TRANS-02 | UC-01, AF-04, SN-CTRL-04, SN-CTRL-07, SN-SW-06 | Must | — | Run the system with valid and invalid transformation matrices or poses. Confirm that valid transformation data is accepted and invalid or incomplete transformation data prevents coordinate conversion and produces a clear error status. | Pending | Pending |
| FR-TRANS-03 | UC-01, SN-CTRL-04, SN-MECH-06, SN-SW-02 | Must | — | Run the system on a valid synthetic scene and confirm that each transformed object record identifies the source frame, destination frame, and transformation metadata used to produce the final coordinates. | Pending | Pending |
| FR-TRANS-04 | UC-01, AF-04, SN-CTRL-07, SN-SW-06 | Must | — | Run the system with missing, invalid, and incompatible transformation data. Confirm that the affected object is marked invalid for downstream arm-relative distance and target-selection calculations and that the transformation failure is explicitly reported. | Pending | Pending |
| FR-DIST-01 | UC-01, SN-CTRL-02, SN-CV-04 | Must | — | Run the system on synthetic scenes with objects at known camera-relative positions. Confirm that the calculated camera-to-object distance matches Blender ground truth within the defined tolerance. | Pending | Pending |
| FR-DIST-02 | UC-01, SN-CTRL-03, SN-MECH-02, SN-MECH-06 | Must | — | Run the system on synthetic scenes with known arm-reference and object positions. Confirm that the calculated arm-to-object distance matches Blender ground truth within the defined tolerance. | Pending | Pending |
| FR-DIST-03 | UC-01, SN-CTRL-04, SN-SW-02 | Must | — | Run the system on a valid synthetic scene and confirm that every reported distance includes explicit measurement units consistent with the project’s coordinate and depth configuration. | Pending | Pending |
| FR-DIST-04 | UC-01, AF-04, AF-09, SN-CTRL-07, SN-SW-06 | Must | — | Run the system with valid and invalid object positions, arm-reference metadata, and coordinate transformations. Confirm that valid inputs produce distance values, while invalid inputs produce a clear invalid-status result without generating misleading distances. | Pending | Pending |
| FR-SELECT-01 | UC-01, SN-OPS-03, SN-CTRL-05, SN-MECH-04, DEC-007, DEC-009 | Must | DEC-007, DEC-009 | Run the system on synthetic scenes containing objects with valid and invalid perception data. Confirm that only objects satisfying the documented perception-validity criteria are marked as target candidates and that no reachability or motion-planning calculation is required. | Pending | Pending |
| FR-SELECT-02 | UC-01, AF-08, SN-OPS-03, SN-CTRL-05, SN-MECH-04 | Must | — | Run the system on synthetic scenes containing multiple valid target candidates. Confirm that the selected object matches the documented ranking rule and that the same inputs produce the same selected target. | Pending | Pending |
| FR-SELECT-03 | UC-01, SN-OPS-03, SN-CTRL-05 | Must | — | Run the system on frames containing zero, one, and multiple valid target candidates. Confirm that the system selects either exactly one target or explicitly reports that no valid target exists. | Pending | Pending |
| FR-SELECT-04 | UC-01, AF-05, SN-OPS-04, SN-CTRL-05, SN-CTRL-07 | Must | — | Run the system on a valid frame containing detected objects that all fail the target-selection criteria. Confirm that no target is selected and the system reports `NO_VALID_TARGET`. | Pending | Pending |
| FR-OUTPUT-01 | UC-01, SN-CTRL-06, SN-SW-02 | Must | — | Run the system on a valid synthetic frame and confirm that a JSON output file or object is produced and contains the required controller-facing fields. | Pending | Pending |
| FR-OUTPUT-02 | UC-01, SN-CTRL-06, SN-SW-02 | Must | — | Run the system on a valid synthetic frame and confirm that the JSON output includes scene and frame identifiers matching the source RGB, depth, and metadata records. | Pending | Pending |
| FR-OUTPUT-03 | UC-01, SN-CTRL-01, SN-CTRL-02, SN-CTRL-03, SN-CTRL-04, SN-CTRL-06, SN-CTRL-07, DEC-005, DEC-006, DEC-007, DEC-008 | Must | DEC-005, DEC-006, DEC-007, DEC-008 | Run the system on a synthetic frame containing multiple objects. Confirm that each detected object has one corresponding JSON record, that all available required spatial fields are associated with the correct object identifier, and that camera-frame and arm-base-frame positions are explicitly distinguished. | Pending | Pending |
| FR-OUTPUT-04 | UC-01, SN-CTRL-04, SN-CTRL-06, SN-SW-02 | Must | — | Run the system on a valid synthetic frame and confirm that all depth, XYZ-position, and distance fields in the JSON output can be interpreted using explicitly reported units and coordinate-frame identifiers. | Pending | Pending |
| FR-OUTPUT-05 | UC-01, SN-OPS-04, SN-SAFE-03, SN-CTRL-07, SN-SW-06 | Must | — | Run the system with objects that contain missing or invalid depth, position, or distance information. Confirm that the corresponding JSON fields are marked invalid, null, or otherwise unavailable according to the documented schema, and that no artificial zero or fabricated measurement is inserted. | Pending | Pending |
| FR-OUTPUT-06 | UC-01, AF-01, AF-03, AF-04, AF-05, SN-CTRL-05, SN-CTRL-07, SN-SW-06 | Must | — | Run the system under each supported normal and failure condition. Confirm that the JSON output contains the appropriate overall controller status and that the status is consistent with the detailed object records. | Pending | Pending |
| FR-VIS-01 | UC-01, SN-OPS-05, SN-CV-06, SN-REV-05 | Must | — | Run the system on a synthetic frame containing multiple objects. Confirm that each detected object is visibly marked and associated with the correct object identifier and class. | Pending | Pending |
| FR-VIS-02 | UC-01, SN-CV-01, SN-CV-04, SN-REV-05 | Must | — | Run the system on a valid synthetic frame and confirm that a depth visualization is produced, that near and far regions are distinguishable, and that the visualization corresponds to the same scene and frame as the RGB input. | Pending | Pending |
| FR-VIS-03 | UC-01, SN-CTRL-02, SN-CTRL-03, SN-OPS-05, SN-REV-05 | Must | — | Run the system on a valid synthetic frame and confirm that each valid detected object is visually associated with its reported XYZ position and arm-to-object distance. | Pending | Pending |
| FR-VIS-04 | UC-01, SN-OPS-03, SN-OPS-05, SN-CTRL-05, SN-REV-05 | Must | — | Run the system on a frame containing multiple valid target candidates. Confirm that exactly one selected object is visually distinguished from the remaining detections and that the highlighted object matches the target identified in the controller-ready JSON. | Pending | Pending |
| FR-VIS-05 | UC-01, SN-CTRL-03, SN-MECH-02, SN-OPS-05, SN-REV-05 | Must | — | Run the system on a valid synthetic frame and confirm that the mechanical-arm reference is visibly represented and corresponds to the same reference used in the arm-to-object distance calculation. | Pending | Pending |
| FR-EVAL-01 | UC-02, SN-CV-04, SN-REV-03 | Must | — | Run the system on a synthetic evaluation frame and confirm that the stored evaluation record links each prediction to the correct scene, frame, and corresponding ground-truth object data. | Pending | Pending |
| FR-EVAL-02 | UC-02, SN-CV-04, SN-CV-05, SN-REV-03 | Must | — | Run the evaluation pipeline on a fixed synthetic test set and confirm that the applicable precision, recall, and segmentation metrics are calculated from the recorded predictions and ground-truth annotations. | Pending | Pending |
| FR-EVAL-03 | UC-02, SN-CV-04, SN-CV-05, SN-REV-03, DEC-006 | Must | DEC-006 | Run the evaluation pipeline on a fixed synthetic test set and confirm that per-object range error and aggregate range-error metrics are calculated from predicted and Blender-generated ground-truth camera-to-visible-object ranges. | Pending | Pending |
| FR-EVAL-04 | UC-02, SN-CV-04, SN-CV-05, SN-REV-03 | Must | — | Run the evaluation pipeline on a fixed synthetic test set and confirm that per-object three-dimensional position error and aggregate position-error metrics are calculated from prediction and ground-truth pairs. | Pending | Pending |
| FR-EVAL-05 | UC-02, SN-CV-04, SN-CV-05, SN-REV-03 | Must | — | Run the evaluation pipeline on a fixed synthetic test set and confirm that per-object arm-to-object distance error and aggregate distance-error metrics are calculated from prediction and ground-truth pairs. | Pending | Pending |
| FR-EVAL-06 | UC-02, SN-CV-06, SN-REV-04 | Should | — | Run the evaluation pipeline on scenes that produce incorrect detections, invalid depth, spatial errors, or target-selection failures. Confirm that representative failures are saved with enough scene, frame, prediction, and ground-truth information to support later analysis. | Pending | Pending |
| FR-EVAL-07 | UC-02, SN-CV-05, SN-REV-03, SN-REV-05 | Must | — | Run the evaluation pipeline on a fixed synthetic test set and confirm that a summary is produced containing the required aggregate metrics and references to the evaluated dataset version. | Pending | Pending |
| FR-SYN-01 | UC-03, SN-CV-01, SN-SW-04 | Must | — | Run the Blender export pipeline for a controlled scene and confirm that the RGB image, instance mask, and depth map are all generated and share matching scene and frame identifiers. | Pending | Pending |
| FR-SYN-02 | UC-03, SN-CV-03, SN-MECH-01, SN-SW-02 | Must | — | Run the Blender export pipeline for a controlled scene and confirm that the exported metadata contains the required camera parameters and pose, and that the metadata shares the same scene and frame identifiers as the corresponding RGB, mask, and depth outputs. | Pending | Pending |
| FR-SYN-03 | UC-03, SN-CV-01, SN-CV-04, SN-MECH-03, SN-SW-02 | Must | — | Run the Blender export pipeline for a controlled scene and confirm that each exported object has a unique identifier and corresponding class, dimensions, and spatial metadata associated with the correct scene and frame. | Pending | Pending |
| FR-SYN-04 | UC-03, SN-CTRL-03, SN-MECH-02, SN-SW-02 | Must | — | Run the Blender export pipeline for a controlled scene and confirm that the mechanical-arm reference metadata is exported with the correct coordinate-frame identifier, units, scene identifier, and frame identifier. | Pending | Pending |
| FR-SYN-05 | UC-03, AF-03-05, SN-CV-01, SN-SW-02, SN-SW-06 | Must | — | Run the Blender export pipeline for multiple samples and confirm that every file and metadata record belonging to the same sample shares matching scene and frame identifiers, while different samples receive distinct identifiers. | Pending | Pending |
| FR-SYN-06 | UC-03, AF-03-04, AF-03-05, SN-CV-01, SN-SW-06 | Must | — | Run the Blender export pipeline with both complete and intentionally incomplete samples. Confirm that complete samples are accepted and incomplete samples are rejected with a clear validation error identifying the missing or inconsistent data. | Pending | Pending |
| FR-SYN-07 | UC-03, SN-CV-01, SN-SW-03, SN-SW-04 | Must | — | Run the synthetic-data pipeline twice using the same scene configuration and random seed. Confirm that the generated object placements, metadata, and other deterministic outputs match according to the documented reproducibility criteria. | Pending | Pending |
| FR-SYN-08 | UC-03, SN-CV-04, SN-CV-05, SN-REV-03 | Must | — | Generate or inspect the dataset partitions and confirm that every scene-frame identifier appears in only one partition and that the partition assignment is recorded for reproducible evaluation. | Pending | Pending |
| FR-SYN-09 | UC-03, SN-CV-01, SN-CV-04, DEC-010, DEC-012 | Must | DEC-010, DEC-012 | Generate synthetic samples using the nominal lighting configuration and at least one documented lighting variation. Confirm that the exported scene metadata identifies the lighting configuration used and that dataset generation does not depend on one perfectly fixed illumination condition. | Pending | Pending |
| FR-ERROR-01 | UC-01, UC-03, SN-CTRL-07, SN-SW-06 | Must | — | Run the system with intentionally invalid input, missing metadata, invalid depth data, and failed coordinate transformations. Confirm that each failure produces an explicit error status identifying the affected processing stage. | Pending | Pending |
| FR-ERROR-02 | UC-01, AF-02, AF-04, AF-09, SN-CTRL-07, SN-SW-06 | Should | — | Run the system with a frame in which one detected object has invalid spatial data while other objects remain valid. Confirm that valid object results are preserved, the affected object is marked invalid, and no invalid downstream measurement is generated for that object. | Pending | Pending |
| FR-ERROR-03 | UC-01, AF-02, AF-04, AF-09, SN-SAFE-03, SN-CTRL-05, SN-CTRL-07, SN-MECH-04 | Must | — | Run the system with objects that contain invalid depth, invalid XYZ position, failed coordinate transformation, or missing arm-reference data. Confirm that those objects are excluded from target selection and cannot be reported as the selected target. | Pending | Pending |
| FR-ERROR-04 | UC-01, AF-03, AF-09, AF-10, SN-CTRL-07, SN-SW-06 | Must | — | Run the system with missing camera metadata, unsynchronized RGB-depth data, and other fatal input-validation failures. Confirm that downstream XYZ calculation, coordinate transformation, distance calculation, and target selection do not execute for the affected frame and that the failure is clearly reported. | Pending | Pending |
| FR-ERROR-05 | UC-01, UC-02, UC-03, SN-CV-06, SN-SW-06, SN-REV-04 | Should | — | Trigger representative input-validation, depth, transformation, and evaluation failures. Confirm that the recorded error information includes the processing stage, scene identifier, frame identifier, error type, and a human-readable message. | Pending | Pending |
| FR-EVAL-08 | UC-02, AF-02-01, AF-02-03, SN-CV-04, SN-SW-06, SN-REV-03 | Must | — | Run the evaluation pipeline with complete ground truth and with intentionally missing or invalid ground-truth fields. Confirm that valid samples are evaluated, affected comparisons are excluded from the relevant metrics, and the reason for exclusion is recorded. | Pending | Pending |
| FR-EVAL-09 | UC-02, AF-02-02, SN-CV-04, SN-CV-05, SN-REV-03 | Must | — | Run the evaluation pipeline on controlled scenes containing known matched objects, extra predictions, and missed ground-truth objects. Confirm that unmatched predictions and unmatched ground-truth objects are classified correctly and included in the applicable evaluation metrics. | Pending | Pending |
| FR-EVAL-10 | UC-02, AF-02-04, SN-CV-04, SN-SW-06, SN-REV-03 | Must | — | Run the evaluation pipeline with prediction and ground-truth positions expressed in matching and mismatched coordinate frames. Confirm that matching frames are evaluated normally, while mismatched frames are rejected from spatial error calculation and the coordinate-frame incompatibility is recorded. | Pending | Pending |
| FR-EVAL-11 | UC-02, AF-02-05, SN-CV-04, SN-CV-05, SN-SW-06 | Must | — | Run the evaluation pipeline with predictions that contain valid detection results but are missing one or more spatial measurements. Confirm that available metrics are still calculated, unavailable measurements are marked as missing, and no fabricated numeric values are introduced. | Pending | Pending |
## 7. Non-Functional Requirement Traceability

| Requirement | Source | Priority | Governing Decision(s) | Verification Method | Verification Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-PERF-01 | Phase 1 Project Charter, SN-SW-04, SN-REV-03, DEC-011 | Must | DEC-011 | Run the complete perception pipeline on a fixed evaluation dataset under a documented hardware and software configuration. Record per-frame processing time and report at least the median and 95th-percentile processing time. | Pending | Pending |
| NFR-PERF-02 | SN-SW-01, SN-SW-04, SN-REV-03, DEC-011 | Should | DEC-011 | Run the perception pipeline on a fixed evaluation dataset and confirm that timing measurements are recorded for the documented major stages and summarized alongside the end-to-end processing-time results. | Pending | Pending |
| NFR-PERF-03 | Phase 1 Project Charter, SN-REV-03, SN-REV-04, DEC-011 | Must | DEC-011 | Inspect the reported performance results and public project documentation. Confirm that any real-time claim is supported by measured latency or frame-rate evidence and that slower-than-target performance is described accurately. | Pending | Pending |
| NFR-ACC-01 | Phase 1 Project Charter, SN-CV-04, SN-CV-05, SN-REV-03, FR-EVAL-02 | Must | — | Run the final detection or instance-segmentation configuration on the fixed synthetic test partition. Confirm that the required metrics, dataset size, and comparison with the provisional targets are reported. | Pending | Pending |
| NFR-ACC-02 | Phase 1 Project Charter, SN-CV-04, SN-CV-05, FR-EVAL-03, DEC-006, DEC-013 | Must | DEC-006, DEC-013 | Run the spatial-perception pipeline on the fixed synthetic test partition. Compare predicted object range with Blender-generated camera-to-visible-object ground truth and confirm that the required error statistics and comparison with the provisional target are reported. | Pending | Pending |
| NFR-ACC-03 | Phase 1 Project Charter, SN-CTRL-02, SN-CV-04, SN-CV-05, FR-EVAL-04, DEC-006, DEC-007, DEC-008, DEC-013 | Must | DEC-006, DEC-007, DEC-008, DEC-013 | Run the spatial-perception pipeline on the fixed synthetic test partition. Compare predicted camera-frame XYZ positions with Blender-generated camera-frame ground truth and confirm that the required error statistics and comparison with the provisional target are reported. | Pending | Pending |
| NFR-ACC-04 | SN-CTRL-03, SN-CTRL-04, SN-CV-04, SN-CV-05, FR-TRANS-01, FR-EVAL-04, DEC-008, DEC-013 | Must | DEC-008, DEC-013 | Run the spatial-perception pipeline on the fixed synthetic test partition. Transform predicted camera-frame positions into the mechanical-arm base frame, compare them with Blender-generated arm-base-frame ground truth, and confirm that the required error statistics and comparison with the provisional target are reported. | Pending | Pending |
| NFR-ACC-05 | Phase 1 Project Charter, SN-CTRL-03, SN-CV-04, SN-CV-05, FR-EVAL-05, DEC-008, DEC-013 | Must | DEC-008, DEC-013 | Run the spatial-perception pipeline on the fixed synthetic test partition. Compare predicted arm-to-object distances with Blender-generated ground-truth distances and confirm that the required error statistics and comparison with the provisional target are reported. | Pending | Pending |
| NFR-ACC-06 | SN-CV-07, SN-REV-03, SN-REV-04, DEC-013 | Must | DEC-013 | Inspect the evaluation report and public project documentation. Confirm that synthetic quantitative results and real-image observations are clearly separated and that no unsupported real-world accuracy claim is made. | Pending | Pending |
| NFR-REP-01 | SN-CV-01, SN-SW-03, SN-SW-04, FR-SYN-07, DEC-013 | Must | DEC-013 | Generate the same synthetic sample twice using the same Blender scene configuration and random seed. Compare the resulting scene identifiers, object placements, camera metadata, arm-base metadata, and other deterministic outputs and confirm that they match according to the documented reproducibility criteria. | Pending | Pending |
| NFR-REP-02 | SN-CV-01, SN-CV-04, SN-SW-03, SN-SW-04, FR-SYN-07, FR-SYN-08, FR-SYN-09, DEC-010, DEC-013 | Must | DEC-010, DEC-013 | Inspect a generated dataset release and confirm that the configuration required to identify how the dataset was produced and partitioned is recorded and can be traced to the corresponding evaluation results. | Pending | Pending |
| NFR-REP-03 | SN-SW-04, SN-REV-05, DEC-011, DEC-013 | Must | DEC-011, DEC-013 | Inspect the project environment documentation and confirm that a reviewer can identify the required software versions and setup steps needed to reproduce the MVP workflow. | Pending | Pending |
| NFR-MOD-01 | SN-SW-01, SN-SW-02, SN-REV-02, DEC-004, DEC-011 | Must | DEC-004, DEC-011 | Inspect the source-code structure and confirm that major pipeline responsibilities are separated into clearly named modules, packages, or components with documented responsibilities. | Pending | Pending |
| NFR-MOD-02 | SN-SW-01, SN-SW-02, SN-CTRL-04, SN-MECH-06, DEC-008, DEC-011 | Must | DEC-008, DEC-011 | Inspect the source-code interfaces and corresponding documentation. Confirm that each major module documents its required inputs, outputs, units, coordinate-frame assumptions, and failure behavior. | Pending | Pending |
| NFR-MOD-03 | SN-SW-03, SN-SW-04, DEC-010, DEC-011 | Should | DEC-010, DEC-011 | Inspect the implementation and confirm that major tunable parameters are loaded from configuration files, command-line arguments, or documented configuration objects rather than being scattered throughout processing code. | Pending | Pending |
| NFR-IMPL-01 | SN-SW-01, SN-SW-04, DEC-011 | Must | DEC-011 | Inspect the MVP source-code structure and technical documentation. Confirm that the implemented MVP pipeline uses Python as its primary language and that any non-Python component has a documented technical justification. | Pending | Pending |
| NFR-IMPL-02 | SN-MECH-01, SN-MECH-02, SN-MECH-06, DEC-008, DEC-012 | Must | DEC-008, DEC-012 | Inspect the system configuration, Blender scene setup, and evaluation dataset. Confirm that camera placement and spatial validation are defined around the local manipulation workspace and that no whole-trailer long-range sensing requirement is assumed. | Pending | Pending |
| NFR-IMPL-03 | SN-CV-01, SN-CV-04, FR-SYN-09, DEC-010, DEC-012 | Must | DEC-010, DEC-012 | Inspect the Blender scene configuration and synthetic-data generation settings. Confirm that a documented nominal lighting setup exists and that at least one controlled variation is included in generated training or evaluation data. | Pending | Pending |
| NFR-REL-01 | SN-OPS-04, SN-CTRL-07, SN-SW-06, FR-ERROR-01, FR-ERROR-03, FR-ERROR-04, DEC-008, DEC-009 | Must | DEC-008, DEC-009 | Run the system with intentionally invalid depth data, missing calibration metadata, failed coordinate transformations, and missing arm-reference data. Confirm that no misleading spatial values are reported and that affected objects are excluded from target selection. | Pending | Pending |
| NFR-REL-02 | SN-CTRL-07, SN-SW-06, FR-ERROR-02, FR-EVAL-11 | Should | — | Run the system on a frame containing multiple objects where one object has invalid depth or transformation data and the others remain valid. Confirm that valid object results are preserved, the affected object is marked invalid for unavailable spatial outputs, and no fabricated values are introduced. | Pending | Pending |
| NFR-REL-03 | SN-CV-06, SN-SW-06, SN-REV-04, FR-ERROR-05 | Should | — | Trigger representative input-validation, depth-processing, coordinate-transformation, and evaluation failures. Confirm that each recorded failure contains sufficient context to identify where and why the failure occurred. | Pending | Pending |
| NFR-TEST-01 | SN-SW-05, SN-SW-06, SN-REV-02, DEC-008, DEC-013 | Must | DEC-008, DEC-013 | Run the project’s automated test suite and confirm that tests covering the documented critical spatial functions execute successfully and compare calculated results with known expected values. | Pending | Pending |
| NFR-TEST-02 | SN-CV-04, SN-SW-05, SN-REV-03, DEC-008, DEC-013 | Must | DEC-008, DEC-013 | Run the automated or controlled spatial tests using Blender scenes with known geometry and poses. Confirm that calculated results are compared against the corresponding known ground-truth values. | Pending | Pending |
| NFR-TEST-03 | SN-REV-02, SN-REV-03, SN-SW-05 | Must | — | Inspect the Phase 2 traceability matrix and final verification records. Confirm that each implemented Must requirement is linked to at least one documented verification method and evidence artifact. | Pending | Pending |
| NFR-DOC-01 | SN-SW-04, SN-REV-02, SN-REV-05 | Must | — | Inspect the project documentation and confirm that the main development, testing, and evaluation workflows can be followed without relying on undocumented local knowledge. | Pending | Pending |
| NFR-DOC-02 | SN-REV-01, SN-REV-02, SN-MECH-06, SN-SW-01, DEC-004, DEC-008, DEC-013 | Must | DEC-004, DEC-008, DEC-013 | Inspect the project architecture documentation and confirm that each major MVP subsystem and the data passed between them are represented clearly enough for a technical reviewer to understand the complete perception workflow. | Pending | Pending |
| NFR-DOC-03 | SN-REV-04, SN-REV-07, SN-MECH-05, DEC-006, DEC-009, DEC-012 | Must | DEC-006, DEC-009, DEC-012 | Inspect the public project documentation and confirm that the MVP limitations and out-of-scope capabilities are explicitly stated and that no unsupported implementation or performance claims are made. | Pending | Pending |
| NFR-DOC-04 | DEC-001, Phase 1 Project Charter, SN-REV-01, SN-REV-04, SN-REV-07 | Must | DEC-001 | Inspect all public-facing repository and demonstration materials before release. Confirm that employer-specific and confidential information is absent and that any operational quantities are clearly framed as generalized or representative assumptions. | Pending | Pending |
| NFR-DOC-05 | SN-REV-03, SN-REV-04, SN-REV-05, NFR-ACC-01 through NFR-ACC-05 | Must | — | Inspect the README, evaluation report, and demonstration materials. Confirm that reported quantitative claims can be traced to documented evaluation results and are not presented without supporting context. | Pending | Pending |
| NFR-DOC-06 | SN-REV-02, SN-REV-05, SN-REV-06, SN-SW-01, SN-SW-04 | Must | — | Inspect the repository structure and confirm that the major project artifacts are organized into clearly named locations and can be identified without searching through unrelated files. | Pending | Pending |
| NFR-PORT-01 | SN-SW-03, SN-SW-04, SN-REV-05, DEC-011 | Must | DEC-011 | Follow the documented setup procedure in the supported development environment and confirm that the main SmartTruck workflow can locate its required configuration, data, and output locations without modifying hard-coded machine-specific paths in the source code. | Pending | Pending |
| NFR-PORT-02 | SN-SW-04, SN-REV-05, NFR-REP-03, DEC-011 | Must | DEC-011 | Inspect the project dependency and environment files and confirm that the major libraries required by the SmartTruck workflow are declared and consistent with the documented setup instructions. | Pending | Pending |
| NFR-DATA-01 | SN-SW-07, SN-REV-05, NFR-DOC-06 | Must | — | Inspect the repository, `.gitignore`, and tracked files. Confirm that large or reproducible generated artifacts are excluded from normal Git tracking and that any intentionally committed sample artifacts are limited and documented. | Pending | Pending |
| NFR-DATA-02 | SN-CV-04, SN-SW-02, SN-REV-03, FR-SYN-05, FR-SYN-08, FR-EVAL-01, NFR-REP-02 | Must | — | Select representative generated samples and evaluation outputs and confirm that each can be traced back to its source scene, frame, dataset version, partition, and relevant configuration. | Pending | Pending |
| NFR-ROB-01 | SN-CV-04, SN-CV-06, FR-SYN-09, DEC-010 | Should | DEC-010 | Run the perception pipeline on synthetic evaluation scenes using the nominal lighting configuration and documented lighting variations. Compare the resulting detection and spatial-measurement behavior and record any significant degradation or failure cases. | Pending | Pending |
| NFR-ROB-02 | SN-CV-06, SN-CTRL-07, FR-DET-07, FR-DEPTH-01, DEC-005, DEC-006, DEC-007, DEC-012 | Should | DEC-005, DEC-006, DEC-007, DEC-012 | Run the perception pipeline on controlled synthetic scenes containing isolated objects, partially occluded objects, adjacent objects, and stacked or cluttered arrangements. Compare detection and spatial-processing behavior across the conditions and preserve representative failure cases. | Pending | Pending |
| NFR-ROB-03 | SN-CV-04, SN-CV-06, SN-MECH-01, SN-MECH-02, DEC-012, DEC-013 | Should | DEC-012, DEC-013 | Generate controlled Blender evaluation scenes that vary object position, distance, orientation, and viewing geometry within the defined local workspace. Compare detection, range, XYZ-position, and validity behavior across the tested conditions and document significant failure cases. | Pending | Pending |
| NFR-QUAL-01 | SN-SW-01, SN-SW-02, SN-REV-02, SN-REV-05 | Must | — | Inspect representative modules from each major pipeline stage and confirm that their responsibilities, interfaces, coordinate assumptions, and non-obvious processing logic can be understood from the source code and associated documentation. | Pending | Pending |
| NFR-QUAL-02 | SN-CTRL-04, SN-SW-02, NFR-MOD-02, DEC-008 | Must | DEC-008 | Inspect representative spatial-processing modules, tests, configuration, and controller outputs. Confirm that coordinate frames and units are explicitly identified and that any required frame or unit conversions are documented and reproducible. | Pending | Pending |
| NFR-INT-01 | SN-CTRL-04, SN-CTRL-06, SN-MECH-06, SN-SW-02, FR-OUTPUT-03, DEC-008, DEC-009 | Must | DEC-008, DEC-009 | Validate representative controller-ready JSON outputs against the documented schema and confirm that required fields, data types, coordinate frames, units, validity indicators, and unavailable-value behavior are represented consistently. | Pending | Pending |
| NFR-INT-02 | SN-CTRL-06, SN-MECH-05, SN-MECH-06, SN-SW-02, DEC-004, DEC-009 | Must | DEC-004, DEC-009 | Inspect the perception modules and controller-ready output schema. Confirm that the perception pipeline does not depend on inverse kinematics, motion planning, collision checking, grasp execution, or actuator-control implementations and does not report perception-level target selection as proof of robotic reachability. | Pending | Pending |
| NFR-EVAL-01 | SN-CV-04, SN-CV-05, SN-REV-03, FR-SYN-08, NFR-REP-02 | Must | — | Inspect dataset-generation configuration, partition identifiers, training records, and evaluation configuration. Confirm that final test samples are distinct from training and validation samples and that the final test set was not used for model fitting or iterative tuning. | Pending | Pending |
| NFR-EVAL-02 | SN-CV-05, SN-CV-06, SN-REV-03, SN-REV-04, FR-EVAL-11, NFR-REL-01, NFR-REL-02 | Must | — | Inspect the evaluation implementation and a completed evaluation report. Confirm that failed, invalid, and excluded samples are counted and categorized and that reported spatial-accuracy metrics clearly state the number of valid samples on which they were calculated. | Pending | Pending |
| NFR-SAFE-01 | SN-SAFE-01, SN-SAFE-04, SN-SAFE-05, SN-MECH-05, SN-REV-04, DEC-003, DEC-009 | Must | DEC-003, DEC-009 | Inspect the README, architecture documentation, demonstrations, controller-interface documentation, and other public-facing materials. Confirm that the MVP is described as a perception prototype and that no safety-certification, safe-motion, or safe-autonomous-operation claim is made. | Pending | Pending |
| NFR-SAFE-02 | SN-SAFE-01, SN-SAFE-04, SN-SAFE-05, SN-CTRL-06, SN-CTRL-07, SN-MECH-06, DEC-003, DEC-009 | Must | DEC-003, DEC-009 | Inspect the software architecture, controller-ready output interface, and MVP demonstration. Confirm that perception output terminates at the documented software interface or simulation boundary and that no module directly issues physical actuator commands. | Pending | Pending |
| NFR-PRIV-01 | Phase 1 Project Charter, SN-REV-01, SN-REV-04, SN-REV-07, DEC-001, DEC-013 | Must | DEC-001, DEC-013 | Inspect all media, datasets, demonstrations, and evaluation artifacts intended for public release. Confirm that each item is synthetic, explicitly shareable, or otherwise appropriate for inclusion in the public portfolio repository. | Pending | Pending |
| NFR-SEC-01 | SN-SW-03, SN-SW-07, SN-REV-05 | Must | — | Inspect tracked source files, configuration files, notebooks, documentation, and Git-visible project artifacts. Confirm that no real credentials or secrets are present and that any required sensitive values are supplied through documented external configuration. | Pending | Pending |
## 8. Coverage Summary

Phase 2 traceability has been structurally verified against the authoritative requirements artifacts.

### Coverage Results

| Artifact Type | Authoritative Count | Traceability Count | Result |
| --- | ---: | ---: | --- |
| Stakeholder needs | 44 | 44 | Pass |
| Use cases | 3 | 3 | Pass |
| Functional requirements | 72 | 72 | Pass |
| Non-functional requirements | 47 | 47 | Pass |

Additional checks confirmed:

- Every stakeholder need has a traceability row.
- Every use case has a traceability row.
- Every functional requirement appears exactly once and in authoritative order.
- Every non-functional requirement appears exactly once and in authoritative order.
- No Must stakeholder need lacks downstream FR/NFR coverage.
- Every functional and non-functional requirement retains an applicable verification method from its authoritative requirement definition.
- Implementation and test evidence that does not yet exist is recorded as `Pending` rather than fabricated.
- Traceability remains within the approved perception-MVP scope.

### Deferred Stakeholder Outcomes

Two Should-level stakeholder needs are intentionally not converted into perception-MVP verification requirements:

- `SN-OPS-01` — faster and more consistent trailer unloading
- `SN-SAFE-02` — reduced exposure to repeated lifting, reaching, bending, and fatigue-producing tasks

These are project-level intended outcomes.

The current perception MVP cannot establish those real-world operational or ergonomic benefits by itself.

They require future controlled operational, physical-system, and/or ergonomic evaluation before such benefits can be claimed as verified.

### Traceability Reconciliation Performed

Construction of this matrix identified source-traceability omissions in existing requirements.

The following source metadata was reconciled without changing requirement behavior:

- `SN-SAFE-03` was linked to `FR-DET-05`, `FR-OUTPUT-05`, and `FR-ERROR-03`.
- `SN-SAFE-05` was linked to `NFR-SAFE-01` and `NFR-SAFE-02`.
- `SN-REV-06` was linked to `NFR-DOC-06`.

These changes repair upstream stakeholder traceability while preserving the previously approved functional and non-functional requirement statements.

### Phase 2 Traceability Status

**Structural traceability status: Complete**

Implementation, automated-test, evaluation, demonstration, and other execution evidence remains `Pending` until the corresponding later Engineering OS work is implemented and verified.

The traceability matrix shall be updated as those evidence artifacts become available.

Phase 2 is not yet approved or tagged. The next step after this artifact passes its post-task self-check is Phase 2 requirements verification and phase-gate review.
