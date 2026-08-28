# SmartTruck Engineering Decision Log

This document records decisions that materially affect project scope, architecture, implementation, testing, validation, or public presentation.

---

## DEC-001 — Present SmartTruck as a standalone portfolio project

**Date:** 2026-08-06
**Status:** Approved
**Phase:** Phase 1 — Project Charter

### Context

SmartTruck may be used for multiple internship and junior-level job applications.

Public project materials must remain reusable, professional, and independent of any specific employer or workplace.

### Decision

SmartTruck will be presented as a standalone, employer-neutral engineering portfolio project.

### Consequences

- Public materials will not identify a specific employer.
- Confidential workplace information will not be included.
- Operational figures will be presented as representative assumptions.
- The problem statement will stand independently.
- Public documentation will avoid unrelated project references.
---

## DEC-002 — Shift the project from segmentation-centered perception to spatial perception

**Date:** 2026-08-06
**Status:** Approved
**Phase:** Phase 1 — Project Charter

### Context

The previous Detectron2 experiment focused on package detection or segmentation.

Detection and segmentation identify visible objects in image space, but they do not provide all spatial information required by a robotic controller.

### Decision

The central SmartTruck prototype will use RGB-D or simulated-depth perception to calculate:

- Object depth
- Three-dimensional object position
- Camera-to-object distance
- Arm-to-object distance
- Measurement validity
- Controller-ready spatial output

### Consequences

- Detectron2 will remain an initial two-dimensional baseline.
- Depth processing becomes a required subsystem.
- Coordinate-frame definitions become mandatory.
- Blender-generated ground truth will be used for quantitative validation.
- Controller-ready JSON becomes a required project output.
---

## DEC-003 — Limit the initial release to perception and simulated controller output

**Date:** 2026-08-06
**Status:** Approved
**Phase:** Phase 1 — Project Charter

### Context

A complete unloading system would also require mechanical design, grasp planning, inverse kinematics, motion planning, actuator control, collision avoidance, and physical safety validation.

Including all of these areas in the first release would make the project too broad and difficult to validate within the available time.

### Decision

The initial SmartTruck release will focus on:

- Synthetic-data generation
- Object detection or segmentation
- Depth processing
- Three-dimensional position calculation
- Coordinate transformations
- Arm-to-object distance calculation
- Target selection
- Controller-ready JSON
- Ground-truth evaluation

Physical actuation, grasp execution, and complete motion planning will remain conceptual or simulated.

### Consequences

- The project can be completed and evaluated as a focused perception prototype.
- Mechanical-arm geometry may remain simplified.
- The project will not claim physical unloading capability.
- Future work may add grasping, motion planning, and hardware integration after the perception pipeline is validated.

---

## DEC-004 — Confirm RGB-D spatial perception as the primary MVP architecture

**Date:** 2026-08-07
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

Phase 1 established the shift from segmentation-centered perception toward spatial perception.

During Phase 2 refinement, the required MVP perception architecture was clarified further.

Instance segmentation alone can identify visible object regions, but the simulated controller also requires object-associated depth, three-dimensional position, coordinate transformation, distance, validity information, and structured output.

The previous Detectron2 experiment remains useful as evidence of an earlier two-dimensional perception approach and should not be discarded.

### Decision

The primary SmartTruck MVP perception architecture will combine:

- RGB scene information
- Instance segmentation
- Object-associated depth
- RGB-D back-projection or equivalent three-dimensional reconstruction
- Camera-frame object position
- Coordinate transformation
- Arm-base-frame object position
- Arm-to-object distance
- Confidence and validity information
- Controller-ready structured output

The previous Detectron2 work will be retained as an initial baseline experiment rather than used as the complete perception architecture.

### Consequences

- Instance segmentation remains an important subsystem but is not sufficient by itself.
- Depth processing and three-dimensional geometry remain mandatory MVP components.
- Camera and arm coordinate frames must be explicitly defined.
- Blender ground truth will be used to validate spatial predictions.
- Detectron2 results may be reported as historical baseline evidence.
- The final portfolio narrative will emphasize spatial perception rather than segmentation alone.
---

## DEC-005 — Use instance segmentation masks for object-depth association

**Date:** 2026-08-07
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

Bounding boxes include background pixels and potentially portions of nearby objects.

Using the full bounding-box region for depth association can contaminate the depth samples used to estimate an object’s spatial position.

Instance segmentation masks provide a tighter object-specific image region and are therefore better suited for associating depth measurements with individual packages and bins.

### Decision

Instance segmentation masks will be the required object boundary for depth association in the SmartTruck MVP.

Bounding boxes may still be retained for:

- Visualization
- Auxiliary detection output
- Debugging
- Model comparison

Depth values used for spatial calculations shall be sampled from the object’s segmentation-mask region rather than from the entire bounding-box region.

### Consequences

- The MVP perception pipeline requires instance masks for spatial processing.
- Functional requirements that currently allow either a mask or bounding box for depth association must be reconciled.
- Bounding boxes remain optional secondary outputs.
- Depth-validity and depth-coverage calculations will operate on mask-associated pixels.
---

## DEC-006 — Distinguish object range from full physical package dimensions

**Date:** 2026-08-07
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

The term "depth" can refer to different concepts.

In the SmartTruck perception pipeline, the representative depth measurement is the camera-to-visible-object range derived from the RGB-D data.

This is different from reconstructing the package's complete physical length, width, and depth, especially when some surfaces are hidden or occluded.

Requiring complete object reconstruction for the MVP would add unnecessary shape-completion and hidden-surface inference work.

### Decision

For the SmartTruck MVP:

- Representative object depth means camera-to-visible-object range.
- Spatial calculations will use visible and measurable object geometry.
- Complete physical length, width, and depth reconstruction is not required.
- Hidden dimensions and hidden surfaces do not need to be inferred.
- Full shape completion and hidden-surface reconstruction are deferred to future work.

Known Blender object dimensions may still be exported as ground-truth metadata for evaluation or later experimentation.

### Consequences

- Depth requirements must use clear terminology distinguishing range from physical dimensions.
- The MVP will not claim complete 3D reconstruction of partially occluded packages.
- Visible surface geometry and approximate visible dimensions may be treated as secondary outputs.
- Ground-truth object dimensions may exist even when the perception system does not attempt to predict them.
---

## DEC-007 — Focus MVP spatial outputs on visible and measurable geometry

