# SmartTruck System Architecture

## Document Control

| Field | Value |
| --- | --- |
| Project | SmartTruck Unloading System |
| Phase | Phase 3 — System Architecture and Interface Design |
| Document | System Architecture |
| Version | 0.1 |
| Status | Draft |
| Date | 2026-08-12 |
| Owner | Tewodros Asrat |

## 1. Purpose

This document defines the system-level architecture for the SmartTruck MVP established by the approved Phase 2 requirements baseline.

Its purpose is to translate the approved requirements and architectural decisions into a clear implementation-ready structure by defining:

- Major MVP subsystem boundaries
- Responsibilities of each subsystem
- End-to-end perception and evaluation data flow
- High-level module and package organization
- Configuration boundaries
- Error, validity, and uncertainty propagation
- The boundary between perception output and the simulated controller interface

This document defines architecture rather than executable implementation.

Detailed interface contracts, coordinate-system conventions, requirement-to-component traceability, and implementation evidence are maintained in their corresponding Phase 3 or later Engineering OS artifacts.

## 2. Architecture Scope

The Phase 3 architecture covers the software and simulation structure required to support the SmartTruck perception MVP from controlled synthetic scene generation through controller-ready perception output and quantitative evaluation.

### In Scope

The architecture shall define the structural relationships among:

- Blender-based synthetic scene and ground-truth generation
- RGB and depth input data
- Instance detection or segmentation
- Object-to-depth association
- Representative range estimation
- Camera-frame three-dimensional reconstruction
- Camera-to-arm-base coordinate transformation
- Arm-relative spatial calculations
- Perception-valid target-candidate selection
- Controller-ready structured output
- Visualization and diagnostic outputs
- Quantitative evaluation against Blender ground truth
- Configuration and reproducibility mechanisms
- Validity, uncertainty, and error propagation between subsystems

The architecture shall also define the boundaries and dependencies needed for later implementation without prescribing unnecessary low-level implementation details.

### Outside the Current MVP Architecture Boundary

The following capabilities are not implemented or treated as responsibilities of the perception MVP:

- Physical actuator control
- Robotic reachability determination
- Inverse kinematics
- Collision avoidance
- Motion planning
- Grasp execution
- Safety-rated motion or stopping control
- Complete hidden-surface reconstruction
- Complete physical package-dimension recovery
- Physical unloading execution

Interfaces may preserve information useful to future robotics-control subsystems, but the perception architecture shall not imply that a detected or selected object is physically reachable, graspable, or executable.

## 3. Governing Requirements and Decisions

The architecture is governed by the approved Phase 2 requirements baseline, the Phase 2 gate conditions, and the active engineering decisions recorded in `decision_log.md`.

### Architecture-Driving Requirements

The following requirements materially constrain the system architecture:

- `NFR-MOD-01` — separate major pipeline responsibilities
- `NFR-MOD-02` — define clear module interfaces
- `NFR-MOD-03` — separate configuration from processing logic
- `NFR-DOC-02` — document architecture and end-to-end data flow
- `NFR-QUAL-02` — use explicit coordinate frames and units
- `NFR-INT-01` — define and validate the controller-ready output schema
- `NFR-INT-02` — keep the perception interface independent of robot-control implementation
- `NFR-TEST-03` — preserve requirement-to-verification traceability
- `FR-TRANS-01` — transform camera-frame positions into the arm-base frame
- `FR-TRANS-03` — preserve coordinate-frame traceability
- `FR-OUTPUT-03` — provide complete controller-ready object spatial records
- `FR-SYN-07` — support reproducible synthetic-data generation

Other approved Phase 2 requirements remain applicable even when they are not listed explicitly in this section.

### Governing Decisions

The architecture is especially constrained by:

- `DEC-003` — perception and simulated controller output define the initial release boundary
- `DEC-004` — RGB-D spatial perception is the primary MVP architecture
- `DEC-005` — instance masks are used for object-depth association
- `DEC-006` — representative object range is distinct from complete physical dimensions
- `DEC-007` — prioritize visible and measurable geometry
- `DEC-008` — camera-to-arm coordinate transformation is explicit
- `DEC-009` — robotic reachability remains outside the perception subsystem
- `DEC-010` — controlled illumination is the nominal operating condition
- `DEC-011` — Python is the primary MVP implementation language
- `DEC-012` — perception operates within a local manipulation workspace
- `DEC-013` — Blender is both the simulation environment and authoritative synthetic ground-truth source
- `DEC-015` — Phase 3 defines system architecture and interface design before implementation

If an architectural proposal conflicts with an approved requirement, gate condition, or governing decision, the conflict shall be resolved through the Engineering OS decision and requirements process before implementation proceeds.

## 4. Architecture Principles

The SmartTruck MVP architecture shall follow these principles.

### 4.1 Separate Major Responsibilities

Major perception, spatial-processing, output, evaluation, and synthetic-data responsibilities shall remain separated into distinct architectural components where practical.

The architecture shall avoid a monolithic pipeline in which unrelated responsibilities are tightly coupled.

### 4.2 Preserve Explicit Data Contracts

Data passed between major components shall have defined meaning, structure, units, coordinate frames, validity semantics, and error behavior.

Components shall not depend on undocumented assumptions about upstream data.

### 4.3 Keep Configuration Separate From Processing Logic

Values that materially affect system behavior should be provided through documented configuration rather than embedded throughout processing logic.

This includes thresholds, coordinate-frame identifiers, units, dataset paths, output paths, camera references, lighting settings, and target-selection parameters.