**Date:** 2026-08-07
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

The SmartTruck MVP does not require complete object reconstruction.

The perception subsystem should prioritize measurements that can be obtained reliably from visible RGB-D information and that are useful to a downstream controller.

Visible surface geometry, orientation, and approximate visible dimensions may provide useful additional information, but they are not required to prove the core spatial-perception workflow.

### Decision

The primary MVP perception outputs will include, when valid:

- Object identifier
- Object class
- Instance segmentation mask
- Detection confidence
- Object-associated range/depth
- Camera-frame three-dimensional position
- Arm-base-frame three-dimensional position
- Arm-to-object distance
- Visibility, occlusion, or validity status
- Controller-ready structured output

The following may be implemented as secondary or **Should** capabilities:

- Visible-surface geometry
- Visible-surface orientation
- Approximate visible dimensions

Complete hidden-object geometry and full-object reconstruction are not required for the MVP.

### Consequences

- Functional requirements will prioritize validated spatial position and distance over complete object reconstruction.
- Visible-surface information may be added when it materially improves target interpretation or portfolio evidence.
- Missing hidden geometry will not automatically make an otherwise valid visible-object measurement invalid.
- Evaluation metrics will focus primarily on detection, range/depth, three-dimensional position, and arm-relative distance.
---

## DEC-008 — Make camera-to-arm coordinate transformation explicit

**Date:** 2026-08-07
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

RGB-D back-projection initially produces object coordinates in the camera coordinate frame.

A robotic controller cannot directly use those coordinates unless they are transformed into a coordinate frame meaningful to the mechanical system.

For the SmartTruck MVP, the mechanical-arm base frame is the primary controller-facing spatial reference.

Blender can provide known camera, arm, object, and world poses for synthetic ground truth and validation.

### Decision

The SmartTruck perception pipeline shall:

- Back-project valid RGB-D measurements into the camera coordinate frame.
- Use known or calibrated extrinsic transformation data.
- Transform valid object positions from the camera frame into the mechanical-arm base frame.
- Preserve the source frame, destination frame, units, and transformation metadata.
- Use Blender-known poses as synthetic ground truth for validating the transformation pipeline.

### Consequences

- Camera-frame XYZ and arm-base-frame XYZ are distinct outputs.
- Coordinate transformation becomes an explicit subsystem rather than an implied calculation.
- Camera extrinsic calibration or equivalent known transformation data is required.
- Arm-to-object distance calculations shall use compatible coordinates in the arm-base frame.
- Transformation failures must invalidate downstream arm-relative calculations rather than produce misleading values.
---

## DEC-009 — Keep robotic reachability outside the perception subsystem

**Date:** 2026-08-07
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

The perception subsystem can estimate object geometry, position, distance, confidence, and validity.

Determining whether a robotic arm can actually reach, grasp, and move to an object requires additional robotics capabilities such as inverse kinematics, collision checking, motion planning, grasp planning, and actuator control.

Including these responsibilities inside the perception subsystem would blur system boundaries and expand the MVP scope.

### Decision

The SmartTruck perception subsystem will report:

- Object geometry that is visible and measurable
- Camera-frame position
- Arm-base-frame position
- Arm-to-object distance
- Confidence
- Visibility or occlusion state
- Spatial validity

The perception subsystem will not determine robotic reachability.

The following remain responsibilities of a future controller or robotics layer:

- Reachability analysis
- Inverse kinematics
- Collision avoidance
- Motion planning
- Grasp execution
- Actuator commands

### Consequences

- Target-selection logic in the perception MVP must not claim physical reachability unless a separate simulated rule is explicitly introduced later.
- Requirements using terms such as `reachable object` must be reviewed and clarified.
- Perception outputs may support future reachability analysis without implementing it.
---

## DEC-010 — Use controlled illumination as the nominal operating condition

**Date:** 2026-08-07
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

RGB perception quality depends on scene illumination.

The conceptual SmartTruck platform can provide its own lighting near the local manipulation workspace instead of relying entirely on uncontrolled ambient trailer lighting.

However, training and validation against only one perfectly fixed lighting condition could make the perception system overly dependent on a narrow synthetic appearance.

### Decision

Controlled illumination will be treated as the nominal operating condition for the SmartTruck MVP.

The synthetic-data environment shall:

- Define a documented nominal lighting configuration.
- Represent lighting appropriate to the local manipulation workspace.
- Include reasonable variations in intensity, direction, color temperature, or shadow conditions during training and evaluation.
- Avoid assuming that every RGB image will have exactly identical illumination.

Exact lamp hardware, power requirements, mounting design, and industrial illumination specifications are not required for the MVP.

### Consequences

- Blender scene generation will require a repeatable nominal lighting configuration.
- Lighting variation becomes part of synthetic-data robustness testing.
- The system does not need to solve unrestricted low-light perception for the initial release.
- Future hardware design may define specific illumination components and specifications.
---

## DEC-011 — Use Python as the MVP implementation language

**Date:** 2026-08-07
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

The SmartTruck MVP requires rapid experimentation across Blender integration, computer vision, depth processing, three-dimensional geometry, evaluation, and machine-learning tooling.

Python provides direct access to the primary tools expected for the MVP, including:

- Blender Python API
- OpenCV
- Open3D
- NumPy
- Machine-learning frameworks
- Evaluation and visualization libraries
- JSON and data-processing utilities

Introducing C++ solely to make the portfolio appear more advanced would increase implementation overhead without addressing a demonstrated performance bottleneck.

### Decision

Python will be the primary implementation language for the SmartTruck MVP.

C++ will not be introduced unless a future component has a technically justified requirement such as:

- Real-time performance
- Low-level sensor integration
- Actuator or controller integration
- Deployment constraints
- Performance-critical processing

### Consequences

- MVP development will prioritize correctness, validation, modularity, and iteration speed.
- Blender automation and perception code may share a Python-based toolchain.
- Performance measurements will still be recorded where relevant.
- C++ remains a future engineering option rather than a portfolio requirement.
---

## DEC-012 — Use a local manipulation workspace for perception

**Date:** 2026-08-07
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

The conceptual SmartTruck mechanical frame moves progressively into the trailer during unloading.

Because the perception system operates near the mechanical arms, the MVP does not need a single sensor to observe and measure the entire trailer interior from the entrance.

Imposing whole-trailer long-range sensing would add unnecessary sensor-range, occlusion, calibration, and validation requirements that do not support the current manipulation-focused scope.