### 4.4 Make Spatial Meaning Explicit

Spatial values shall identify their coordinate frame and measurement units.

Camera-frame and arm-base-frame quantities shall remain distinguishable throughout processing, output, logging, evaluation, and testing.

Coordinate transformations shall be explicit and traceable.

### 4.5 Preserve Validity and Uncertainty

Invalid, unavailable, occluded, uncertain, or otherwise unreliable perception results shall remain distinguishable from valid measurements as data moves through the architecture.

Downstream components shall not silently convert invalid or uncertain measurements into apparently valid spatial output.

### 4.6 Prioritize Visible and Measurable Geometry

The MVP shall represent geometry that can be supported by available RGB-D observations and controlled synthetic ground truth.

Representative object range and visible spatial position shall not be presented as complete hidden-surface reconstruction or full physical package dimensions.

### 4.7 Maintain the Perception-Control Boundary

The perception architecture may provide controller-relevant spatial and validity information, including perception-level target selection.

It shall remain independent of robotic reachability, inverse kinematics, collision avoidance, motion planning, grasp execution, and actuator control.

### 4.8 Design for Reproducibility and Evaluation

Synthetic scene generation, perception processing, and quantitative evaluation shall preserve enough configuration and metadata to reproduce controlled experiments and compare predictions with Blender ground truth.

### 4.9 Prefer Simple, Reviewable Architecture

The Phase 3 architecture shall introduce only the components and abstractions justified by approved requirements.

Additional infrastructure, frameworks, services, or abstraction layers shall not be added solely to make the project appear more complex.

### 4.10 Preserve Requirement Traceability

Major architectural components and interfaces shall remain traceable to the approved Phase 2 requirements and governing decisions.

Later implementation and verification evidence shall be connected back to those requirements through the Engineering OS traceability process.

## 5. System Context

The SmartTruck MVP is a perception prototype that converts synchronized scene observations and calibration metadata into structured spatial information suitable for evaluation and for consumption by a simulated controller.

The MVP operates within a controlled local manipulation workspace rather than attempting whole-trailer autonomous perception and unloading.

### 5.1 External Systems and Actors

The architecture interacts with the following external systems or actors.

#### Blender Simulation Environment

Blender provides the controlled synthetic environment used to generate perception inputs and authoritative ground-truth data.

Blender may provide:

- RGB imagery
- Depth data
- Instance masks
- Object identifiers and classes
- Camera intrinsics
- Camera pose
- Arm-base pose or reference
- Known object positions
- Known object dimensions
- Coordinate-frame metadata
- Scene and frame identifiers
- Reproducibility metadata such as configuration values and random seeds

Blender is treated as the authoritative source of synthetic ground truth for controlled quantitative evaluation.

#### Real or Recorded RGB-D Input Source

The architecture shall allow perception inputs to originate from a compatible RGB-D source when later experiments require observations outside Blender.

Such inputs do not provide authoritative ground truth unless separately established.

Synthetic quantitative results and observations from real or recorded data shall remain distinguishable.

#### Simulated Controller

The simulated controller consumes controller-ready perception output.

It may use reported object identity, spatial position, distance, confidence, validity, visibility, and perception-level target-selection information.

The simulated controller is not part of the perception subsystem and does not convert perception-level target selection into a claim of robotic reachability, graspability, or executable motion.

#### Technical Reviewer or Evaluator

A technical reviewer may inspect:

- Architecture documentation
- Configuration
- Perception outputs
- Visualizations
- Evaluation reports
- Requirement and decision traceability
- Verification evidence

Reviewability is treated as an architectural concern because the MVP is intended to demonstrate both technical behavior and engineering discipline.

### 5.2 System Inputs

At the system boundary, the MVP may receive:

- RGB image or frame data
- Synchronized depth data
- Camera calibration metadata
- Camera and arm-reference transformation metadata
- Scene or frame identifiers
- Runtime configuration
- Detection or model configuration
- Synthetic ground-truth metadata when operating in evaluation mode

Inputs that are required for a spatial calculation shall be validated before dependent calculations are treated as valid.

### 5.3 System Outputs

The MVP may produce:

- Detected-object records
- Instance-mask references or representations
- Representative object range measurements
- Camera-frame XYZ positions
- Arm-base-frame XYZ positions
- Camera-to-object and arm-to-object distances
- Visibility, validity, and uncertainty indicators
- Perception-level target-candidate and selected-target status
- Controller-ready structured output
- Visualization and diagnostic artifacts
- Evaluation metrics and comparison records
- Error and invalid-state information

### 5.4 System Boundary

The SmartTruck MVP boundary begins with perception-relevant scene data and configuration and ends at structured perception output, visualization, diagnostics, and evaluation evidence.

The boundary does not include physical robot execution.

No component inside the perception MVP is responsible for:

- Determining robotic reachability
- Solving inverse kinematics
- Planning collision-free motion
- Determining grasp feasibility
- Executing grasps
- Issuing actuator commands
- Providing safety-rated motion control

Future robotics-control systems may consume the perception interface, but those systems remain architecturally separate from the current MVP.

## 6. Major MVP Subsystems

The SmartTruck MVP is decomposed into major subsystems according to distinct engineering responsibilities.

The subsystem boundaries defined here are logical architecture boundaries. They do not require each subsystem to become a separate process, service, executable, or repository.

Detailed field-level interfaces are defined separately in `interface_contracts.md`.

### 6.1 Synthetic Data Generation