### Decision

The SmartTruck MVP perception system will primarily observe the local manipulation workspace surrounding the mechanical arms.

The system will:

- Detect and measure objects within the configured local perception workspace.
- Use camera placement appropriate to the nearby manipulation region.
- Evaluate object range and spatial accuracy within that local workspace.
- Allow the conceptual mechanical frame to move progressively through the trailer.

Whole-trailer perception from a single fixed entrance sensor is not required for the MVP.

### Consequences

- Sensor-range requirements will be based on the local manipulation workspace rather than full trailer length.
- Synthetic scenes should emphasize realistic nearby package arrangements and occlusions.
- Camera placement and validation distances can remain aligned with the arm workspace.
- Future versions may add wider-area sensing or multi-camera coverage if justified.
---

## DEC-013 — Use Blender as both simulation environment and ground-truth source

**Date:** 2026-08-07
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

The SmartTruck MVP requires synchronized perception inputs and reliable ground-truth spatial data for quantitative validation.

Blender can provide both the simulated scene and the exact scene metadata needed to evaluate predicted depth, three-dimensional position, coordinate transformations, and arm-relative distance.

### Decision

Blender will serve as both:

1. The synthetic simulation environment.
2. The authoritative ground-truth source for controlled MVP validation.

Synthetic samples should support synchronized export of:

- RGB images
- Depth maps
- Instance segmentation masks
- Camera intrinsics
- Camera pose
- Object identifiers
- Object classes
- Ground-truth object positions
- Known object dimensions
- Mechanical-arm base pose or reference
- Coordinate-frame metadata
- Scene and frame identifiers

### Consequences

- Predicted spatial outputs can be compared directly with known synthetic ground truth.
- Dataset generation must preserve synchronization between imagery and metadata.
- Ground-truth coordinate frames and units must be documented.
- Blender object dimensions may be exported even when full physical-dimension prediction is outside the MVP.
- Evaluation will prioritize controlled quantitative validation before broader real-image claims.

---

## DEC-014 — Make the repository authoritative for Engineering OS continuity

**Date:** 2026-08-10
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

SmartTruck development may continue across multiple ChatGPT sessions or developer work sessions.

Conversational context can become incomplete, stale, uncertain, or inconsistent with the actual repository state.

Relying on conversational memory as the primary continuity mechanism could cause completed work to be regenerated, approved decisions to be contradicted, incorrect branches or tasks to be resumed, or implementation to drift from requirements and scope.

A lightweight repository-based continuity mechanism is therefore required.

### Decision

The SmartTruck repository will be the authoritative source for Engineering OS project continuity.

The project will maintain:

- `docs/engineering_os/project_state.md` as a concise active-state checkpoint.
- `docs/engineering_os/workflow.md` as the Engineering OS execution and self-check protocol.
- Pre-task and post-task self-checks around meaningful engineering work.
- Requirement and decision tracing before implementation.
- Verification or test definition before executable implementation when practical.
- Explicit recovery from repository artifacts whenever conversational context is incomplete, stale, uncertain, or conflicting.

For executable work, Engineering OS will use a TDD-adjacent loop rather than claiming that every project artifact follows literal unit-test-first TDD.

If repository evidence conflicts with conversational memory, repository evidence takes precedence and implementation shall stop until authoritative context has been reloaded.

Executable self-check automation and CI enforcement are deferred until the manual protocol has proven useful and a later engineering phase justifies them.

### Consequences

- New sessions can recover current project context directly from the repository.
- Completed phase artifacts shall not be regenerated merely because conversation history is unavailable.
- Meaningful tasks will begin with repository, requirement, decision, scope, and verification checks.
- Meaningful tasks will end with verification, diff review, consistency checks, and project-state updates when applicable.
- `project_state.md` becomes part of normal Engineering OS state maintenance.
- The workflow remains lightweight and manual for now.
- Existing approved phase tags remain unchanged.
- Phase 2 continues from its current state after this infrastructure update, with the requirements traceability matrix as the next requirements artifact.

---

## DEC-015 — Define Phase 3 as System Architecture and Interface Design

**Date:** 2026-08-10
**Status:** Approved
**Phase:** Phase 2 — Requirements Analysis

### Context

Phase 2 has established stakeholder needs, use cases, functional requirements, non-functional requirements, and bidirectional requirements traceability.

The repository did not previously define the Engineering OS phase that follows requirements analysis.

Beginning implementation directly from the requirements would skip an explicit architecture and interface-design step and increase the risk of inconsistent subsystem boundaries, data contracts, coordinate-frame handling, configuration structure, and verification planning.

### Decision

The next Engineering OS phase shall be:

**Phase 3 — System Architecture and Interface Design**

Phase 3 will translate the approved Phase 2 requirements into an implementation-ready system design.

Phase 3 shall define, as applicable:

- Major MVP subsystem boundaries
- Responsibilities of each subsystem
- End-to-end perception data flow
- Module and package organization
- Input and output interfaces
- Controller-ready output schema
- Synthetic-data and ground-truth interfaces
- Coordinate frames and transformation relationships
- Units and spatial-data conventions
- Configuration structure
- Error, validity, and uncertainty propagation
- Evaluation interfaces
- Requirement-to-component traceability
- Architecture-level verification planning

Phase 3 shall not implement the perception pipeline.

Physical actuation, robotic reachability, inverse kinematics, collision avoidance, motion planning, grasp execution, and safety-rated control remain outside the current MVP architecture boundary except where future integration interfaces must be documented.

### Consequences

- Phase 2 may authorize progression into a formally defined architecture phase once its gate is approved.
- Implementation will not begin until the relevant Phase 3 architecture and interfaces are defined and reviewed.
- Phase 3 artifacts must remain traceable to approved Phase 2 requirements and decisions.
- Interface definitions must preserve explicit coordinate frames, units, validity information, and uncertainty handling.
- The architecture must maintain the perception-plus-simulated-controller boundary established by prior decisions.
- Phase 3 shall prepare the project for a later implementation phase without prematurely expanding scope.

---

## DEC-016 — Define representative object range as Euclidean camera-to-visible-object range

**Date:** 2026-08-14
**Status:** Approved
**Phase:** Phase 3 — System Architecture and Interface Design

### Context

Phase 2 defines the SmartTruck representative spatial measurement as a camera-to-visible-object range derived from valid instance-mask-associated RGB-D data.

The approved requirements and prior decisions distinguish this quantity from a package's complete physical dimensions, but they do not explicitly state whether the range is:

- Axial depth measured along the camera optical axis, or
- Euclidean distance from the camera optical center to visible object geometry

These quantities differ away from the optical axis and require different back-projection behavior.

Leaving the distinction implicit would create ambiguity in camera-frame reconstruction, synthetic ground-truth generation, evaluation, and later RGB-D integration.

### Decision

For the SmartTruck MVP:

- `representative_range` shall mean Euclidean camera-to-visible-object range.
- The range shall represent straight-line physical distance from the camera optical center to the applicable representative visible-object geometry.
- `representative_range` shall not be assumed to equal camera-frame `Z_c`.
- Raw RGB-D data may provide axial depth, Euclidean range, or another documented spatial measurement.
- Source measurement semantics shall be identified explicitly.
- When source measurements do not already use the SmartTruck Euclidean-range convention, conversion shall be explicit before the normalized value is reported as `representative_range`.
- Camera-frame back-projection shall use equations consistent with the actual source measurement semantics.
- The exact object-level estimator used to select or aggregate representative visible-object geometry remains an implementation decision and shall be documented separately.

### Consequences

- `coordinate_systems.md` shall define both axial-depth and Euclidean-range back-projection semantics.
- Camera-frame reconstruction shall not silently substitute `representative_range` for `Z_c`.
- Synthetic ground truth shall use the same Euclidean-range meaning when evaluating `representative_range`.
- Depth-source adapters shall preserve source measurement semantics and perform explicit conversion where required.
- Evaluation shall compare predicted and ground-truth range only when their spatial meanings and units are compatible.
- Existing Phase 2 requirements remain valid because this decision clarifies the previously unspecified meaning of camera-to-visible-object range without changing the approved visible-geometry scope.

---

## DEC-017 — Define Phase 4 as MVP Implementation and Verification

**Date:** 2026-08-17
**Status:** Approved
**Phase:** Phase 3 — System Architecture and Interface Design

### Context

Phase 3 has translated the approved Phase 2 requirements into an implementation-ready architecture consisting of:

- Major MVP subsystem boundaries
- End-to-end perception data flow
- Module and package organization
- Interface contracts
- Controller-ready output contracts
- Coordinate-frame and unit conventions
- Camera back-projection semantics
- Camera-to-arm-base transformation semantics
- Synthetic ground-truth interfaces
- Evaluation interfaces
- Validity, failure, and uncertainty behavior
- Architecture-level requirement and decision traceability

`DEC-015` intentionally prohibited perception implementation during Phase 3 and stated that Phase 3 would prepare the project for a later implementation phase.

The Phase 3 gate therefore requires an explicitly defined next phase before implementation can be authorized.

### Decision

The next Engineering OS phase shall be:

**Phase 4 — MVP Implementation and Verification**

Phase 4 will implement the approved SmartTruck perception MVP using the Phase 2 requirements and Phase 3 architecture as the governing baseline.

Phase 4 shall implement, as applicable:

- Modular Python package structure defined by the approved architecture
- Scene and RGB-D input handling
- Object detection and instance-segmentation integration
- Instance-mask-based depth association
- Representative visible-object range calculation
- Camera-frame spatial reconstruction
- Camera-to-arm-base coordinate transformation
- Camera-relative and arm-relative distance calculation
- Perception-level target selection
- Controller-ready structured output
- Synthetic Blender data and ground-truth adapters
- Configuration loading and validation
- Validity, error, and unavailable-value propagation
- Unit, frame, calibration, and transformation validation
- Automated tests and verification checks
- Requirement-to-implementation and requirement-to-evidence traceability

Phase 4 shall use a TDD-adjacent implementation loop:

1. Identify the governing requirement, decision, and architecture contract.
2. Define the applicable verification or test before or alongside implementation when practical.
3. Implement the smallest coherent behavior.
4. Run focused verification.
5. Run applicable regression checks.
6. Review the diff and scope.
7. Record evidence and update traceability when evidence actually exists.

Phase 4 may use controlled Blender-generated ground truth for quantitative verification of implemented spatial behavior.

Real images or recorded observations may be used for qualitative or separately supported evaluation, but shall not be represented as equivalent quantitative spatial-accuracy evidence without an independent documented ground-truth method.

Phase 4 shall not expand the MVP into physical robotic control.

The following remain outside the Phase 4 implementation boundary:

- Robotic reachability determination
- Inverse kinematics
- Collision avoidance
- Motion planning
- Grasp execution
- Actuator control
- Safety-rated robot control
- Physical autonomous unloading
- Whole-trailer autonomous perception from a single fixed entrance sensor
- Complete hidden-surface reconstruction
- Complete physical package-dimension recovery

### Consequences

- Phase 3 may authorize progression into Phase 4 after the Phase 3 gate is approved.
- Perception implementation may begin only after that gate approval.
- Phase 2 requirements remain authoritative unless changed through controlled Engineering OS decision and requirements updates.
- Phase 3 architecture, interface contracts, coordinate conventions, and traceability become the implementation design baseline.
- Implementation shall remain traceable to applicable requirements and engineering decisions.
- Tests and verification evidence shall be preserved rather than inferred from successful implementation alone.
- Synthetic quantitative evidence and real or recorded observations shall remain explicitly distinguished.
- Controller-ready output shall remain separate from physical actuator commands.
- Target selection shall not imply robotic reachability or grasp feasibility.
- Public-facing project material shall remain employer-neutral.
- Operational, ergonomic, safety, real-time, and physical-performance claims shall require appropriate measured evidence before being presented as verified outcomes.
- Later implementation evidence shall update the applicable traceability records as it becomes available.

---

## DEC-018 — Require normalized Euclidean-range input at the core depth-association boundary

**Date:** 2026-08-17
**Status:** Approved
**Phase:** Phase 4 — MVP Implementation and Verification

### Context

`DEC-016` defines SmartTruck `representative_range` as Euclidean camera-to-visible-object range.

Approved Phase 3 spatial conventions also require raw source measurement semantics to remain explicit and state that depth-source adapters shall perform explicit conversion when a source provides different semantics, such as axial depth.

The first Phase 4 depth-association implementation must therefore avoid silently treating an arbitrary RGB-D depth value as Euclidean range.