**Responsibility:** Generate controlled Blender scenes, synchronized perception inputs, and authoritative ground-truth metadata for development and evaluation.

Primary responsibilities include:

- Scene configuration
- RGB rendering
- Depth generation
- Instance-mask generation
- Camera calibration export
- Camera and arm-base pose export
- Object metadata export
- Scene and frame identification
- Reproducibility metadata
- Ground-truth spatial data generation

This subsystem provides synthetic inputs to the perception pipeline and authoritative reference data to the evaluation subsystem.

### 6.2 Object Detection and Instance Segmentation

**Responsibility:** Identify relevant visible objects and associate each detection with an object class, confidence value, and instance-level image region.

Primary outputs include:

- Object identifier or detection identifier
- Object class
- Detection confidence
- Instance mask
- Visibility or occlusion information when available

This subsystem does not estimate robotic reachability or physical grasp feasibility.

### 6.3 Depth Association and Representative Range

**Responsibility:** Associate valid depth measurements with each detected object using its instance mask and derive a representative camera-to-visible-object range.

Primary responsibilities include:

- Mask-to-depth association
- Invalid-depth filtering
- Representative range calculation
- Depth-validity determination
- Range-availability reporting

The representative range describes measurable visible geometry and does not imply recovery of complete object dimensions.

### 6.4 Camera-Frame Spatial Reconstruction

**Responsibility:** Convert valid image-space observations and representative range information into a representative three-dimensional object position in the camera coordinate frame.

Primary responsibilities include:

- Camera-intrinsic validation
- RGB-D back-projection
- Camera-frame XYZ calculation
- Camera-frame identification
- Spatial validity reporting

### 6.5 Coordinate Transformation

**Responsibility:** Transform valid camera-frame spatial positions into the mechanical-arm base coordinate frame using explicit transformation metadata.

Primary responsibilities include:

- Transformation-data validation
- Camera-to-arm-base transformation
- Source and destination frame traceability
- Transformation-failure reporting

This subsystem does not determine whether the transformed position is robotically reachable.

### 6.6 Spatial Distance Calculation

**Responsibility:** Calculate controller-relevant spatial distances from valid object positions.

Primary calculations include:

- Camera-to-object distance
- Arm-reference-to-object distance

Distance values shall preserve their coordinate and unit semantics and shall not be generated from invalid spatial states.

### 6.7 Perception-Level Target Selection

**Responsibility:** Determine which detected objects satisfy documented perception-validity criteria and select a perception-level target when applicable.

Selection may consider:

- Detection confidence
- Required spatial-data validity
- Visibility or occlusion status
- Local workspace criteria
- Documented target-selection configuration

A selected perception target represents a valid perception candidate only.

It does not establish robotic reachability, graspability, collision-free access, or executable motion.

### 6.8 Controller-Ready Output Generation

**Responsibility:** Convert validated perception results into a consistent machine-readable output for the simulated controller.

The output subsystem assembles object-level spatial records containing applicable:

- Identity and class information
- Confidence
- Visibility and validity state
- Representative range
- Camera-frame XYZ
- Arm-base-frame XYZ
- Coordinate-frame identifiers
- Measurement units
- Arm-to-object distance
- Target-candidate status
- Selected-target status
- Error or unavailable-value representation

The controller-output contract remains independent of any specific robotics-control implementation.

### 6.9 Visualization and Diagnostics

**Responsibility:** Produce human-reviewable representations of perception behavior and diagnostic information without changing authoritative perception results.

Outputs may include:

- Detection overlays
- Instance-mask visualization
- Depth or range visualization
- Spatial annotations
- Selected-target visualization
- Validity and error indicators
- Diagnostic records

Visualization is observational and shall not become a hidden dependency of the perception pipeline.

### 6.10 Evaluation

**Responsibility:** Compare perception predictions with authoritative synthetic ground truth and generate quantitative and qualitative verification evidence.

Primary responsibilities include:

- Detection and segmentation evaluation
- Representative-range error evaluation
- Camera-frame XYZ error evaluation
- Arm-base-frame XYZ error evaluation
- Distance error evaluation
- Validity and failure accounting
- Preservation of evaluation configuration
- Generation of reviewable evaluation records

Synthetic quantitative results shall remain distinguishable from observations made on real or recorded data.

### 6.11 Cross-Cutting Configuration Support

Configuration is a cross-cutting architectural concern rather than a perception-processing stage.

Configuration support provides documented values needed by multiple subsystems, including:

- Paths
- Camera references
- Coordinate-frame identifiers
- Measurement units
- Confidence thresholds
- Depth-validity parameters
- Target-selection parameters
- Synthetic-generation settings
- Lighting configuration
- Evaluation configuration

Configuration shall remain separate from core processing logic where practical.

## 7. End-to-End Data Flow

The SmartTruck MVP uses a staged data flow in which each subsystem consumes defined upstream information and produces data with explicit validity, coordinate, and unit semantics.

The architecture separates the primary perception flow from evaluation and visualization so that diagnostic or evaluation logic does not become a hidden dependency of runtime perception processing.

### 7.1 Primary Perception Flow

The primary perception flow is:

1. **Acquire scene data and configuration**
   - Receive synchronized RGB and depth data.
   - Load required camera calibration, transformation metadata, scene identifiers, and runtime configuration.
   - When operating on synthetic data, preserve corresponding Blender metadata for later evaluation.