Mixing source-specific axial-depth conversion directly into the core mask-association and representative-range logic would also couple that logic to camera calibration and source-specific behavior unnecessarily.

### Decision

For the initial Phase 4 depth-association implementation:

- The core depth-association boundary shall accept spatial samples that have already been normalized to Euclidean-range semantics.
- The canonical normalized physical unit shall be meters.
- Input measurement semantics shall remain explicit and shall identify the normalized samples as Euclidean range.
- The core depth-association logic shall not silently reinterpret axial depth as Euclidean range.
- A source that provides axial depth or another spatial-measurement meaning shall require a depth-source adapter or equivalent explicit normalization step before those samples enter the core representative-range calculation.
- Source measurement semantics, source unit, normalized semantics, normalized unit, and applicable conversion information shall remain traceable where conversion occurs.
- The first depth-association slice may reject unsupported non-Euclidean source semantics rather than implementing axial-depth conversion prematurely.
- Axial-depth-to-Euclidean-range conversion shall be implemented and verified in a dedicated adapter or normalization slice before such input is accepted as normalized SmartTruck range data.

This decision does not yet select the object-level estimator used to reduce valid mask-associated Euclidean-range samples to one `representative_range`.

That estimator remains a separate Phase 4 implementation decision.

### Consequences

- Core depth-association tests can verify mask association, invalid-value rejection, coverage, validity, units, and representative-range aggregation without silently depending on camera geometry.
- Camera calibration remains required where raw source semantics require geometry-dependent conversion and for later camera-frame XYZ reconstruction.
- Source adapters remain responsible for preserving raw measurement meaning and performing explicit conversion when required.
- The core depth-association implementation can initially support normalized Euclidean-range data only and fail explicitly for unsupported semantics.
- `representative_range` remains consistent with `DEC-016`.
- No axial-depth value may enter the normal prediction path labeled as Euclidean `representative_range` without an explicit documented conversion.

---

## DEC-019 — Use a median-range observed pixel as the representative visible-object point

**Date:** 2026-08-17
**Status:** Approved
**Phase:** Phase 4 — MVP Implementation and Verification

### Context

The approved architecture requires one representative camera-to-visible-object range and one representative camera-frame XYZ position.

Phase 3 deliberately leaves the exact object-level estimator to implementation, but requires the estimator to be documented, deterministic, based on valid instance-mask-associated observations, and consistent with visible geometry.

Phase 3 also states that `representative_range` and `position_camera` should describe compatible representative visible-object geometry. Using the same observed image-space point for both values provides the clearest geometric consistency.

A simple arithmetic aggregate of range values could produce a numeric value that does not correspond to any actual visible pixel. Likewise, choosing independent range and XYZ estimators could make their geometric relationship ambiguous.

### Decision

For the initial SmartTruck MVP:

- Candidate samples shall come only from valid instance-mask-associated observations.
- Candidate spatial values shall already use normalized Euclidean-range semantics according to `DEC-018`.
- The conventional median of the valid Euclidean-range values shall first be calculated.
- The representative observation shall then be an actual valid mask pixel whose Euclidean-range value is closest to that median.
- If multiple candidate pixels are equally close to the median, selection shall be deterministic:
  1. prefer the smaller Euclidean-range value;
  2. then prefer the smaller image row coordinate `v`;
  3. then prefer the smaller image column coordinate `u`.
- The selected image coordinate shall be preserved as the representative pixel `(u, v)`.
- `representative_range` shall be the actual normalized Euclidean-range value at that selected pixel rather than a fabricated or interpolated range value.
- Camera-frame reconstruction shall use the same representative pixel and `representative_range` when producing `position_camera`.
- Bounding-box geometry shall not participate in representative-point selection.
- If the valid mask-associated support is insufficient under the applicable validity configuration, no representative pixel or valid `representative_range` shall be produced.

The Phase 4 depth-association implementation record shall therefore preserve or reference the representative image-space pixel required by downstream camera-frame reconstruction.

### Consequences

- `representative_range` corresponds to an actual visible, mask-associated observation.
- The estimator is deterministic for identical input and configuration.
- Median-based selection reduces sensitivity to extreme range samples while avoiding an aggregate value that has no corresponding image-space observation.
- `representative_range` and later `position_camera` can describe the same representative visible-surface point.
- For a valid reconstructed point, the implementation can verify the expected relationship:

  `representative_range ≈ ||position_camera||`

  subject to documented numerical tolerance.
- Synthetic ground-truth construction and evaluation shall use compatible representative-point semantics.
- The estimator may be revised later only through a documented implementation or Engineering OS decision with corresponding verification and ground-truth review.


## DEC-020 — Use explicit rotation-plus-translation rigid transforms with fixed validation tolerance

**Date:** 2026-08-19
**Status:** Approved
**Phase:** Phase 4 — MVP Implementation and Verification

### Context

The approved Phase 3 coordinate-system architecture defines the canonical camera-to-arm-base relationship as the rigid transformation `^aT_c` and requires validation of transformation shape, direction, frames, units, finite numeric values, rotation orthonormality, and determinant.

Phase 3 permits equivalent runtime representations such as a homogeneous `4 x 4` matrix or rotation-plus-translation data, but deliberately leaves the concrete Python representation and numerical rigid-rotation tolerance to implementation.

The initial Phase 4 implementation needs a representation that keeps transformation semantics explicit, remains independent of Blender-specific storage, is easy to validate and unit test, and does not introduce an unnecessary numerical-library dependency.

### Decision

For the initial SmartTruck MVP:

- The runtime camera-to-arm-base transformation shall be represented explicitly as:
  - a `3 x 3` rotation matrix;
  - a three-component translation vector;
  - `transform_id`;
  - `source_frame_id`;
  - `destination_frame_id`;
  - `translation_unit`;
  - transformation validity;
  - applicable configuration or calibration reference.
- The representation shall preserve the mathematical meaning of `^aT_c`.
- Point transformation shall follow the approved column-vector relationship:

  `p_a = ^aR_c p_c + ^at_c`

- The source frame shall match the camera-frame identifier associated with `position_camera`.
- The destination frame shall match the requested mechanical-arm base frame.
- The canonical transformation translation unit shall be `m`.
- Rotation and translation components shall contain finite real numeric values; boolean values shall not be accepted as numeric spatial values.
- A valid rotation matrix shall satisfy, using an absolute tolerance of `1e-6`:
  - `R^T R ≈ I`;
  - `det(R) ≈ +1`.
- The tolerance shall be applied directly to the applicable orthonormality matrix components and determinant comparison.
- Reflections, scaling, shearing, malformed dimensions, non-finite values, incompatible frames, incompatible units, or transformation metadata marked invalid shall prevent production of a valid `position_arm_base`.
- The implementation shall not silently invert a transformation whose declared direction is incompatible.
- The original valid `position_camera` shall remain independently available when transformation fails.
- Blender-native transforms shall be converted into this explicit SmartTruck transform representation before use by the core transformation logic.
- A future change to representation or rigid-rotation tolerance shall require corresponding verification and an updated implementation or Engineering OS decision.

### Consequences

- Transformation direction and metadata remain explicit rather than being inferred from matrix contents.
- Rotation validation can detect scaling, reflection, shearing, and malformed orientation data before downstream spatial calculations.
- The initial implementation can remain lightweight and deterministic without requiring a third-party transformation library.
- Synthetic Blender transforms can be adapted at the system boundary without coupling the core transformation logic to Blender conventions.
- Tests can directly verify identity, translation, rotation, frame mismatch, unit mismatch, invalid metadata, and rigid-rotation failure cases.

---

## DEC-021 — Select the nearest perception-valid object using deterministic tie-breaking

**Date:** 2026-08-22
**Status:** Approved
**Phase:** Phase 4 — MVP Implementation and Verification

### Context

`FR-SELECT-01` through `FR-SELECT-04` require the SmartTruck MVP to identify perception-valid target candidates, apply a documented reproducible ranking rule, select no more than one target, and explicitly report `NO_VALID_TARGET` when no candidate qualifies.

The approved Phase 3 target-selection interface intentionally defines the ranking contract without choosing a concrete algorithm. It requires the implemented rule to use explicit inputs, remain deterministic for identical inputs and configuration, avoid dependence on detection ordering, and remain independent of robotic reachability or motion-planning feasibility.

The current Phase 4 spatial pipeline already provides validated perception and spatial information including detection confidence, spatial-validity state, camera-frame position, arm-base-frame position, and arm-to-object distance.

### Decision

For the initial SmartTruck MVP:

- The target-selection rule shall be identified as `nearest_arm_distance_v1`.
- Candidate eligibility shall remain perception-only and shall not evaluate robotic reachability, inverse kinematics, collision checking, motion planning, grasp feasibility, actuator capability, or safety-rated execution state.
- A detection shall be eligible as a target candidate only when all selection-required inputs are valid.
- Candidate evaluation shall require:
  - valid scene, frame, and detection identity;
  - valid detection state;
  - finite real detection confidence meeting or exceeding the configured minimum-confidence threshold;
  - visibility or occlusion information indicating that visible geometry is sufficient for the required MVP spatial measurements;
  - valid representative-range information;
  - valid camera-frame spatial position;
  - valid arm-base-frame spatial position;
  - valid arm-to-object distance;
  - canonical spatial unit `m`.
- Visibility sufficiency shall be represented explicitly for target selection rather than inferred from an undocumented visibility-status string.
- Invalid, missing, malformed, non-finite, or incompatible required inputs shall exclude only the affected detection from candidacy and shall not automatically invalidate unrelated detections.
- Valid candidates shall be ranked by:
  1. smaller valid arm-to-object distance;
  2. higher detection confidence when arm distances are equal;
  3. lexicographically smaller `detection_id` when both distance and confidence are equal.
- The ranking result shall not depend on the incoming order of detection records.
- The selected target shall be the single highest-ranked valid candidate.
- If no detection satisfies the candidate criteria, no object shall be selected and the selection result shall report `NO_VALID_TARGET`.
- The absence of a valid target shall remain distinct from target-selection processing failure.
- The arm-distance value used for ranking shall retain explicit `m` unit semantics and shall not be interpreted as proof of robotic reachability.
- Any future change to candidate criteria, ranking precedence, or tie-breaking shall require corresponding verification and an updated implementation or Engineering OS decision.

### Consequences

- `FR-SELECT-02` gains a concrete deterministic ranking rule that can be tested directly.
- The existing arm-distance output becomes the primary ranking quantity without expanding the MVP into robotics-control responsibilities.
- Confidence provides a deterministic secondary criterion while preserving spatial proximity as the primary rule.
- `detection_id` provides a stable final tie-breaker and prevents accidental dependence on input ordering.
- Missing transformation or arm-reference data prevents the affected object from becoming a valid target because the ranking rule requires valid arm-relative distance.
- Visibility sufficiency must be explicit at the target-selection boundary rather than inferred from ambiguous labels.
- Tests can directly verify candidate inclusion and exclusion, ranking, tie-breaking, order independence, single-target behavior, and `NO_VALID_TARGET`.

---

## DEC-022 — Use an explicit standard-library controller-output schema and status mapping

**Date:** 2026-08-23
**Status:** Approved
**Phase:** Phase 4 — MVP Implementation and Verification

### Context

`FR-OUTPUT-01` through `FR-OUTPUT-06` require the SmartTruck MVP to produce machine-readable controller-ready JSON containing scene and frame identity, one record per detected object, spatial values, units, coordinate-frame identifiers, target-selection state, unavailable-value handling, and a consistent overall processing status.

The approved Phase 3 Controller-Ready Output Interface defines the required semantics but intentionally leaves concrete serialized status names, unavailable-value representation, schema implementation details, and validation mechanism to Phase 4.

The current Python project has no runtime dependencies beyond the standard library, and the completed Phase 4 pipeline already exposes explicit validity and status information for depth association, camera reconstruction, camera-to-arm transformation, spatial distance calculation, and deterministic target selection.

### Decision

For the initial SmartTruck MVP:

- Controller-ready output shall use explicit Python data records that serialize to standard JSON using the Python standard library.
- No third-party JSON-schema dependency shall be required for the initial MVP.
- The top-level controller output shall preserve:
  - `scene_id`;
  - `frame_id`;
  - `processing_status`;
  - `objects`;
  - `selected_target_id` when applicable;
  - applicable configuration reference;
  - applicable frame-level errors.