2. **Validate required input metadata**
   - Confirm required RGB, depth, calibration, frame, unit, and configuration information is available and structurally valid.
   - Record invalid or unavailable inputs before dependent spatial processing begins.

3. **Detect and segment visible objects**
   - Produce object detections, classes, confidence values, and instance masks.
   - Preserve visibility, occlusion, and detection-validity information where available.

4. **Associate object masks with depth**
   - Use each valid instance mask to select corresponding depth measurements.
   - Reject or mark invalid depth values according to documented validity rules.
   - Calculate a representative range for objects with sufficient valid depth information.

5. **Reconstruct camera-frame spatial position**
   - Use camera intrinsics and valid object range information to back-project the representative object observation into the camera coordinate frame.
   - Produce an explicitly identified camera-frame XYZ position.

6. **Transform into the arm-base frame**
   - Validate the required camera-to-arm-base transformation.
   - Transform valid camera-frame XYZ positions into the arm-base coordinate frame.
   - Preserve source frame, destination frame, transformation identity, and failure status.

7. **Calculate spatial distances**
   - Calculate camera-relative and arm-relative distances when their required spatial inputs are valid.
   - Do not generate apparently valid distances from invalid upstream coordinates.

8. **Evaluate perception-level target eligibility**
   - Apply documented perception-validity and local-workspace criteria.
   - Mark valid target candidates.
   - Select a perception-level target when selection criteria are satisfied.

9. **Generate controller-ready output**
   - Assemble object-level spatial records.
   - Preserve unavailable values, invalid states, coordinate frames, units, confidence, visibility, and target-selection status.
   - Emit the documented machine-readable controller interface.

10. **Consume output at the simulation boundary**
    - The simulated controller may consume the structured perception result.
    - Perception processing ends at this interface boundary.

### 7.2 Synthetic Evaluation Flow

When Blender ground truth is available, evaluation follows a parallel path rather than altering primary perception calculations.

The evaluation flow is:

1. Blender generates synchronized perception inputs and authoritative ground-truth metadata.
2. The perception pipeline processes the synthetic inputs without receiving ground-truth answer values as prediction inputs.
3. Predictions are preserved with scene and frame identifiers.
4. The evaluation subsystem associates each prediction with the corresponding ground-truth record.
5. Applicable detection, segmentation, range, XYZ-position, transformation, and distance errors are calculated.
6. Invalid, failed, unavailable, or excluded samples are counted explicitly.
7. Evaluation results are preserved with configuration and dataset identifiers sufficient for reproducibility.

Ground-truth values used for evaluation shall not leak into the prediction path in a way that invalidates the evaluation.

### 7.3 Real or Recorded Data Flow

Compatible real or recorded RGB-D observations may enter the same perception flow when appropriate input metadata is available.

Such data may support:

- Qualitative demonstrations
- Failure analysis
- Generalization observations
- Interface validation
- Performance measurements

Unless independent ground truth is available, these observations shall not be presented as quantitative spatial-accuracy validation equivalent to Blender-controlled evaluation.

### 7.4 Visualization and Diagnostic Flow

Visualization and diagnostic components may observe outputs from multiple processing stages.

They may consume:

- RGB frames
- Detection results
- Instance masks
- Depth information
- Spatial positions
- Distances
- Validity states
- Target-selection results
- Evaluation comparisons

Visualization shall not modify authoritative perception results or become required for normal perception-data propagation.

### 7.5 Cross-Cutting Data-Flow Rules

Across all stages:

- Scene and frame identity shall remain traceable where applicable.
- Object identity shall remain traceable across associated processing stages.
- Coordinate-frame identifiers shall accompany spatial quantities.
- Measurement units shall remain explicit.
- Invalid or unavailable upstream data shall propagate as explicit invalid or unavailable downstream state when required.
- Error handling shall not silently substitute fabricated spatial values.
- Configuration that materially affects results shall be identifiable.
- Synthetic prediction data and authoritative ground truth shall remain logically separated until evaluation.
- Controller-ready output shall remain independent of robotics-control implementation details.

## 8. Module and Package Organization

The implementation shall use a modular Python package structure that reflects the major architectural responsibilities defined in Section 6.

The organization described here is an architectural target rather than a requirement to create every module immediately.

Implementation shall introduce packages and modules only when their corresponding responsibilities are implemented.

### 8.1 Proposed Source Package

The primary implementation should reside under:

```text
src/
└── smarttruck/
```

The `smarttruck` package represents the software boundary of the perception MVP.

### 8.2 Proposed Package Responsibilities

A target package organization is:

```text
src/
└── smarttruck/
    ├── synthetic/
    ├── detection/
    ├── depth/
    ├── geometry/
    ├── transforms/
    ├── distance/
    ├── selection/
    ├── output/
    ├── evaluation/
    ├── visualization/
    ├── config/
    └── common/
```

The intended responsibilities are:

| Package | Primary Responsibility |
| --- | --- |
| `synthetic` | Blender-oriented synthetic-data and metadata generation support |
| `detection` | Object detection, instance segmentation, confidence, and visibility results |
| `depth` | Instance-mask depth association, depth validation, and representative range |
| `geometry` | Camera-frame back-projection and representative XYZ reconstruction |
| `transforms` | Coordinate-frame transformations and transformation validation |
| `distance` | Camera-relative and arm-relative distance calculations |
| `selection` | Perception-valid candidate filtering and target selection |
| `output` | Controller-ready structured output and output-schema handling |
| `evaluation` | Prediction-to-ground-truth comparison and evaluation records |
| `visualization` | Human-reviewable overlays and diagnostic visualizations |
| `config` | Configuration loading, validation, and documented configuration structures |
| `common` | Shared data structures or utilities that have genuine cross-cutting use |