- Each controller-facing object record shall preserve the applicable approved Phase 3 semantics, including:
  - detection identity and class;
  - detection confidence;
  - visibility or occlusion information when available;
  - explicit measurement-validity information;
  - representative range and unit;
  - camera-frame XYZ and camera-frame identifier;
  - arm-base-frame XYZ and arm-base-frame identifier;
  - camera and arm distances with independent validity;
  - explicit spatial units;
  - target-candidate state;
  - selected-target state;
  - object processing status;
  - applicable object-level error information.
- Invalid or unavailable physical measurements shall serialize as JSON `null` and shall remain accompanied by the applicable explicit validity or status information.
- Artificial numeric zero shall not be used to represent unavailable physical measurements.
- Three-dimensional position tuples shall serialize as JSON arrays while retaining explicit frame and unit fields.
- The initial top-level `processing_status` vocabulary shall be:
  - `TARGET_SELECTED` — successful processing with one valid perception-level target;
  - `NO_VALID_TARGET` — successful processing with detected objects but no valid target;
  - `NO_OBJECTS_DETECTED` — successful valid-frame processing with no supported detected objects;
  - `INPUT_VALIDATION_FAILED` — frame processing could not proceed because required input or synchronization validation failed;
  - `SPATIAL_PROCESSING_FAILED` — required frame-level spatial processing failed;
  - `SCHEMA_VALIDATION_FAILED` — the controller-ready record failed controller-output schema validation.
- `NO_VALID_TARGET` shall remain a valid successful outcome and shall never be used to represent input, spatial-processing, serialization, or schema-validation failure.
- `TARGET_SELECTED` shall require exactly one selected object, and that object shall also be marked as a valid target candidate.
- `NO_VALID_TARGET` and `NO_OBJECTS_DETECTED` shall require no object to be marked selected.
- `selected_target_id` shall be `null` when no target is selected.
- Object records shall remain present when a detected object has invalid spatial data; invalid spatial values shall not cause the detection record itself to disappear.
- Scene and frame identity shall remain consistent across the top-level record and all object records.
- Controller-output validation shall verify the implemented required fields, data types, allowed statuses, identity consistency, spatial units and frame identifiers, unavailable-value behavior, and target-selection consistency before output is treated as valid.
- Controller-ready output shall remain perception-only and shall not contain or imply robotic reachability, inverse-kinematics feasibility, collision-free motion, grasp feasibility, actuator capability, or safety-rated execution approval.
- Material future changes to required fields, status vocabulary, unavailable-value behavior, units, coordinate-frame semantics, validity semantics, or target-selection mapping shall require corresponding verification and an updated implementation or Engineering OS decision.

### Consequences

- `FR-OUTPUT-01` through `FR-OUTPUT-06` gain a concrete serialization and status contract that can be implemented and tested directly.
- Existing `NO_OBJECTS_DETECTED` and `NO_VALID_TARGET` terminology is preserved rather than renamed at the controller boundary.
- Successful no-target behavior remains clearly distinguishable from processing and schema failures.
- Invalid measurements remain explicit through `null` plus validity/status metadata rather than fabricated numeric values.
- The initial implementation remains lightweight and dependency-minimal while still supporting explicit schema validation.
- Tests can directly verify JSON serializability, required fields, object preservation, identity consistency, unit and frame preservation, null handling, processing-status mapping, and single-target consistency.

---

## DEC-023 — Replace Blender with NVIDIA Isaac Sim as the primary robotics simulation and synthetic ground-truth environment

**Date:** 2026-08-28
**Status:** Approved
**Phase:** Phase 4 — MVP Implementation and Verification

### Context

The approved Phase 2 requirements and Phase 3 architecture currently identify Blender as the controlled synthetic simulation environment and authoritative source of spatial ground truth for SmartTruck verification.

During Phase 4 implementation, the project direction expanded beyond isolated spatial-perception verification toward a longer-term simulated robotic system that may include:

- RGB-D perception;
- instance segmentation;
- camera-to-arm spatial reasoning;
- robotic manipulation;
- motion planning;
- simulated robot controllers;
- eventual ROS 2 integration;
- possible future mobile-platform integration.

Blender can generate controlled synthetic scenes and reference geometry, but it is not primarily designed as an integrated robotics simulation environment.

NVIDIA Isaac Sim provides a robotics-focused simulation environment supporting articulated robots, physics, synthetic sensors, scene-state information, and integration paths suitable for later ROS 2 and manipulation workflows.

The project's current computer does not provide suitable NVIDIA RTX hardware for practical local Isaac Sim use. This is treated as a development-environment constraint rather than an architectural reason to retain Blender.

The project owner intends to obtain a desktop workstation with hardware appropriate for the selected simulation environment before simulator-intensive implementation begins.

### Decision

For the future SmartTruck simulation and synthetic-verification environment:

- NVIDIA Isaac Sim shall replace Blender as the primary robotics simulation environment.
- Blender shall no longer be a required SmartTruck architecture dependency.
- Isaac Sim shall become the intended authoritative controlled synthetic environment for later spatial and robotic simulation evidence.
- Simulator integration shall not require rewriting the existing tested SmartTruck Python spatial core.
- Simulator-specific behavior shall remain at system boundaries or adapters wherever practical.
- The existing SmartTruck spatial pipeline shall continue to operate on explicit inputs and interfaces rather than directly depending on Isaac Sim APIs.
- Synthetic RGB, depth, segmentation, camera metadata, robot-state information, and other simulator outputs shall cross explicit interfaces before entering SmartTruck processing.
- Prediction inputs and authoritative synthetic ground truth shall remain logically separated.
- Sensor observations used by the SmartTruck prediction path shall not automatically be treated as independent ground-truth evidence.
- Where quantitative verification requires ground truth, the reference value shall be derived from an independent simulator-authoritative scene-state, transform, annotation, or equivalent truth path appropriate to the requirement.
- A simulated depth measurement shall not be compared against itself and presented as independent spatial-accuracy evidence.
- Existing requirements that explicitly name Blender shall retain their intended verification semantics but shall be updated through the Engineering OS change and traceability process to reference the approved Isaac Sim synthetic environment.
- Existing Phase 3 architecture sections, interface contracts, traceability rows, gate conditions, and decisions that explicitly require Blender shall be reviewed and updated before simulator-dependent verification is claimed.
- Existing automated unit-test evidence remains valid where the tested behavior is simulator-independent.
- Isaac Sim adoption shall not itself constitute evidence of:
  - perception accuracy;
  - spatial accuracy;
  - robotic reachability;
  - inverse-kinematics feasibility;
  - collision-free motion;
  - grasp success;
  - actuator execution;
  - physical unloading performance;
  - safety;
  - real-time performance.
- Simulator-dependent quantitative claims shall require executed and preserved verification evidence.
- Development planning may assume access to a future NVIDIA RTX desktop capable of running the selected Isaac Sim workflow.
- Until that environment is available, simulator-independent implementation, automated testing, interface design, and traceability work may continue on the existing development system.
- Any future replacement of Isaac Sim as the authoritative simulation environment shall require a new Engineering OS decision and corresponding traceability review.

### Consequences

- Blender-specific assumptions must be removed or revised from the active SmartTruck architecture and verification plan.
- Phase 2 verification language that explicitly names Blender requires controlled amendment without changing the underlying intent of the affected requirements.
- Phase 3 architecture and traceability artifacts require an impact review because the approved architecture explicitly identifies Blender as the authoritative synthetic ground-truth environment.
- The existing Phase 4 Python spatial implementation does not need to be discarded because its core geometry, transformation, distance, target-selection, and controller-output behavior is simulator-independent.
- Existing automated tests remain useful implementation evidence but do not satisfy simulator-ground-truth requirements that are currently still pending.
- Isaac Sim can later provide a common environment for synthetic sensing, robot articulation, manipulation, and broader robotics integration.
- Future ROS 2 and MoveIt 2 integration can be introduced through explicit interfaces without coupling the current SmartTruck core to the simulator.
- Development-environment requirements become explicit: simulator-intensive work depends on access to suitable NVIDIA RTX hardware.
- The Phase 4 gate shall not be approved until the architectural impact of this decision has been incorporated into the affected authoritative artifacts and required Phase 4 verification obligations have been reassessed.

---

## DEC-024 — Use a model-independent instance-segmentation provider interface

**Date:** 2026-08-28
**Status:** Approved
**Phase:** Phase 4 — MVP Implementation and Verification

### Context

The SmartTruck spatial-perception architecture requires object-specific image regions so that representative range measurements are associated with the visible pixels belonging to each detected object rather than with an entire bounding box.

Earlier project planning identified Detectron2 as a possible perception baseline. Phase 4 implementation, however, has demonstrated that the tested SmartTruck spatial core does not require Detectron2 directly.

The current implemented pipeline operates downstream from detection and segmentation. Its spatial-processing responsibilities begin with explicit object identity, instance-mask-associated range information, validity state, and related metadata.

Committing the architecture to a specific inference framework would unnecessarily couple:

- detection and segmentation;
- depth association;
- spatial reconstruction;
- target selection;
- simulator integration;
- future model experimentation.

Future perception implementations may use different segmentation technologies depending on accuracy, hardware, licensing, deployment, and integration requirements.

Potential implementations may include neural instance-segmentation models, simulator-generated segmentation for controlled integration testing, or another compatible perception backend.

OpenCV may support image acquisition, preprocessing, calibration, visualization, geometric processing, and related computer-vision utilities, but OpenCV itself shall not be treated as a substitute for the required instance-segmentation capability unless an implemented method actually produces the required object-specific masks.

### Decision

For the SmartTruck perception architecture:

- Detectron2 shall no longer be a required architecture or implementation dependency.
- The SmartTruck core shall depend on an explicit **instance-segmentation provider interface** rather than on a specific machine-learning framework.
- The provider interface shall expose, at minimum, the information required by downstream SmartTruck processing:
  - scene or frame identity as applicable;
  - unique detection identity;
  - object class or supported semantic label;
  - detection or segmentation confidence when applicable;
  - object-specific instance mask;
  - explicit detection or segmentation validity state.
- The instance mask shall remain the primary region used for object-depth association unless a later approved Engineering OS decision changes that rule.
- Bounding boxes alone shall not replace instance masks for representative-range association where neighboring or background depth contamination would violate approved depth-association requirements.
- Downstream SmartTruck modules shall consume provider outputs through explicit interfaces rather than importing or depending directly on a particular model framework where practical.
- The spatial core shall remain independently testable without requiring a neural-network model, GPU inference environment, or simulator.
- A future concrete model may use YOLO segmentation, another segmentation model, or another compatible implementation, provided that it satisfies the approved provider contract and verification requirements.
- Selection of a specific model family shall be treated as an implementation choice unless it materially changes architecture, interfaces, requirements, licensing obligations, or project scope.
- Model licensing, redistribution restrictions, pretrained-weight licensing, runtime dependencies, and deployment constraints shall be reviewed before a specific external perception framework becomes a required project dependency.
- OpenCV may be used as a supporting computer-vision library where appropriate but shall not be represented as providing instance segmentation unless the implemented OpenCV-based method actually does so.
- Isaac Sim segmentation or annotation outputs may be used as simulator inputs, integration fixtures, or controlled reference data according to the applicable verification design.
- Simulator-authoritative segmentation ground truth shall remain distinguishable from predicted segmentation output when evaluating perception performance.
- Ground-truth masks shall not be passed through the prediction path and then presented as evidence of model segmentation accuracy.
- Existing Phase 4 spatial-processing tests remain valid because they verify behavior downstream from the perception-provider boundary.
- Any future perception backend shall preserve the explicit validity, object identity, mask association, units, coordinate-frame, and failure-propagation semantics required by downstream SmartTruck interfaces.
- A future change from instance-mask-based association to another object-region representation shall require a new Engineering OS decision and corresponding requirement, architecture, and traceability review.

### Consequences

- Detectron2-specific coupling is removed from the intended SmartTruck architecture.
- SmartTruck remains free to evaluate different instance-segmentation models without rewriting the tested spatial core.
- YOLO or another model can be introduced later without becoming an unnecessary architectural commitment today.
- The perception-provider boundary becomes an explicit integration point between image-based AI inference and the existing spatial-processing pipeline.
- The existing mask-associated depth design remains valid.
- Existing camera reconstruction, rigid transformation, distance calculation, deterministic target selection, and controller-output implementation do not need to be rewritten.
- Unit tests for downstream spatial behavior can continue to use deterministic test fixtures without requiring model inference.
- Simulator integration can exercise the downstream pipeline independently of the final learned perception model.
- Perception-model evaluation remains distinct from downstream spatial-geometry evaluation.
- Future public documentation can describe SmartTruck as supporting pluggable instance-segmentation backends rather than claiming implementation of a model that has not yet been integrated and verified.