### 8.3 Package-Design Rules

The package structure shall follow these rules:

- A package shall have one clear primary responsibility.
- Processing stages shall communicate through explicit data contracts rather than undocumented shared state.
- Coordinate-frame and measurement-unit semantics shall remain visible at module boundaries.
- Invalid and unavailable state shall be represented explicitly rather than encoded through ambiguous sentinel values where practical.
- Configuration access shall not be scattered unpredictably across processing logic.
- Visualization shall not become a dependency required for core perception calculations.
- Evaluation code shall not inject ground-truth answer values into the prediction path.
- Controller-output code shall not import or depend on robotic motion-planning, grasp-control, or actuator implementations.
- Shared utilities shall be placed in `common` only when they are genuinely reused; `common` shall not become a miscellaneous dumping ground.

### 8.4 Dependency Direction

Dependencies should generally follow the perception data flow rather than form circular relationships.

A conceptual dependency direction is:

```text
input/configuration
        ↓
detection
        ↓
depth
        ↓
geometry
        ↓
transforms
        ↓
distance
        ↓
selection
        ↓
output
```

Evaluation and visualization may consume outputs from multiple stages without becoming required upstream dependencies.

Synthetic-data generation supplies controlled inputs and ground truth but shall remain logically separable from the runtime perception pipeline.

### 8.5 Shared Data Structures

Shared architectural data structures may eventually represent concepts such as:

- Scene or frame identity
- Detection results
- Instance-mask references
- Depth-validity results
- Representative range
- Camera-frame position
- Arm-base-frame position
- Coordinate transformation metadata
- Distance measurements
- Validity and uncertainty state
- Target-selection state
- Controller-ready object records

Their exact fields, types, required values, optional values, and error semantics shall be defined in `interface_contracts.md` rather than duplicated here.

### 8.6 Implementation Boundary

This section defines package responsibilities only.

Phase 3 shall not create production perception implementations merely to satisfy this architecture structure.

Actual directories and modules shall be introduced during the appropriate implementation phase when supported by approved architecture, interfaces, requirements, and verification plans.

## 9. Configuration Architecture

Configuration shall be treated as an explicit cross-cutting input to the SmartTruck MVP rather than being embedded throughout processing logic.

### 9.1 Configuration Responsibilities

Configuration may define values such as:

- Dataset and asset paths
- Output paths
- Model or detector references
- Detection-confidence thresholds
- Depth-validity parameters
- Camera calibration references
- Coordinate-frame identifiers
- Measurement units
- Camera-to-arm transformation references
- Local workspace parameters
- Target-selection parameters
- Blender scene-generation settings
- Lighting configuration
- Random seeds
- Evaluation dataset identifiers
- Evaluation tolerances and reporting settings

### 9.2 Separation From Processing Logic

Values that materially affect system behavior should be loaded through documented configuration or defined constants rather than duplicated as unexplained literals within processing modules.

Processing components shall receive the configuration values they require through explicit interfaces or configuration objects where practical.

### 9.3 Configuration Validation

Configuration required by a processing stage shall be validated before dependent calculations are treated as valid.

Validation may include:

- Required-field presence
- Supported value ranges
- Valid paths or identifiers
- Supported measurement units
- Known coordinate-frame names
- Compatible camera references
- Valid threshold ranges
- Required transformation metadata

Invalid configuration shall produce an explicit error or invalid system state rather than silently falling back to misleading values.

### 9.4 Reproducibility

Configuration that materially affects synthetic generation, perception behavior, or evaluation results shall be identifiable in corresponding experiment or evaluation records.

For controlled synthetic experiments, reproducibility information should include applicable:

- Scene configuration
- Random seed
- Camera configuration
- Lighting configuration
- Model configuration
- Processing thresholds
- Target-selection parameters
- Evaluation configuration

### 9.5 Configuration Scope

Phase 3 defines the configuration responsibilities and boundaries.

The exact serialization format, configuration classes, file hierarchy, and command-line override mechanism shall be selected during implementation only when justified by the approved architecture and requirements.

The MVP shall prefer the simplest configuration mechanism that preserves clarity, reproducibility, and reviewability.

## 10. Error, Validity, and Uncertainty Propagation

Validity, uncertainty, and failure information shall be treated as first-class data throughout the SmartTruck perception architecture.

A downstream stage shall not silently reinterpret invalid or unavailable upstream information as a valid measurement.

### 10.1 Architectural State Categories

Processing results may distinguish states such as:

- Valid
- Uncertain
- Invalid
- Unavailable
- Not applicable
- Processing failure

The exact representation of these states shall be defined in `interface_contracts.md`.

### 10.2 Detection-Level State

Detection processing may identify conditions such as:

- Confidence below the configured threshold
- Missing or invalid instance mask
- Partial visibility
- Occlusion
- Unsupported object class
- No detected objects

A detection that does not satisfy required perception-validity criteria shall not proceed as though it were a fully valid spatial target.

### 10.3 Depth-Level State

Depth association shall preserve conditions such as:

- Missing depth data
- Invalid depth values
- Insufficient valid depth inside an instance mask
- Unavailable representative range

If representative range cannot be established reliably, dependent XYZ reconstruction shall remain invalid or unavailable.

### 10.4 Spatial-Reconstruction State

Camera-frame XYZ shall be treated as invalid or unavailable when required inputs such as:

- Representative range
- Camera intrinsics
- Coordinate-frame metadata
- Required image-space measurements

are missing or invalid.

The architecture shall not fabricate coordinates to preserve downstream pipeline continuity.

### 10.5 Transformation State

Arm-base-frame XYZ shall depend on:

- Valid camera-frame XYZ
- Valid source-frame identification
- Valid destination-frame identification
- Valid camera-to-arm transformation metadata

Transformation failure shall remain explicit and shall prevent dependent arm-relative calculations from being represented as valid.

### 10.6 Distance State

Distance calculations shall be valid only when their required spatial inputs are valid.

Unavailable or invalid coordinates shall produce corresponding unavailable or invalid distance state rather than a numeric substitute that could be mistaken for a measurement.

### 10.7 Target-Selection State

An object shall be eligible for perception-level target selection only when it satisfies the documented required perception-validity criteria.

Objects with required invalid spatial information shall remain excluded from target selection.

This exclusion represents perception validity only and shall not be interpreted as a robotic reachability result.

### 10.8 Controller-Output State

Controller-ready output shall preserve applicable:

- Confidence state
- Visibility or occlusion state
- Depth validity
- Spatial validity
- Transformation validity
- Distance availability
- Target-candidate status
- Selected-target status
- Error information
- Unavailable-value representation

Missing or invalid values shall be represented explicitly according to the controller-output contract.

### 10.9 Evaluation State

Evaluation shall distinguish:

- Valid evaluated samples
- Failed predictions
- Invalid predictions
- Excluded samples
- Unavailable measurements

Evaluation metrics shall identify the population of valid samples on which applicable quantitative results were calculated.

Invalid or failed cases shall not be silently removed in a way that overstates system performance.

### 10.10 Propagation Rule

The general propagation rule is:

**A downstream result may be valid only when all inputs required for that result are valid.**

A downstream subsystem may continue processing unaffected objects or measurements when practical, but it shall preserve explicit failure or invalid-state information for affected data.

Detailed status fields, error structures, and unavailable-value representations shall be defined in `interface_contracts.md`.

## 11. Perception-to-Controller Boundary

The controller-ready output interface is the terminal boundary of the SmartTruck perception MVP.

The perception subsystem is responsible for producing structured, validated spatial information.

It is not responsible for converting that information into physical robot motion.

### 11.1 Perception Responsibilities

The perception subsystem may provide, when applicable:

- Object identity
- Object class
- Detection confidence
- Instance-mask reference or representation
- Visibility or occlusion state
- Representative object range
- Camera-frame XYZ position
- Arm-base-frame XYZ position
- Coordinate-frame identifiers
- Measurement units
- Camera-to-object distance
- Arm-to-object distance
- Validity and uncertainty state
- Perception-level target-candidate status
- Perception-level selected-target status
- Error or unavailable-value information

### 11.2 Simulated Controller Responsibilities

The simulated controller may consume the perception output for demonstration of downstream information flow.

The simulated controller may:

- Receive controller-ready structured output
- Inspect valid object records
- Observe perception-level target selection
- Demonstrate how a future control subsystem could consume spatial information

The simulated controller shall not be treated as evidence of physical robotic execution.

### 11.3 Explicitly Excluded Responsibilities

The perception subsystem shall not determine or perform:

- Robotic reachability
- Inverse kinematics
- Collision checking or collision avoidance
- Motion planning
- Trajectory generation
- Grasp feasibility
- Grasp execution
- Actuator commands
- Safety-rated stopping or motion control

These responsibilities belong to a future robotics-control layer outside the current MVP.

### 11.4 Target-Selection Meaning

A perception-level selected target means only that an object satisfies the documented perception-validity and target-selection criteria.

It shall not mean that the object is:

- Physically reachable
- Graspable
- Collision-free
- Kinematically feasible
- Safe to manipulate
- Ready for actuator execution

Any future robotics-control subsystem shall independently determine those properties.

### 11.5 Interface Independence

The controller-ready interface shall expose perception information without requiring knowledge of a specific:

- Robot model
- Inverse-kinematics solver
- Motion planner
- Grasp planner
- Actuator protocol
- Safety-control implementation

This separation allows the perception subsystem to be implemented, tested, evaluated, and demonstrated independently of later robot-control development.

### 11.6 Boundary Verification

The Phase 3 architecture shall be considered consistent with this boundary only if:

- Controller-ready output terminates at a documented software or simulation interface.
- No perception component directly issues physical actuator commands.
- No perception output claims robotic reachability or grasp feasibility.
- Robotics-control dependencies are absent from the required perception-processing path.
- Future-control integration information remains descriptive rather than implemented as hidden robot-control behavior.

Detailed controller-output fields and validity semantics shall be defined in `interface_contracts.md`.

## 12. Evaluation Architecture

Evaluation is a separate architectural concern that consumes perception results and authoritative reference data without altering the prediction path.

The primary quantitative evaluation source for the SmartTruck MVP is controlled Blender-generated ground truth.

### 12.1 Evaluation Inputs

The evaluation subsystem may consume:

- Predicted detections
- Predicted instance masks
- Predicted representative range
- Predicted camera-frame XYZ
- Predicted arm-base-frame XYZ
- Predicted spatial distances
- Predicted validity states
- Predicted target-selection state
- Blender ground-truth object identity and class
- Blender ground-truth instance masks
- Blender ground-truth spatial positions
- Known object dimensions when relevant
- Camera calibration metadata
- Camera and arm-base pose metadata
- Scene and frame identifiers
- Evaluation configuration

Prediction records and ground-truth records shall preserve sufficient identifiers for controlled association.

### 12.2 Evaluation Responsibilities

The evaluation subsystem is responsible for applicable:

- Detection-performance evaluation
- Instance-segmentation evaluation
- Representative-range error calculation
- Camera-frame XYZ error calculation
- Arm-base-frame XYZ error calculation
- Spatial-distance error calculation
- Validity and failure accounting
- Target-selection behavior review
- Evaluation-configuration preservation
- Generation of reviewable result records

Evaluation shall use only metrics that correspond to implemented and verifiable system capabilities.

### 12.3 Prediction and Ground-Truth Separation

Ground-truth values used to evaluate predictions shall remain outside the normal prediction path.

The perception pipeline shall not use authoritative object positions, dimensions, or other answer values merely to improve reported evaluation performance.

Any synthetic metadata intentionally used as an input to the perception pipeline shall be clearly identified as an input rather than treated as hidden ground truth.

### 12.4 Coordinate and Unit Consistency

Before spatial predictions and ground truth are compared, the evaluation subsystem shall verify that:

- Coordinate frames are known.
- Measurement units are known.
- Required transformations are defined.
- Compared quantities represent equivalent spatial meanings.

Coordinate conversion or transformation used during evaluation shall be explicit and reviewable.

### 12.5 Failure Accounting

Evaluation shall preserve failed, invalid, unavailable, and excluded cases.

Reports shall distinguish between:

- Total eligible samples
- Successfully evaluated samples
- Invalid predictions
- Missing predictions
- Unavailable measurements
- Explicitly excluded samples

Where exclusions are necessary, the reason shall be documented.

Quantitative metrics shall not silently omit failure cases in a way that misrepresents system performance.

### 12.6 Synthetic Quantitative Evaluation

Controlled Blender scenes may support quantitative evaluation because the simulation can provide authoritative ground-truth information.

Applicable quantitative evidence may include:

- Detection precision and recall
- Segmentation metrics
- Representative-range error
- Per-axis XYZ error
- Euclidean position error
- Coordinate-transformation error
- Distance error
- Validity or failure rates

Exact metrics, tolerances, and acceptance criteria shall be governed by approved requirements and the corresponding verification plan.

### 12.7 Real or Recorded Data Evaluation

Real or recorded RGB-D data may support:

- Qualitative inspection
- Demonstration evidence
- Failure-case analysis
- Generalization observations
- Runtime or interface measurements

These observations shall not be represented as ground-truth spatial-accuracy results unless an independent and documented reference method establishes the required ground truth.

### 12.8 Reproducibility and Evidence

Evaluation results shall preserve sufficient information to identify applicable:

- Dataset or scene set
- Scene and frame identifiers
- Software or model version
- Configuration
- Random seed when relevant
- Camera configuration
- Transformation configuration
- Evaluation settings
- Generated metrics
- Failure counts

Evaluation evidence shall be stored or referenced in a form suitable for later requirement-to-verification traceability.

### 12.9 Evaluation Independence

Evaluation and visualization code may consume intermediate or final perception outputs but shall not become required dependencies of the primary perception pipeline.

The architecture shall allow the same perception result to be:

- Sent to controller-ready output
- Visualized for review
- Compared against synthetic ground truth

without changing the authoritative prediction itself.

## 13. Related Phase 3 Interface Documents

This system-architecture document defines the high-level structure of the SmartTruck MVP.

Detailed architecture information that would make this document unnecessarily large shall be maintained in separate Phase 3 artifacts.

### 13.1 Interface Contracts

`interface_contracts.md` shall define the detailed software and data interfaces between major architectural responsibilities.

It shall define, as applicable:

- Interface purpose
- Producer and consumer
- Required inputs
- Produced outputs
- Data structures
- Data types
- Required and optional fields
- Coordinate-frame semantics
- Measurement-unit semantics
- Validity and uncertainty representation
- Error and unavailable-value behavior
- Synthetic ground-truth interfaces
- Controller-ready output structure
- Evaluation interfaces

The interface document shall refine, but not contradict, the subsystem boundaries defined here.

### 13.2 Coordinate Systems

`coordinate_systems.md` shall define the spatial conventions used by the MVP.

It shall define, as applicable:

- Camera coordinate frame
- Arm-base coordinate frame
- Frame identifiers
- Axis conventions
- Handedness
- Measurement units
- Camera intrinsics
- Camera-to-arm-base transformation relationship
- Transformation direction
- Transformation representation
- Spatial metadata requirements
- Frame and unit traceability
- Ground-truth coordinate conventions

Spatial interfaces shall reference these conventions rather than silently introducing alternative frame definitions.

### 13.3 Architecture Traceability

`architecture_traceability.md` shall map approved Phase 2 requirements and decisions to Phase 3 architectural components, interfaces, and verification methods.

It shall support traceability such as:

```text
requirement or decision
        ↓
architectural component or interface
        ↓
planned verification method
        ↓
later implementation or evaluation evidence
```

The traceability document shall identify architecture-driving requirements without duplicating the complete Phase 2 requirements baseline.

### 13.4 Phase Gate

`phase_gate.md` shall be created near the completion of Phase 3.

It shall record whether the Phase 3 architecture baseline is sufficiently:

- Complete
- Internally consistent
- Traceable to approved requirements
- Consistent with approved decisions
- Explicit about coordinate frames and units
- Explicit about subsystem and interface boundaries
- Explicit about validity and failure propagation
- Consistent with the perception-to-controller MVP boundary
- Ready to authorize the next Engineering OS phase

### 13.5 Public Architecture Documentation

The Engineering OS artifacts under `docs/engineering_os/phase_03_architecture/` are the authoritative Phase 3 design records.

Reviewer-facing or portfolio-facing architecture material may later be derived into `docs/architecture/` after the design baseline stabilizes.

Public documentation shall summarize approved architecture rather than become a competing architectural source of truth.

## 14. Architecture Verification

Because this document defines architecture rather than executable behavior, verification is performed primarily through structured inspection, traceability, consistency checks, and later interface-level evidence.

Architecture verification shall confirm that the design is sufficiently complete and internally consistent before implementation is authorized.

### 14.1 Verification Objectives

The architecture shall be reviewed to confirm that:

- Major MVP responsibilities are assigned to explicit subsystem boundaries.
- The end-to-end perception data flow is defined.
- Required input, output, configuration, evaluation, and diagnostic concerns are represented.
- Spatial quantities retain explicit coordinate-frame and unit semantics.
- Invalid, unavailable, uncertain, and failed states can propagate without fabricated values.
- Controller-ready output remains separate from physical robot-control responsibilities.
- Synthetic ground truth remains separated from the prediction path.
- Evaluation can compare predictions with authoritative Blender ground truth.
- Proposed package boundaries reflect architectural responsibilities without forcing unnecessary implementation complexity.
- Phase 2 requirements and approved decisions can be traced to corresponding Phase 3 architecture elements.

### 14.2 Verification Methods

Applicable verification methods include:

| Method | Purpose |
| --- | --- |
| Document inspection | Confirm required architecture topics are explicitly defined |
| Requirement traceability | Confirm approved requirements map to architecture elements |
| Decision consistency review | Confirm architecture does not contradict approved decisions |
| Interface consistency review | Confirm subsystem boundaries can be expressed through explicit interfaces |
| Coordinate-system review | Confirm frames, units, and transformation relationships are explicit |
| Data-flow walkthrough | Confirm required information can propagate from scene input to controller-ready output |
| Failure-path walkthrough | Confirm invalid or unavailable upstream data does not become fabricated valid output |
| Evaluation-path walkthrough | Confirm predictions and ground truth remain separated until evaluation |
| Scope-boundary review | Confirm excluded robotics-control responsibilities have not entered the MVP implementation boundary |

### 14.3 Required Phase 3 Evidence

Before the Phase 3 gate can be approved, the architecture baseline shall include at minimum:

- Completed `system_architecture.md`
- Completed `interface_contracts.md`
- Completed `coordinate_systems.md`
- Completed `architecture_traceability.md`
- Architecture-level verification results
- Recorded resolution of material inconsistencies
- Completed Phase 3 self-check
- Completed `phase_gate.md`

### 14.4 Requirement and Decision Traceability

Detailed requirement-to-component mapping shall be maintained in `architecture_traceability.md`.

The traceability review shall confirm that architecture-driving requirements and governing decisions are:

- Represented by at least one appropriate architecture element
- Not contradicted by another architecture element
- Associated with an appropriate planned verification method
- Preserved for later linkage to implementation, test, evaluation, inspection, or demonstration evidence

### 14.5 Architecture Consistency Checks

Before this artifact is committed as complete, checks shall include:

- Review for unresolved `TODO`, `TBD`, or placeholder content
- Review for contradictory subsystem responsibilities
- Review for hidden physical-actuation or robot-control scope
- Review for ambiguous coordinate-frame or measurement-unit statements
- Review for unsupported performance or safety claims
- Review for accidental dependence of prediction logic on Blender answer data
- Review for accidental dependence of core perception logic on evaluation or visualization
- Review for employer-specific or proprietary public-facing content
- Git diff inspection
- `git diff --check`

### 14.6 Verification Boundary

Passing architecture verification does not demonstrate that the perception system works.

It demonstrates only that the Phase 3 design is sufficiently defined, traceable, internally consistent, and bounded to support controlled implementation and later verification.

Implementation, test, runtime, accuracy, and evaluation evidence shall be produced in later Engineering OS phases.

## 15. Phase 3 Architecture Status

### 15.1 System Architecture Artifact

The SmartTruck MVP system architecture defined in this document is structurally complete for the current Phase 3 design baseline.

This artifact establishes:

- MVP subsystem boundaries
- Major subsystem responsibilities
- End-to-end perception data flow
- Proposed module and package organization
- Configuration architecture
- Error, validity, and uncertainty propagation
- Perception-to-controller boundary
- Evaluation architecture
- Relationships to the remaining Phase 3 artifacts
- Architecture-level verification expectations

The document remains a Phase 3 design artifact and does not authorize implementation by itself.

### 15.2 Phase 3 Overall Status

Phase 3 remains **in progress**.

The following architecture artifacts must still be completed and verified:

- `interface_contracts.md`
- `coordinate_systems.md`
- `architecture_traceability.md`
- `phase_gate.md`

The Phase 3 gate shall not be approved until these artifacts and the required architecture-level consistency and traceability checks are complete.

### 15.3 Implementation Authorization

No production perception implementation is authorized solely by completion of this document.

Implementation shall begin only through the Engineering OS phase authorized by the approved Phase 3 gate.

Until then, this document serves as the architectural basis for completing the remaining Phase 3 interface, coordinate-system, and traceability work.
