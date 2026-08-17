# SmartTruck Interface Contracts

## Document Control

| Field | Value |
| --- | --- |
| Project | SmartTruck Unloading System |
| Phase | Phase 3 — System Architecture and Interface Design |
| Document | Interface Contracts |
| Version | 0.1 |
| Status | Draft |
| Date | 2026-08-12 |
| Owner | Tewodros Asrat |

## 1. Purpose

This document defines the software and data-interface contracts that connect the major SmartTruck MVP architectural responsibilities established in `system_architecture.md`.

The purpose of these contracts is to make information exchanged between subsystems explicit, reviewable, and implementation-ready before perception code is developed.

The interface definitions shall specify, where applicable:

- Interface purpose
- Producer and consumer
- Required inputs
- Produced outputs
- Data structures and data types
- Required and optional fields
- Coordinate-frame identifiers
- Measurement units
- Validity and uncertainty state
- Error and unavailable-value behavior
- Object and frame traceability
- Synthetic ground-truth separation
- Controller-ready output semantics
- Evaluation-data relationships

These contracts define architectural expectations rather than executable implementation.

Exact Python classes, function signatures, serialization libraries, and runtime transport mechanisms may be selected during implementation provided they preserve the approved interface semantics defined here.

## 2. Interface Design Scope

This document defines the architectural contracts for information exchanged between SmartTruck MVP subsystems.

### 2.1 In-Scope Interfaces

The Phase 3 interface design includes contracts for:

- Synchronized scene inputs
- RGB and depth observations
- Camera calibration metadata
- Scene and frame identifiers
- Object detection and instance segmentation
- Mask-associated depth measurements
- Representative object range
- Camera-frame XYZ positions
- Camera-to-arm-base coordinate transformations
- Arm-base-frame XYZ positions
- Camera-relative and arm-relative distances
- Perception-valid target-candidate state
- Perception-level selected-target state
- Controller-ready structured output
- Blender synthetic ground-truth records
- Evaluation inputs and outputs
- Visualization and diagnostic observations
- Configuration values required by interfaces
- Validity, uncertainty, error, and unavailable-value propagation

### 2.2 Interface Design Boundary

The contracts defined here describe what information crosses subsystem boundaries and what that information means.

They do not require a particular:

- Python class hierarchy
- Function signature
- Serialization library
- Message broker
- Network protocol
- Database
- Process architecture
- Service architecture

Implementation may choose appropriate mechanisms later provided the documented semantics remain preserved.

### 2.3 Perception Boundary

The interface design terminates at controller-ready perception output.

The interfaces may expose spatial and validity information useful to a future robotics-control subsystem, but they shall not encode perception results as proof of:

- Robotic reachability
- Inverse-kinematics feasibility
- Collision-free access
- Motion-plan feasibility
- Grasp feasibility
- Safe actuator execution

Those properties remain outside the current MVP perception boundary.

### 2.4 Synthetic Ground-Truth Boundary

Blender may provide authoritative synthetic ground-truth metadata for evaluation.

Ground-truth answer values shall remain distinguishable from perception inputs and predictions.

Interfaces shall preserve the separation between:

- Data intentionally supplied to the perception pipeline
- Predicted perception outputs
- Authoritative ground-truth values used for evaluation

### 2.5 Spatial Meaning Boundary

Interfaces shall distinguish measurable perception quantities from quantities that are not reconstructed by the MVP.

In particular:

- Representative object range means camera-to-visible-object range.
- Camera-frame XYZ and arm-base-frame XYZ are distinct quantities.
- Complete hidden-surface reconstruction is not required.
- Complete physical object dimensions are not implied by visible geometry.
- Target selection does not imply physical reachability or graspability.

### 2.6 Phase Boundary

Phase 3 defines interface contracts only.

No production perception pipeline, controller implementation, robotic-control logic, or physical actuation shall be implemented as part of this interface-design artifact.

## 3. Governing Requirements and Decisions

The interface contracts defined in this document are derived from the approved Phase 2 requirements baseline and governing engineering decisions.

All approved Phase 2 requirements remain applicable. The requirements and decisions listed below are particularly architecture-driving for interface design.

### 3.1 Primary Interface-Driving Functional Requirements

- `FR-TRANS-01` — Transform Camera-Frame Position Into the Arm-Base Frame
- `FR-TRANS-02` — Validate Transformation Data
- `FR-TRANS-03` — Preserve Coordinate-Frame Traceability
- `FR-TRANS-04` — Report Transformation Failure
- `FR-OUTPUT-03` — Include Object Spatial Records
- `FR-OUTPUT-04` — Include Measurement Units and Coordinate Frames

These requirements establish that spatial interfaces shall preserve distinct camera-frame and arm-base-frame values, validate transformation information, maintain transformation traceability, and expose controller-ready object records with explicit spatial meaning.

### 3.2 Primary Interface-Driving Non-Functional Requirements

- `NFR-MOD-02` — Define Clear Module Interfaces
- `NFR-QUAL-02` — Use Explicit Coordinate Frames and Units
- `NFR-INT-01` — Validate the Controller-Ready Output Schema
- `NFR-INT-02` — Keep the Perception Interface Independent of Robot-Control Implementation

Together, these requirements establish that major interfaces shall define:

- Expected inputs
- Produced outputs
- Data types
- Required and optional fields
- Coordinate frames
- Measurement units
- Validity information
- Error and invalid-data behavior
- Unavailable-value behavior
- Controller-relevant spatial information

They also require the perception interface to remain independent of inverse kinematics, motion planning, grasp control, actuator control, and other robotics-control implementation details.

### 3.3 Governing Engineering Decisions

The following approved decisions directly govern this interface design:

- `DEC-005` — Use instance segmentation masks for object-depth association
- `DEC-006` — Distinguish object range from full physical package dimensions
- `DEC-008` — Make camera-to-arm coordinate transformation explicit
- `DEC-009` — Keep robotic reachability outside the perception subsystem
- `DEC-013` — Use Blender as both simulation environment and ground-truth source
- `DEC-015` — Define Phase 3 as System Architecture and Interface Design

These decisions require the interfaces to preserve the following distinctions:

- Instance masks are the required object boundary for depth association.
- Representative range describes camera-to-visible-object range rather than complete physical dimensions.
- Camera-frame XYZ and arm-base-frame XYZ are separate spatial quantities.
- Transformation metadata and frame traceability are explicit.
- Robotic reachability is not a perception output.
- Blender ground truth is authoritative for controlled synthetic evaluation but remains logically separated from prediction data.
- Phase 3 defines interfaces and architecture without implementing the perception pipeline.

### 3.4 Conflict Resolution

If an interface definition conflicts with an approved requirement, engineering decision, or the approved Phase 3 system architecture, the conflict shall be resolved through the Engineering OS before implementation proceeds.

Interface convenience shall not override approved spatial semantics, validity behavior, evaluation integrity, or MVP scope boundaries.

## 4. Interface Design Principles

The SmartTruck MVP interfaces shall follow the principles below.

### 4.1 Make Interface Meaning Explicit

Every major interface shall make clear:

- What information is being exchanged
- Which subsystem produces it
- Which subsystem consumes it
- What each field means
- Which fields are required or optional
- What conditions make the data valid, invalid, unavailable, or uncertain

Interfaces shall minimize hidden assumptions between processing stages.

### 4.2 Preserve Object and Frame Traceability

Where applicable, data shall preserve identifiers sufficient to associate:

- Scene
- Frame
- Detected object
- Predicted object record
- Ground-truth object record
- Transformation record
- Evaluation record

Traceability shall not rely solely on implicit processing order.

### 4.3 Preserve Coordinate-Frame Semantics

Spatial values shall identify the coordinate frame in which they are expressed.

Camera-frame values and arm-base-frame values shall remain distinguishable.

A spatial value shall not change coordinate meaning without an explicit transformation step.

### 4.4 Preserve Measurement Units

Spatial interfaces shall define their measurement units explicitly.

Unit conversions shall be intentional and identifiable.

Interfaces shall not depend on undocumented assumptions such as treating numeric values as meters, millimeters, or pixels without declaring the unit.

### 4.5 Preserve Validity and Failure State

Invalid, unavailable, uncertain, or failed results shall remain distinguishable from valid measurements.

Interfaces shall not substitute fabricated numeric values merely to satisfy a field shape or maintain pipeline continuity.

Dependent downstream values shall not be represented as valid when required upstream inputs are invalid.

### 4.6 Keep Prediction and Ground Truth Separate

Authoritative Blender ground-truth values shall remain logically separated from perception predictions.

Ground truth may be consumed by evaluation interfaces but shall not enter the prediction path as hidden answer data.

### 4.7 Distinguish Range From Physical Dimensions

Representative object range shall mean camera-to-visible-object range.

Interfaces shall not use representative range fields in a way that implies complete object length, width, depth, hidden geometry, or full 3D reconstruction.

### 4.8 Use Instance Masks for Depth Association

Spatial depth association shall use the detected object's instance segmentation mask as the required object region.

Bounding boxes may be exposed for visualization, debugging, or auxiliary output, but they shall not replace the mask as the authoritative depth-association boundary.

### 4.9 Keep Perception Independent of Robot Control

Perception interfaces may provide controller-relevant spatial and validity information.

They shall not encode:

- Reachability
- Inverse-kinematics feasibility
- Collision-free motion
- Grasp feasibility
- Actuator execution
- Safety-rated control state

unless such properties are later produced by a separately defined robotics-control subsystem.

### 4.10 Prefer Stable Semantic Contracts

The architecture shall prioritize stable field meaning over premature implementation detail.

Implementation may change internal classes, libraries, function boundaries, or serialization mechanisms as long as the approved external semantics remain preserved.

### 4.11 Avoid Unnecessary Interface Complexity

Interfaces shall contain the information required to satisfy approved requirements and support verification.

Fields, abstractions, or metadata shall not be added merely for architectural appearance or speculative future use.

## 5. Shared Interface Conventions

The conventions in this section apply across SmartTruck MVP interfaces unless a later interface explicitly defines a more specific rule.

### 5.1 Interface Record Identity

Records shall preserve identifiers needed to associate related data across processing stages.

Applicable identifiers may include:

- `scene_id` — identifies one synthetic or recorded scene
- `frame_id` — identifies one synchronized observation within a scene
- `object_id` — identifies an object when a persistent source identity exists
- `detection_id` — identifies one perception detection within a frame
- `transform_id` — identifies transformation metadata used for coordinate conversion
- `evaluation_id` — identifies an evaluation run or result set

Identifiers shall be treated as semantic identifiers rather than inferred from array position or processing order.

The exact identifier format may be selected during implementation.

### 5.2 Required and Optional Data

Each detailed interface shall distinguish required information from optional information.

A required field is information that must be present for the receiving interface to interpret or perform the corresponding operation.

An optional field may be omitted when:

- The information is not produced by that processing stage
- The quantity is not applicable
- The quantity is unavailable and the interface contract explicitly permits omission

Optional shall not mean that required validity information may be silently discarded.

### 5.3 Data-Type Convention

Phase 3 defines semantic data types without prescribing a particular Python implementation.

Interface fields may use semantic types such as:

- String identifier
- Integer count or index
- Boolean state
- Floating-point measurement
- Enumerated status
- Three-dimensional vector
- Matrix or rigid transformation
- Image or image reference
- Instance mask or mask reference
- Structured record
- Collection of structured records

Implementation-specific types shall preserve these meanings.

### 5.4 Spatial-Value Convention

A spatial value shall be interpretable only when its associated spatial semantics are known.

Applicable spatial metadata shall identify:

- Coordinate frame
- Measurement unit
- Spatial quantity meaning
- Validity state

For transformed values, applicable metadata shall also preserve:

- Source frame
- Destination frame
- Transformation identifier or representation

The detailed axis and transformation conventions shall be defined in `coordinate_systems.md`.

### 5.5 Measurement-Unit Convention

Measurement units shall be explicit wherever a numeric value represents a physical or image-space quantity.

Applicable units may include:

- Pixel units for image-space locations
- Length units for range, XYZ position, and physical distance
- Angular units when orientation is represented

A receiving subsystem shall not infer units from field names alone when ambiguity could affect interpretation.

Any unit conversion shall be explicit.

### 5.6 Validity Convention

Interfaces shall carry enough information to distinguish the usability of produced values.

The common semantic states are:

- `valid` — the value satisfies required conditions for its defined use
- `uncertain` — a value exists but has documented uncertainty or degraded confidence
- `invalid` — processing determined that the value shall not be used as valid
- `unavailable` — the value could not be produced or was not provided
- `not_applicable` — the field does not apply to the current record or operation
- `processing_failure` — processing failed before a usable result could be produced

Exact serialization of these states shall be defined during implementation or schema definition.

### 5.7 Unavailable Numeric Values

An unavailable or invalid physical measurement shall not be represented by a fabricated numeric substitute such as zero unless zero is itself the documented physical value.

Implementation may use mechanisms such as:

- `null`
- An optional value
- A dedicated status field
- A structured result containing value and validity

The selected mechanism shall preserve an unambiguous distinction between a valid numeric measurement and the absence of one.

### 5.8 Confidence Convention

Confidence values shall identify what they describe.

For example, detection confidence shall represent detector confidence and shall not be reused as:

- Depth validity
- Spatial accuracy
- Transformation validity
- Reachability confidence

Different forms of confidence or uncertainty shall remain distinguishable when more than one is represented.

### 5.9 Instance-Mask Convention

The instance mask associated with a detected object is the authoritative image-space region for object-depth association.

An interface may represent the mask as:

- An in-memory mask
- A serialized mask
- An encoded representation
- A reference to a stored mask artifact

The representation shall preserve association with the correct scene, frame, and detection or object record.

### 5.10 Range Convention

`representative_range` denotes the representative camera-to-visible-object range derived from valid depth measurements associated with the object's instance mask.

It shall not be interpreted as:

- Full physical object depth
- Complete object dimensions
- Hidden-surface distance
- Full 3D shape reconstruction

The exact representative-range calculation method shall be governed by the approved processing requirements and later implementation.

### 5.11 Coordinate-Position Convention

Camera-frame and arm-base-frame positions shall be represented as distinct quantities.

Conceptually:

- `position_camera` represents object XYZ in the camera coordinate frame.
- `position_arm_base` represents object XYZ in the mechanical-arm base coordinate frame.

A consumer shall not treat one as interchangeable with the other.

### 5.12 Error Convention

Errors that affect interface interpretation or downstream validity shall be explicit.

Applicable error information may include:

- Error category
- Error code
- Human-readable diagnostic message
- Affected field or processing stage
- Recoverability information when useful

Diagnostic detail shall support debugging without changing the authoritative validity state.

### 5.13 Collection Convention

When an interface contains multiple detected objects, each object shall have its own associated record.

Object-level fields shall remain associated with the correct object or detection identifier.

Parallel arrays whose association depends only on matching array indexes should be avoided when a structured per-object record provides clearer traceability.

### 5.14 Serialization Boundary

Controller-facing and persistent evaluation records shall use a documented machine-readable representation.

JSON is the approved controller-ready representation established by the Phase 2 requirements.

Internal subsystem interfaces are not required to serialize and deserialize JSON between every processing stage.

They may use native in-memory structures provided their semantics remain consistent with these contracts.

### 5.15 Schema Evolution

Material changes to externally consumed interface semantics shall be documented.

A material change includes changing:

- Field meaning
- Required or optional status
- Data type
- Coordinate-frame meaning
- Measurement unit
- Validity semantics
- Unavailable-value behavior

Implementation-only refactoring that preserves the approved semantic contract does not require redefining the architecture.

## 6. Scene Input Interface

The Scene Input Interface provides one synchronized observation and the metadata required to begin SmartTruck perception processing.

### 6.1 Producer and Consumers

**Producer:**

- Blender synthetic-data generation subsystem, or
- Compatible real or recorded RGB-D input source

**Primary consumers:**

- Object detection and instance-segmentation subsystem
- Depth-association subsystem
- Camera-frame spatial-reconstruction subsystem
- Coordinate-transformation subsystem where transformation metadata is supplied
- Visualization and diagnostic subsystem

Synthetic ground-truth answer values are not part of this prediction-input contract and are defined separately in Section 14.

### 6.2 Interface Purpose

The interface shall provide enough information to:

- Associate RGB and depth observations with the same scene and frame
- Identify the camera associated with the observation
- Interpret image dimensions and depth measurements
- Apply camera calibration during spatial reconstruction
- Identify coordinate-frame and unit conventions
- Locate applicable camera-to-arm transformation metadata
- Preserve reproducibility and traceability information where available
- Validate required inputs before downstream spatial calculations are treated as valid

### 6.3 Conceptual Scene Input Record

A scene input record shall contain or reference the following information as applicable:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `scene_id` | String identifier | Required | Identifies the source scene |
| `frame_id` | String identifier | Required | Identifies the synchronized frame |
| `rgb` | Image or image reference | Required | RGB observation used for detection and visualization |
| `depth` | Depth image or depth reference | Required for spatial processing | Depth observation synchronized with the RGB frame |
| `camera_id` | String identifier | Required | Identifies the camera associated with the frame |
| `camera_frame_id` | String identifier | Required for spatial processing | Identifies the camera coordinate frame |
| `camera_intrinsics` | Calibration record | Required for XYZ reconstruction | Provides camera intrinsic parameters needed for back-projection |
| `depth_unit` | Unit identifier | Required when depth is provided | Defines the physical unit represented by depth values |
| `image_width` | Integer | Required | Width of the synchronized image data |
| `image_height` | Integer | Required | Height of the synchronized image data |
| `transform_ref` | Transformation reference | Required for arm-base transformation | Identifies applicable camera-to-arm-base transformation metadata |
| `source_type` | Enumerated identifier | Required | Distinguishes synthetic, real, or recorded input |
| `timestamp` | Timestamp or sequence metadata | Optional | Supports synchronization or provenance when available |
| `configuration_ref` | Configuration reference | Optional | Identifies configuration materially affecting the observation or processing |
| `reproducibility_ref` | Reproducibility reference | Required for controlled synthetic generation when applicable | Identifies scene-generation configuration or seed information |

Exact implementation field names may differ if the same semantics remain explicit and traceable.

### 6.4 Synchronization Contract

RGB and depth data used together for spatial processing shall correspond to the same intended observation.

The interface shall preserve enough information to verify their association.

At minimum:

- RGB and depth shall share the same `scene_id`.
- RGB and depth shall share the same `frame_id`.
- The associated camera identity shall be known.
- Image dimensions shall be compatible with the documented depth-association method.

A synchronization or association failure shall invalidate dependent depth and spatial processing rather than silently combining unrelated observations.

### 6.5 Camera Calibration Contract

`camera_intrinsics` shall provide the calibration information required by the approved back-projection method.

The calibration record shall be associated with the correct camera and image geometry.

The interface shall allow validation of applicable:

- Camera identifier
- Image dimensions
- Intrinsic parameters
- Calibration validity or availability
- Calibration version or reference when needed for reproducibility

Detailed camera-model and axis conventions shall be defined in `coordinate_systems.md`.

### 6.6 Depth Input Contract

Depth data shall preserve:

- Association with the correct scene and frame
- Association with the correct camera
- Physical measurement unit
- Invalid or unavailable depth representation
- Image-space correspondence required for mask-based depth association

The depth interface shall not assume that every pixel contains a valid physical measurement.

Invalid depth samples shall remain distinguishable from valid range measurements.

### 6.7 Transformation Reference Contract

When arm-base-frame output is required, the scene input shall provide or reference the transformation metadata needed to relate the camera frame to the arm-base frame.

The interface shall preserve enough information to identify:

- Source frame
- Destination frame
- Transformation record or reference
- Transformation validity

The transformation itself is defined by the Coordinate-Transformation Interface in Section 10 and spatial conventions in `coordinate_systems.md`.

### 6.8 Synthetic Input Contract

For Blender-generated prediction inputs, the scene record may additionally preserve:

- Scene-generation configuration reference
- Random seed
- Lighting configuration reference
- Camera configuration reference
- Render or dataset version

These values support reproducibility.

Authoritative object positions, known object dimensions, ground-truth masks, and other evaluation answer values shall remain in the Synthetic Ground-Truth Interface unless they are explicitly documented as intentional perception inputs.

### 6.9 Real or Recorded Input Contract

Real or recorded RGB-D input shall use compatible scene, frame, camera, depth-unit, calibration, and validity semantics where those quantities are required by the perception pipeline.

Fields that exist only for controlled synthetic generation may be absent or marked not applicable.

The absence of synthetic-only metadata shall not cause real observations to be represented as synthetic ground truth.

### 6.10 Input Validation and Failure Behavior

Before dependent perception stages treat scene data as valid, the interface shall support validation of applicable:

- Required field presence
- RGB availability
- Depth availability
- Scene and frame association
- Camera identity
- Image dimensions
- Camera calibration
- Depth unit
- Camera coordinate-frame identity
- Transformation metadata when arm-base conversion is required

If required data is invalid or unavailable:

- The affected downstream result shall not be represented as valid.
- The failure state shall remain explicit.
- Unaffected processing may continue where permitted by its own contract.

For example, a valid RGB frame with unavailable depth may still support detection, while range and XYZ outputs remain unavailable.

## 7. Detection and Instance-Segmentation Interface

The Detection and Instance-Segmentation Interface represents visible objects identified in an RGB frame and provides the object-specific image region required for downstream depth association.

### 7.1 Producer and Consumers

**Producer:**

- Object detection and instance-segmentation subsystem

**Primary consumers:**

- Depth-association subsystem
- Perception-level target-selection subsystem
- Controller-ready output subsystem
- Visualization and diagnostic subsystem
- Evaluation subsystem

### 7.2 Interface Purpose

The interface shall provide enough information to:

- Identify each detected object within a scene and frame
- Preserve the predicted object class
- Preserve detection confidence
- Associate each detection with an instance segmentation mask
- Preserve applicable visibility or occlusion information
- Support object-level depth association
- Support later spatial and evaluation traceability
- Preserve optional auxiliary detection geometry without confusing it with the authoritative depth-association region

### 7.3 Conceptual Detection Record

Each detected object shall have one detection record containing or referencing the following information as applicable:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `scene_id` | String identifier | Required | Identifies the source scene |
| `frame_id` | String identifier | Required | Identifies the source frame |
| `detection_id` | String identifier | Required | Uniquely identifies the detection within the applicable scope |
| `object_id` | String identifier | Optional | Persistent object identity when known from the source or controlled synthetic association |
| `object_class` | Class identifier or label | Required | Predicted object category |
| `detection_confidence` | Floating-point confidence | Required | Confidence associated with the predicted detection or class |
| `instance_mask` | Instance mask or mask reference | Required for spatial processing | Object-specific image region used for depth association |
| `bounding_box` | Image-space geometry | Optional | Auxiliary detection geometry for visualization, debugging, or comparison |
| `visibility_state` | Enumerated status | Optional when available | Describes applicable visibility information |
| `occlusion_state` | Enumerated status | Optional when available | Describes applicable occlusion information |
| `detection_validity` | Validity state | Required | Indicates whether the detection satisfies applicable detection-level validity criteria |
| `error` | Error record | Optional | Describes detection-level failure or invalid-state information |

Exact implementation field names may differ if these semantics remain preserved.

### 7.4 Scene and Frame Association

Every detection record shall remain associated with the RGB frame from which it was produced.

At minimum:

- `scene_id` shall match the source scene.
- `frame_id` shall match the source RGB frame.
- `detection_id` shall identify the detection without relying solely on list position.

Detection records from different frames shall not be combined as though they originated from the same observation.

### 7.5 Instance-Mask Contract

The instance segmentation mask is the required object boundary for downstream depth association.

The mask shall:

- Correspond to the same scene and frame as the detection
- Correspond to the correct `detection_id`
- Use image geometry compatible with the associated depth data
- Preserve enough information for the depth subsystem to identify pixels belonging to the detected object
- Be explicitly invalid or unavailable when a usable instance mask cannot be produced

A bounding box shall not substitute for the instance mask as the authoritative spatial depth-association region.

### 7.6 Bounding-Box Contract

A bounding box may be retained as optional auxiliary information.

Permitted uses include:

- Visualization
- Debugging
- Detection inspection
- Model comparison
- Evaluation where a bounding-box metric is intentionally used

The presence of a valid bounding box does not make spatial depth processing valid when the required instance mask is invalid or unavailable.

### 7.7 Detection Confidence Contract

`detection_confidence` shall represent confidence associated with the detection or classification result.

It shall not be interpreted as:

- Depth validity
- Range accuracy
- XYZ-position accuracy
- Transformation validity
- Robotic reachability
- Grasp feasibility

If thresholding is applied, the applicable configured threshold shall be identifiable through configuration or evaluation records.

### 7.8 Visibility and Occlusion Contract

Visibility or occlusion information may be represented when available.

Such information shall describe observable or estimated perception state and shall not imply recovery of hidden object geometry.

If visibility or occlusion state affects downstream target eligibility, the interpretation and applicable criteria shall be explicit.

### 7.9 Detection Validity

A detection may be considered invalid for downstream spatial processing when applicable conditions include:

- Detection confidence below the configured acceptance criterion
- Missing or unusable instance mask
- Unsupported object class
- Inconsistent scene or frame association
- Invalid detection metadata
- Processing failure

A detection may remain useful for diagnostic or evaluation purposes even when it is invalid for downstream spatial processing.

### 7.10 Multiple-Object Contract

A frame may contain zero, one, or multiple detection records.

When multiple detections exist:

- Each shall have a distinct detection identity.
- Each shall preserve its own class, confidence, mask, and validity state.
- Downstream depth and spatial records shall remain associated with the correct detection.
- Failure of one detection shall not automatically invalidate unrelated detections.

A frame with no valid detections shall be represented explicitly rather than by fabricating an object record.

### 7.11 Synthetic Ground-Truth Separation

For synthetic scenes, predicted detection records shall remain distinct from Blender ground-truth object and mask records.

Ground-truth masks or object identities may be used later by evaluation to associate predictions with references.

They shall not replace predicted instance masks in the normal prediction path unless an experiment explicitly declares that ground-truth masks are being used as controlled inputs.

### 7.12 Failure Behavior

If detection or instance-segmentation processing fails:

- The affected detection or frame state shall be explicit.
- Missing instance masks shall prevent mask-dependent depth association from being represented as valid.
- Unaffected detections may continue through downstream processing where their own required data remains valid.
- Diagnostic information may be preserved without altering authoritative detection validity.

## 8. Depth-Association Interface

The Depth-Association Interface converts mask-associated depth samples for one detected object into validated depth information and one representative camera-to-visible-object range.

### 8.1 Producer and Consumers

**Producer:**

- Depth-association subsystem

**Primary inputs:**

- Synchronized depth data from the Scene Input Interface
- Detection record containing the object's instance segmentation mask
- Depth-validity configuration

**Primary consumers:**

- Camera-frame spatial-reconstruction subsystem
- Perception-level target-selection subsystem
- Controller-ready output subsystem
- Visualization and diagnostic subsystem
- Evaluation subsystem

### 8.2 Interface Purpose

The interface shall provide enough information to:

- Associate depth measurements with the correct detected object
- Use only the object's instance-mask region for primary depth association
- Reject invalid depth measurements
- Calculate one representative camera-to-visible-object range
- Report whether that range is valid for downstream spatial processing
- Preserve depth measurement units
- Report valid-depth coverage within the object region
- Preserve detection, scene, and frame traceability
- Prevent invalid depth information from becoming apparently valid XYZ data

### 8.3 Conceptual Depth-Association Record

Each processed detection shall have a depth-association record containing or referencing the following information as applicable:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `scene_id` | String identifier | Required | Identifies the source scene |
| `frame_id` | String identifier | Required | Identifies the source frame |
| `detection_id` | String identifier | Required | Associates depth results with the correct detection |
| `depth_unit` | Unit identifier | Required | Physical unit associated with depth and representative range |
| `representative_range` | Floating-point measurement | Required when valid | Representative camera-to-visible-object range |
| `range_validity` | Validity state | Required | Indicates whether representative range is valid for downstream XYZ reconstruction |
| `depth_coverage` | Floating-point proportion | Should | Proportion of mask-associated depth samples that are valid |
| `valid_depth_count` | Integer count | Optional | Number of valid depth samples used or available |
| `mask_sample_count` | Integer count | Optional | Number of depth-sample locations represented by the object mask |
| `depth_status` | Enumerated status | Required | Summarizes depth-association processing state |
| `error` | Error record | Optional | Describes invalid, unavailable, or failed depth processing |

Exact implementation field names may differ if the same semantics remain explicit.

### 8.4 Mask-Based Association Contract

Depth measurements used for object spatial processing shall be selected only from pixels belonging to the object's instance segmentation mask.

The depth subsystem shall preserve association with:

- The correct `scene_id`
- The correct `frame_id`
- The correct `detection_id`
- The corresponding synchronized depth observation

Depth values from the full bounding-box region shall not be used as the primary source for representative range or spatial reconstruction.

### 8.5 Invalid-Depth Rejection Contract

Depth samples shall be rejected when they are invalid according to approved processing rules.

Invalid conditions shall include applicable:

- Missing values
- Non-numeric values
- Non-positive values
- Infinite values
- Out-of-range measurements
- Explicit sensor or dataset invalid markers

Rejected values shall not participate in representative-range or downstream XYZ calculations.

An invalid depth value shall not be silently replaced with a fabricated valid measurement.

### 8.6 Representative-Range Contract

For each detection with sufficient valid mask-associated depth information, the subsystem shall produce one `representative_range`.

The value represents:

**camera-to-visible-object range**

for the visible geometry associated with that detection.

It shall not represent or imply:

- Full physical package depth
- Object length or width
- Complete object dimensions
- Hidden-surface geometry
- Full 3D reconstruction

The exact estimator used to calculate representative range shall be documented during implementation and remain configurable or reviewable where required.

### 8.7 Range-Validity Contract

`range_validity` shall explicitly state whether the representative range is usable for subsequent three-dimensional spatial processing.

A range shall not be represented as valid when required conditions are not satisfied.

Conditions that may invalidate the range include:

- Missing usable instance mask
- Missing synchronized depth data
- Insufficient valid mask-associated depth samples
- Invalid depth units
- Invalid or inconsistent scene/frame association
- Depth-processing failure

An object with invalid representative range shall not produce a valid downstream XYZ position.

### 8.8 Depth-Coverage Contract

The interface should expose the proportion of valid depth samples within the detected object's instance-mask region.

Conceptually:

`depth_coverage = valid mask-associated depth samples / total applicable mask samples`

The exact treatment of mask pixels with no corresponding depth sample shall be documented during implementation.

Depth coverage shall support:

- Validity inspection
- Failure analysis
- Evaluation
- Threshold-based processing when later justified

Depth coverage shall not itself be interpreted as spatial accuracy.

### 8.9 Unit-Preservation Contract

The physical unit associated with the input depth data shall remain explicit in the depth-association output.

The representative range shall carry or reference the same unit unless an explicit conversion is performed.

Any conversion shall preserve traceability of:

- Source unit
- Destination unit
- Conversion operation where relevant

A downstream consumer shall not infer the range unit from the numeric value alone.

### 8.10 Multiple-Object Behavior

Depth association shall operate independently for each detection.

When multiple detections exist:

- Each detection shall retain its own mask-associated depth samples.
- Each detection shall receive its own representative range and validity state.
- Failure for one object shall not automatically invalidate unrelated objects.
- Depth samples shall not be reassigned between objects merely because their bounding boxes overlap.

### 8.11 Synthetic Evaluation Relationship

For synthetic scenes, predicted representative range shall remain distinct from Blender-authoritative range or position ground truth.

Evaluation may compare the predicted value with corresponding Blender ground truth using scene, frame, and object-association information.

Ground-truth range shall not replace the predicted representative range in the normal prediction path.

### 8.12 Failure Behavior

If valid representative range cannot be produced:

- `range_validity` shall indicate an invalid or unavailable state.
- `representative_range` shall remain unavailable rather than receive a fabricated numeric value.
- Camera-frame XYZ reconstruction shall not treat the object as spatially valid.
- Perception-level target selection shall exclude the object when valid range is required.
- Diagnostic and evaluation records may still preserve the failed object record.

Unaffected detections may continue through the pipeline when their own required data remains valid.

## 9. Camera-Frame Spatial Reconstruction Interface

The Camera-Frame Spatial Reconstruction Interface converts a valid object observation and representative range into a representative three-dimensional position expressed explicitly in the camera coordinate frame.

### 9.1 Producer and Consumers

**Producer:**

- Camera-frame spatial-reconstruction subsystem

**Primary inputs:**

- Valid depth-association record
- Required image-space object measurement
- Valid camera intrinsic calibration
- Camera coordinate-frame metadata

**Primary consumers:**

- Coordinate-transformation subsystem
- Spatial-distance subsystem
- Perception-level target-selection subsystem
- Controller-ready output subsystem
- Visualization and diagnostic subsystem
- Evaluation subsystem

### 9.2 Interface Purpose

The interface shall provide enough information to:

- Represent one reconstructed object position in the camera coordinate frame
- Preserve scene, frame, and detection identity
- Preserve the camera-frame identifier
- Preserve spatial measurement units
- Indicate whether the reconstructed position is valid
- Preserve the calibration reference used for reconstruction
- Prevent invalid geometry inputs from producing apparently valid XYZ output
- Support later comparison with Blender-authoritative camera-frame ground truth

### 9.3 Conceptual Camera-Frame Position Record

Each successfully processed detection shall have a camera-frame spatial record containing or referencing the following information as applicable:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `scene_id` | String identifier | Required | Identifies the source scene |
| `frame_id` | String identifier | Required | Identifies the source frame |
| `detection_id` | String identifier | Required | Associates the position with the correct detection |
| `position_camera` | Three-dimensional vector | Required when valid | Representative object XYZ position in the camera coordinate frame |
| `camera_frame_id` | String identifier | Required | Identifies the coordinate frame associated with `position_camera` |
| `position_unit` | Unit identifier | Required | Physical unit associated with the XYZ coordinates |
| `representative_range` | Floating-point measurement or reference | Required input traceability | Identifies the range used for reconstruction |
| `camera_intrinsics_ref` | Calibration reference | Required | Identifies the camera calibration used for back-projection |
| `spatial_validity` | Validity state | Required | Indicates whether the camera-frame XYZ position is valid |
| `reconstruction_status` | Enumerated status | Required | Summarizes reconstruction processing state |
| `error` | Error record | Optional | Describes invalid, unavailable, or failed reconstruction |

Exact implementation field names may differ if the same semantics remain explicit.

### 9.4 Back-Projection Contract

Camera-frame XYZ shall be produced by applying the documented back-projection method to:

- Valid image-space object information
- Valid representative range
- Valid camera intrinsic calibration

The resulting XYZ coordinates shall be expressed in the camera coordinate frame identified by `camera_frame_id`.

The reconstruction algorithm shall not silently use undocumented intrinsic parameters or assume a camera model that conflicts with the supplied calibration metadata.

### 9.5 Camera-Frame Identification Contract

Every valid initially reconstructed XYZ position shall explicitly identify the camera coordinate frame in which it is expressed.

`position_camera` shall not be interpreted as:

- Arm-base-frame position
- World-frame position
- Robot-tool-frame position
- Unframed generic XYZ

The detailed axis orientation, handedness, and frame convention shall be defined in `coordinate_systems.md`.

### 9.6 Unit Contract

Every valid `position_camera` shall have an explicit physical measurement unit.

The unit shall remain consistent with:

- The representative range
- The documented back-projection calculation
- Downstream transformation and distance calculations

If a unit conversion occurs before or during reconstruction, the conversion shall be explicit and reviewable.

### 9.7 Visible-Geometry Contract

The reconstructed position shall represent the documented representative position derived from visible and measurable object geometry.

It shall not imply:

- Complete reconstruction of hidden surfaces
- Full object dimensions
- Shape completion
- Recovery of unobserved geometry

The perception and Blender ground-truth reference used for evaluation shall use compatible representative-position semantics.

### 9.8 Required Input Validity

A valid camera-frame XYZ position requires applicable:

- Valid representative range
- Valid image-space object measurement
- Valid camera calibration
- Known camera coordinate-frame identifier
- Known spatial measurement unit
- Consistent scene, frame, and detection association

If any required input is invalid or unavailable, `position_camera` shall not be represented as valid.

### 9.9 Calibration Traceability

The spatial record shall preserve or reference the camera calibration used for reconstruction.

This shall allow later verification that the XYZ result was produced using the intended:

- Camera identity
- Image geometry
- Intrinsic calibration
- Calibration version or reference when applicable

Calibration traceability shall support reproducibility and synthetic evaluation.

### 9.10 Synthetic Evaluation Relationship

For synthetic scenes, predicted `position_camera` shall remain distinct from Blender-authoritative camera-frame reference position.

Evaluation may compare the predicted and ground-truth positions only when:

- Their coordinate frames are compatible
- Their units are compatible
- Their representative-position meanings are compatible
- Their scene, frame, and object associations are established

Ground-truth XYZ shall not replace predicted XYZ in the normal prediction path.

### 9.11 Failure Behavior

If camera-frame reconstruction cannot produce a valid position:

- `spatial_validity` shall indicate an invalid or unavailable state.
- `position_camera` shall remain unavailable rather than contain fabricated coordinates.
- Arm-base transformation shall not treat the object as having valid camera-frame XYZ.
- Dependent spatial-distance calculations shall remain invalid or unavailable where required.
- Perception-level target selection shall exclude the object when valid XYZ is required.
- Diagnostic and evaluation records may preserve the failed spatial record.

Unaffected objects may continue through the pipeline when their own required inputs remain valid.

## 10. Coordinate-Transformation Interface

The Coordinate-Transformation Interface converts a valid representative object position from the camera coordinate frame into the mechanical-arm base coordinate frame using explicit and validated transformation metadata.

### 10.1 Producer and Consumers

**Producer:**

- Coordinate-transformation subsystem

**Primary inputs:**

- Valid camera-frame spatial record
- Valid camera-to-arm-base transformation metadata
- Source and destination coordinate-frame identifiers
- Compatible spatial measurement units

**Primary consumers:**

- Spatial-distance subsystem
- Perception-level target-selection subsystem
- Controller-ready output subsystem
- Visualization and diagnostic subsystem
- Evaluation subsystem

### 10.2 Interface Purpose

The interface shall provide enough information to:

- Transform valid `position_camera` data into the arm-base coordinate frame
- Preserve the original camera-frame position
- Produce a distinct arm-base-frame position
- Validate transformation metadata before use
- Preserve source and destination coordinate-frame identities
- Preserve the transformation used
- Preserve measurement-unit semantics
- Report transformation validity or failure explicitly
- Prevent invalid transformations from producing misleading arm-relative outputs

### 10.3 Conceptual Transformation Record

Each attempted object transformation shall produce or reference a record containing the following information as applicable:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `scene_id` | String identifier | Required | Identifies the source scene |
| `frame_id` | String identifier | Required | Identifies the source frame |
| `detection_id` | String identifier | Required | Associates the transformed position with the correct detection |
| `position_camera` | Three-dimensional vector | Required input | Source object XYZ position in the camera frame |
| `source_frame_id` | String identifier | Required | Identifies the source coordinate frame |
| `destination_frame_id` | String identifier | Required | Identifies the arm-base destination frame |
| `transform_id` | String identifier | Required | Identifies the transformation metadata used |
| `transform` | Rigid transformation or reference | Required | Transformation used for coordinate conversion |
| `position_arm_base` | Three-dimensional vector | Required when valid | Object XYZ position in the arm-base coordinate frame |
| `position_unit` | Unit identifier | Required | Physical unit associated with source and transformed positions |
| `transformation_validity` | Validity state | Required | Indicates whether the transformation result is valid |
| `transformation_status` | Enumerated status | Required | Summarizes transformation processing state |
| `error` | Error record | Optional | Describes invalid, unavailable, or failed transformation processing |

Exact implementation field names may differ if the same semantics remain explicit.

### 10.4 Transformation Direction Contract

The required MVP transformation direction is:

`camera frame -> mechanical-arm base frame`

The interface shall make the direction explicit through:

- `source_frame_id`
- `destination_frame_id`
- Transformation metadata

A transformation shall not be applied using an assumed direction that is undocumented or inconsistent with the transformation representation.

Detailed transformation notation and matrix conventions shall be defined in `coordinate_systems.md`.

### 10.5 Transformation-Data Validation Contract

Transformation metadata shall be validated before it is applied.

Validation shall include applicable checks for:

- Required transformation presence
- Known source frame
- Known destination frame
- Expected camera and arm-base relationship
- Structurally valid transformation representation
- Finite numeric values
- Compatible measurement-unit semantics
- Required pose or matrix completeness
- Transformation availability for the applicable scene or configuration

A transformation that fails required validation shall not produce a valid `position_arm_base`.

### 10.6 Source-Position Validity Contract

A valid transformation requires a valid source `position_camera`.

If the camera-frame position is:

- Invalid
- Unavailable
- Associated with an unknown frame
- Associated with an unknown unit

the transformation result shall not be represented as valid.

Transformation processing shall not invent a source position merely to continue downstream processing.

### 10.7 Coordinate-Frame Traceability Contract

Every transformed object record shall preserve:

- Source coordinate frame
- Destination coordinate frame
- Transformation used or referenced
- Resulting destination-frame coordinates

The original `position_camera` shall remain distinguishable from `position_arm_base`.

The transformed value shall not overwrite the semantic identity of the source value.

### 10.8 Unit Contract

Source and destination spatial quantities shall use compatible physical units.

If coordinate transformation requires no unit conversion, the arm-base position shall preserve the source position unit.

If a unit conversion is performed, it shall be explicit and reviewable.

The transformation interface shall not silently reinterpret a value expressed in one unit as though it were expressed in another.

### 10.9 Arm-Base Position Contract

When transformation succeeds, `position_arm_base` shall represent the same representative object position as `position_camera`, expressed in the mechanical-arm base coordinate frame.

It shall not imply:

- Robotic reachability
- Inverse-kinematics feasibility
- Collision-free access
- Grasp feasibility
- Executable robot motion

It is a spatial perception output only.

### 10.10 Synthetic Evaluation Relationship

For controlled Blender scenes, the transformation interface may be evaluated using known camera pose, arm-base pose, and object reference positions.

Predicted `position_arm_base` shall remain distinct from Blender-authoritative arm-base-frame ground truth.

Evaluation shall compare them only when:

- Source and destination frame definitions are compatible
- Units are compatible
- Representative-position semantics are compatible
- Scene, frame, and object associations are established

Blender-known poses may define or validate the transformation metadata for controlled synthetic evaluation without replacing the predicted transformed position.

### 10.11 Transformation Failure Contract

A transformation failure shall be represented explicitly when applicable conditions include:

- Missing transformation data
- Invalid transformation data
- Incompatible source or destination frame
- Invalid source camera-frame position
- Unknown spatial unit
- Transformation-processing failure

When transformation fails:

- `transformation_validity` shall indicate an invalid or unavailable state.
- `position_arm_base` shall remain unavailable.
- Arm-relative distance shall not be represented as valid.
- Perception-level target selection shall exclude the object when valid arm-base position is required.
- Controller-ready output shall preserve the transformation failure or unavailable spatial state.
- Diagnostic and evaluation records may preserve the failed transformation attempt.

### 10.12 Per-Object Failure Isolation

Transformation validity shall be evaluated for each applicable object record.

Failure to transform one object's position shall not automatically invalidate unrelated object records when their required transformation inputs remain valid.

A scene-level transformation failure may invalidate multiple objects when the same required transformation metadata is unavailable or invalid for the entire frame.

## 11. Spatial-Distance Interface

The Spatial-Distance Interface represents controller-relevant distances derived from valid object positions and explicitly defined spatial references.

### 11.1 Producer and Consumers

**Producer:**

- Spatial-distance subsystem

**Primary inputs:**

- Valid camera-frame object position
- Valid arm-base-frame object position
- Defined camera reference
- Defined mechanical-arm reference
- Compatible coordinate-frame and unit metadata

**Primary consumers:**

- Perception-level target-selection subsystem
- Controller-ready output subsystem
- Visualization and diagnostic subsystem
- Evaluation subsystem

### 11.2 Interface Purpose

The interface shall provide enough information to:

- Report camera-to-object distance
- Report arm-to-object distance
- Preserve scene, frame, and detection identity
- Preserve measurement units
- Identify the spatial references associated with each distance
- Preserve distance validity
- Prevent invalid spatial inputs from producing misleading numeric distances
- Support comparison with Blender-authoritative synthetic ground truth

### 11.3 Conceptual Distance Record

Each processed object may have a distance record containing or referencing the following information as applicable:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `scene_id` | String identifier | Required | Identifies the source scene |
| `frame_id` | String identifier | Required | Identifies the source frame |
| `detection_id` | String identifier | Required | Associates distances with the correct detection |
| `camera_distance` | Floating-point measurement | Required when valid | Distance from the defined camera reference to the representative object position |
| `camera_distance_validity` | Validity state | Required | Indicates whether camera-relative distance is valid |
| `arm_distance` | Floating-point measurement | Required when valid | Distance from the defined arm reference to the representative object position |
| `arm_distance_validity` | Validity state | Required | Indicates whether arm-relative distance is valid |
| `distance_unit` | Unit identifier | Required | Physical unit associated with reported distances |
| `camera_reference_id` | String identifier | Required when camera distance is reported | Identifies the camera reference used |
| `arm_reference_id` | String identifier | Required when arm distance is reported | Identifies the mechanical-arm reference used |
| `distance_status` | Enumerated status | Required | Summarizes distance-processing state |
| `error` | Error record | Optional | Describes invalid, unavailable, or failed distance processing |

Exact implementation field names may differ if the same semantics remain explicit.

### 11.4 Camera-to-Object Distance Contract

`camera_distance` shall represent the distance between the defined camera reference and the representative object position.

The calculation shall use valid three-dimensional object-position information expressed in a compatible coordinate frame.

The interface shall preserve enough information to identify:

- The object position used
- The camera reference used
- The coordinate frame associated with the calculation
- The measurement unit
- The resulting validity state

A valid numeric camera distance shall not be produced when required camera-frame spatial information is invalid or unavailable.

### 11.5 Arm-to-Object Distance Contract

`arm_distance` shall represent the distance between the defined mechanical-arm reference and the representative object position after both are expressed in a compatible coordinate frame.

For the current MVP, the arm-base coordinate frame is the primary controller-facing spatial reference.

The calculation shall require applicable:

- Valid `position_arm_base`
- Valid arm-reference information
- Compatible coordinate-frame semantics
- Compatible measurement units

The distance shall not be represented as valid when these requirements are not satisfied.

### 11.6 Coordinate Compatibility Contract

Distances shall be calculated only between spatial quantities represented in compatible coordinate frames.

The interface shall not subtract or compare coordinates from different frames without an explicit transformation establishing compatibility.

For example:

- Camera-relative distance may use camera-frame object position and the camera-frame reference.
- Arm-relative distance may use arm-base-frame object position and the arm reference expressed in the arm-base frame.

Frame compatibility shall be explicit rather than assumed.

### 11.7 Unit Contract

Every valid distance shall have an explicit physical measurement unit.

The distance unit shall be compatible with the units of the positions used in the calculation.

If unit conversion is required, it shall be explicit and reviewable.

The same numeric value shall not be interpreted under different units without documented conversion.

### 11.8 Distance Validity Contract

Camera-relative and arm-relative distances shall have independent validity states.

For example:

- Camera distance may remain valid when camera-frame XYZ is valid.
- Arm distance may be invalid when camera-to-arm transformation fails.

The failure of one distance calculation shall not automatically invalidate another distance that has all required valid inputs.

### 11.9 Arm-Reference Contract

The mechanical-arm reference used for `arm_distance` shall be explicitly defined.

The interface shall preserve or reference enough metadata to determine:

- Arm-reference identity
- Associated coordinate frame
- Position or origin semantics
- Measurement unit

The detailed arm-base and arm-reference conventions shall be defined in `coordinate_systems.md`.

### 11.10 Distance Meaning Boundary

Distance values are geometric perception outputs.

A short or valid arm-to-object distance shall not imply:

- Robotic reachability
- Kinematic feasibility
- Collision-free access
- Grasp feasibility
- Safe execution
- Successful manipulation

These properties remain responsibilities of a future robotics-control layer.

### 11.11 Synthetic Evaluation Relationship

For controlled Blender scenes, predicted distances may be compared with authoritative distances derived from known Blender geometry.

Evaluation shall compare predicted and ground-truth distances only when:

- Reference definitions are equivalent
- Coordinate semantics are compatible
- Units are compatible
- Scene, frame, and object association is established

Synthetic ground-truth distances shall remain separate from prediction values until evaluation.

### 11.12 Failure Behavior

A valid distance shall not be reported when required spatial information is invalid.

Applicable failure conditions include:

- Invalid object position
- Missing object position
- Invalid arm-reference metadata
- Incompatible coordinate frames
- Invalid transformation
- Unknown measurement unit
- Distance-processing failure

When a distance cannot be produced:

- The corresponding validity state shall indicate invalid or unavailable.
- The numeric distance shall remain unavailable rather than use a fabricated substitute.
- Target selection shall not treat the unavailable distance as valid.
- Controller-ready output shall preserve the unavailable or invalid state.
- Diagnostic and evaluation records may preserve the failed calculation.

Unaffected distance calculations may remain valid when their own required inputs are valid.

## 12. Perception-Level Target-Selection Interface

The Perception-Level Target-Selection Interface identifies perception-valid object candidates and selects no more than one perception-level target for each processed frame using a documented and reproducible rule.

### 12.1 Producer and Consumers

**Producer:**

- Perception-level target-selection subsystem

**Primary inputs:**

- Detection records
- Detection confidence
- Visibility or occlusion state
- Depth and range validity
- Camera-frame spatial validity
- Arm-base-frame spatial validity where required
- Applicable spatial distances
- Target-selection configuration

**Primary consumers:**

- Controller-ready output subsystem
- Visualization and diagnostic subsystem
- Evaluation subsystem

### 12.2 Interface Purpose

The interface shall provide enough information to:

- Identify which detected objects satisfy perception-validity criteria
- Preserve the reason an object is or is not a valid target candidate where practical
- Apply a documented and reproducible ranking rule
- Select no more than one target for each frame
- Explicitly report when no valid target exists
- Preserve scene, frame, and detection identity
- Keep perception selection independent of robotics-control feasibility

### 12.3 Conceptual Target-Selection Record

Each processed detection may contain or reference the following target-selection information:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `scene_id` | String identifier | Required | Identifies the source scene |
| `frame_id` | String identifier | Required | Identifies the processed frame |
| `detection_id` | String identifier | Required | Associates selection state with the correct detection |
| `target_candidate` | Boolean state | Required | Indicates whether the object satisfies perception-level candidate criteria |
| `candidate_validity` | Validity state | Required | Indicates whether candidate evaluation was valid |
| `candidate_reason` | Status or diagnostic record | Optional | Explains why an object was accepted or rejected as a candidate |
| `selection_score` | Numeric or ordered ranking value | Optional when applicable | Value used by the documented ranking rule |
| `selected_target` | Boolean state | Required | Indicates whether this object is the selected perception-level target |
| `selection_status` | Enumerated status | Required | Summarizes frame-level target-selection result |
| `selection_rule_ref` | Configuration or rule reference | Required | Identifies the documented ranking rule used |
| `error` | Error record | Optional | Describes target-selection failure or invalid-state information |

Exact implementation field names may differ if the same semantics remain explicit.

### 12.4 Candidate Eligibility Contract

An object shall be marked as a valid perception-level target candidate only when it satisfies the documented perception criteria.

Candidate evaluation may consider applicable:

- Detection confidence
- Detection validity
- Instance-mask availability
- Visibility or occlusion state
- Representative-range validity
- Camera-frame XYZ validity
- Arm-base-frame XYZ validity when required
- Spatial-distance validity when required
- Local workspace criteria
- Configured target-selection parameters

Candidate eligibility shall use only perception and spatial information available within the current MVP boundary.

### 12.5 Robot-Control Exclusion Contract

Target-candidate evaluation shall not require or produce:

- Robotic reachability
- Inverse-kinematics feasibility
- Collision-free path feasibility
- Motion-plan feasibility
- Grasp feasibility
- Actuator capability
- Safety-rated execution state

A valid perception candidate means only that the object satisfies the documented perception-level criteria.

### 12.6 Ranking Contract

When more than one valid target candidate exists, the subsystem shall apply a documented and reproducible ranking rule.

The ranking rule shall:

- Be identifiable through `selection_rule_ref` or equivalent configuration
- Use explicitly defined input quantities
- Produce deterministic results for identical inputs and configuration
- Avoid relying on undocumented ordering of detections

If a numeric selection score is used, its meaning shall be documented.

A ranking rule is not required to represent robotic optimality.

### 12.7 Single-Target Contract

For each processed frame:

- Zero valid targets may be selected when no candidate satisfies the criteria.
- Exactly one target may be selected when one or more valid candidates exist.
- More than one object shall not have `selected_target = true`.

Selection state shall remain associated with the correct `detection_id`.

### 12.8 No-Valid-Target Contract

When no detected object satisfies the documented target-selection criteria:

- No object shall be marked as selected.
- The frame-level selection result shall report `NO_VALID_TARGET`.
- Controller-ready output shall preserve that status.
- The system shall not fabricate a target merely to maintain downstream flow.

The absence of a valid target is a valid system outcome and is distinct from target-selection processing failure.

### 12.9 Selection Validity Contract

Target selection shall not treat required invalid upstream information as valid.

For example:

- An object with invalid required range shall not become a valid target candidate.
- An object with invalid required XYZ shall not become a valid target candidate.
- An object with invalid required arm-distance data shall not become a valid target candidate when the documented rule depends on that distance.

Objects whose own required inputs remain valid may still be evaluated independently.

### 12.10 Selection Status Contract

The frame-level `selection_status` shall distinguish applicable outcomes such as:

- Target selected
- `NO_VALID_TARGET`
- Selection unavailable
- Selection invalid
- Selection processing failure

The exact serialized status vocabulary may be refined during schema implementation, but `NO_VALID_TARGET` shall remain explicitly representable.

### 12.11 Synthetic Evaluation Relationship

For controlled synthetic scenes, target-selection behavior may be evaluated against documented expectations derived from perception-validity conditions and known synthetic scene geometry.

Evaluation may verify:

- Which objects were valid candidates
- Whether the documented ranking rule was applied
- Whether no more than one target was selected
- Whether `NO_VALID_TARGET` was reported correctly
- Whether repeated identical inputs produced the same selection

Synthetic evaluation shall not reinterpret target selection as proof of physical robotic reachability or successful manipulation.

### 12.12 Failure Behavior

If target-selection processing fails:

- `selection_status` shall indicate an invalid, unavailable, or processing-failure state.
- No object shall be falsely represented as a valid selected target.
- Controller-ready output shall preserve the failure state.
- Diagnostic and evaluation records may preserve the failed selection attempt.

A processing failure is distinct from the valid `NO_VALID_TARGET` outcome.

## 13. Controller-Ready Output Interface

The Controller-Ready Output Interface is the terminal machine-readable output boundary of the SmartTruck perception MVP.

It packages processed perception and spatial information into JSON for consumption by the simulated central controller without embedding robot-control implementation behavior.

### 13.1 Producer and Consumer

**Producer:**

- Controller-ready output subsystem

**Primary consumer:**

- Simulated central controller

**Secondary consumers:**

- Evaluation subsystem
- Visualization and diagnostic tools
- Test and schema-validation tooling

### 13.2 Interface Purpose

The interface shall provide enough information to:

- Identify the processed scene and frame
- Report the overall frame-processing outcome
- Provide one object record for each detected object
- Preserve object identity and class
- Preserve detection confidence
- Preserve visibility, occlusion, and validity information
- Preserve representative range
- Preserve camera-frame XYZ
- Preserve arm-base-frame XYZ
- Preserve applicable distances
- Preserve coordinate-frame identifiers
- Preserve measurement units
- Preserve target-candidate and selected-target state
- Represent invalid or unavailable values explicitly
- Maintain independence from robot-control implementation details

### 13.3 Conceptual Top-Level JSON Record

The controller-ready JSON shall contain the following top-level information as applicable:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `scene_id` | String identifier | Required | Identifies the processed scene |
| `frame_id` | String identifier | Required | Identifies the processed frame |
| `processing_status` | Enumerated status | Required | Reports the overall controller-facing result for the frame |
| `objects` | Collection of object records | Required | Contains one record for each detected object |
| `selected_target_id` | Detection or object identifier | Optional when a target is selected | Identifies the selected perception-level target |
| `configuration_ref` | Configuration reference | Optional | Identifies materially relevant processing configuration |
| `errors` | Collection of error records | Optional | Preserves applicable frame-level processing errors |

Exact implementation field names may differ only if the approved semantics remain explicit and schema validation is updated accordingly.

### 13.4 Conceptual Controller Object Record

Each detected object shall have one corresponding controller-facing record containing the following information when applicable:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `detection_id` | String identifier | Required | Identifies the perception detection |
| `object_id` | String identifier | Optional | Persistent object identity when available |
| `object_class` | Class identifier or label | Required | Predicted object category |
| `instance_mask` | Mask representation or reference | Required when available under the approved schema | Instance-level object region |
| `detection_confidence` | Floating-point confidence | Required | Detection or classification confidence |
| `visibility_state` | Enumerated status | Optional when available | Visibility information |
| `occlusion_state` | Enumerated status | Optional when available | Occlusion information |
| `measurement_validity` | Structured validity state | Required | Summarizes applicable perception and spatial validity |
| `representative_range` | Floating-point measurement | Required when valid | Camera-to-visible-object range |
| `range_unit` | Unit identifier | Required when range is reported | Physical unit associated with representative range |
| `position_camera` | Three-dimensional vector | Required when valid | Representative XYZ position in the camera frame |
| `camera_frame_id` | String identifier | Required when camera-frame XYZ is reported | Identifies the camera coordinate frame |
| `position_arm_base` | Three-dimensional vector | Required when valid | Representative XYZ position in the arm-base frame |
| `arm_base_frame_id` | String identifier | Required when arm-base XYZ is reported | Identifies the arm-base coordinate frame |
| `position_unit` | Unit identifier | Required when XYZ is reported | Physical unit associated with XYZ positions |
| `camera_distance` | Floating-point measurement | Optional when valid | Camera-to-object distance |
| `camera_distance_validity` | Validity state | Required when camera distance is represented | Indicates camera-distance usability |
| `arm_distance` | Floating-point measurement | Required when valid | Arm-reference-to-object distance |
| `arm_distance_validity` | Validity state | Required | Indicates arm-distance usability |
| `distance_unit` | Unit identifier | Required when distance is reported | Physical unit associated with reported distances |
| `target_candidate` | Boolean state | Required | Indicates perception-level candidate status |
| `selected_target` | Boolean state | Required | Indicates whether this object is the selected perception target |
| `object_status` | Enumerated status | Required | Summarizes object-level processing state |
| `error` | Error record | Optional | Preserves applicable object-level failure information |

This record represents visible and measurable perception information only.

It shall not imply complete reconstruction of hidden surfaces or complete physical object dimensions.

### 13.5 Scene and Frame Identification Contract

The top-level JSON shall include both:

- `scene_id`
- `frame_id`

These identifiers shall correspond to the synchronized source data processed by the perception pipeline.

Object records contained within the JSON shall belong to that same processed scene and frame.

Controller output shall not combine unrelated frame results under one scene/frame identity.

### 13.6 One-Record-Per-Detection Contract

The `objects` collection shall contain one controller-facing record for each detected object represented by the perception result.

Each record shall preserve association with the correct detection or object identifier.

Available depth, spatial, distance, and selection information shall remain associated with the correct object.

An object shall not disappear from controller output solely because one of its spatial fields is invalid when the approved schema requires preservation of that detected-object record.

### 13.7 Overall Processing Status Contract

`processing_status` shall distinguish at least the following outcomes:

- Successful processing with a valid target
- Successful processing with no valid target
- No supported objects detected
- Input-validation failure
- Spatial-processing failure

The exact serialized status names shall be defined consistently in the machine-readable schema.

The valid no-target outcome shall remain distinguishable from a processing failure.

`NO_VALID_TARGET` from the target-selection interface shall map consistently into the successful-no-valid-target controller outcome.

### 13.8 Invalid and Unavailable Spatial Values

Invalid or unavailable spatial values shall be represented explicitly.

The schema may use an approved combination of:

- `null`
- Explicit validity state
- Error or status record
- Omitted optional field where omission is unambiguous and documented

A missing or invalid physical measurement shall not be replaced with an artificial numeric zero or fabricated value.

For example, if arm-base transformation fails:

- `position_arm_base` shall not contain fabricated XYZ coordinates.
- `arm_distance` shall not contain a fabricated distance.
- Associated validity or status fields shall indicate the unavailable or invalid state.

### 13.9 Coordinate-Frame and Unit Contract

Every spatial value in controller output shall be interpretable using explicit coordinate-frame and measurement-unit information.

The output shall preserve applicable distinctions between:

- Representative range
- Camera-frame XYZ
- Arm-base-frame XYZ
- Camera-relative distance
- Arm-relative distance

Camera-frame and arm-base-frame positions shall not be merged into a generic ambiguous XYZ field.

Applicable units shall be explicit for:

- Range
- XYZ positions
- Distances

Detailed axis and transformation conventions shall remain governed by `coordinate_systems.md`.

### 13.10 Validity Contract

The controller-ready record shall preserve enough validity information to determine whether applicable spatial values are usable.

Validity information shall remain distinguishable for concepts such as:

- Detection validity
- Range validity
- Camera-frame spatial validity
- Transformation validity
- Arm-base spatial validity
- Camera-distance validity
- Arm-distance validity
- Candidate validity
- Selection state

A single generic confidence number shall not replace these distinct meanings.

### 13.11 Target-Selection Contract

For each frame:

- No more than one object shall have `selected_target = true`.
- Objects satisfying perception-level criteria may have `target_candidate = true`.
- A selected target shall also be a valid target candidate.
- If no valid target exists, no object shall be marked selected.
- The overall processing status shall remain consistent with the target-selection result.

The controller output shall not describe the selected target as physically reachable, graspable, collision-free, or executable.

### 13.12 JSON Serialization Contract

The controller-facing representation shall be machine-readable JSON.

The schema shall define and validate:

- Field names
- Data types
- Required fields
- Optional fields
- Allowed status values
- Coordinate-frame identifiers
- Measurement units
- Null or unavailable-value behavior
- Object-record structure
- Top-level frame structure

Internal processing stages are not required to exchange JSON with each other.

JSON serialization is required at the controller-facing boundary.

### 13.13 Robot-Control Independence Contract

The controller-ready JSON shall expose perception information without requiring a specific:

- Robot model
- Inverse-kinematics solver
- Motion planner
- Collision checker
- Grasp planner
- Actuator protocol
- Safety-control implementation

The interface may support future controller integration, but it shall not embed or fabricate robotics-control results.

### 13.14 Schema Validation Contract

Representative controller-ready outputs shall be validated against the documented schema.

Validation shall confirm applicable:

- Required top-level fields
- Required object fields
- Data types
- Scene and frame identity
- Coordinate-frame identifiers
- Measurement units
- Validity fields
- Target-selection consistency
- Unavailable-value representation
- Overall processing status

Schema validation failure shall be reported explicitly and shall not be treated as valid controller output.

### 13.15 Schema Evolution Contract

Changes that affect downstream interpretation shall be documented.

Material schema changes include:

- Adding a new required field
- Removing a required field
- Changing field meaning
- Changing field type
- Changing coordinate-frame semantics
- Changing units
- Changing validity semantics
- Changing unavailable-value behavior
- Changing required status values

Internal refactoring that does not change the controller-facing semantic contract does not constitute a schema change.

## 14. Synthetic Ground-Truth Interface

The Synthetic Ground-Truth Interface defines the authoritative Blender-generated reference data used for controlled SmartTruck MVP development and quantitative evaluation.

Ground-truth data shall remain logically separate from perception predictions and shall not enter the normal prediction path as hidden answer data.

### 14.1 Producer and Consumers

**Producer:**

- Blender synthetic-data generation subsystem

**Primary consumers:**

- Evaluation subsystem
- Dataset validation tooling
- Reproducibility and inspection tooling

**Conditional consumers:**

- Visualization and diagnostic tooling
- Test tooling where ground-truth inputs are intentionally declared

The perception prediction path shall not consume authoritative answer values unless a controlled experiment explicitly declares them as intentional inputs.

### 14.2 Interface Purpose

The interface shall provide enough information to:

- Associate ground-truth data with the correct synthetic scene and frame
- Preserve authoritative object identity and class
- Preserve authoritative instance masks
- Preserve camera parameters and pose
- Preserve object positions and orientations
- Preserve known object dimensions when available
- Preserve mechanical-arm reference metadata
- Preserve coordinate-frame and unit semantics
- Preserve dataset partition identity
- Preserve reproducibility metadata
- Preserve lighting configuration
- Validate synthetic sample completeness
- Support quantitative comparison with perception predictions

### 14.3 Conceptual Synthetic Sample Record

Each accepted synthetic sample shall contain or reference the following information as applicable:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `scene_id` | String identifier | Required | Identifies the synthetic scene |
| `frame_id` | String identifier | Required | Identifies the synchronized frame |
| `rgb_ref` | Image reference | Required | References the RGB observation |
| `depth_ref` | Depth-image reference | Required | References the synchronized depth observation |
| `instance_mask_ref` | Mask artifact or collection reference | Required | References authoritative object masks |
| `camera_metadata` | Camera metadata record | Required | Contains applicable camera parameters and pose |
| `arm_reference_metadata` | Spatial-reference record | Required | Contains mechanical-arm reference position or pose |
| `objects` | Collection of ground-truth object records | Required | Contains authoritative object metadata for the sample |
| `coordinate_metadata` | Coordinate-system metadata | Required | Identifies applicable coordinate frames and units |
| `dataset_partition` | Enumerated partition identifier | Required | Identifies development, validation, or test partition |
| `scene_configuration_ref` | Configuration reference | Required | Identifies scene-generation configuration |
| `random_seed` | Seed value | Required for reproducible generation | Identifies random state used for generation |
| `lighting_configuration_ref` | Configuration reference | Required | Identifies nominal or varied lighting configuration |
| `sample_validity` | Validity state | Required | Indicates whether the sample satisfies completeness requirements |
| `error` | Error record | Optional | Describes sample-generation or validation failure |

Exact implementation field names may differ if the same semantics remain explicit.

### 14.4 Ground-Truth Object Record

Each package or bin instance in a synthetic sample shall have an authoritative object record containing or referencing applicable:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `object_id` | String identifier | Required | Uniquely identifies the synthetic object instance |
| `object_class` | Class identifier or label | Required | Identifies the authoritative object category |
| `ground_truth_mask` | Instance mask or mask reference | Required | Authoritative instance segmentation region |
| `position` | Three-dimensional vector | Required when available under the synthetic scene definition | Authoritative object position |
| `orientation` | Orientation representation | Required when available | Authoritative object orientation |
| `dimensions` | Dimension record | Required when available | Known physical object dimensions |
| `position_frame_id` | String identifier | Required when position is reported | Identifies the coordinate frame of the object position |
| `position_unit` | Unit identifier | Required when position is reported | Physical unit associated with object position |
| `dimension_unit` | Unit identifier | Required when dimensions are reported | Physical unit associated with object dimensions |

Known object dimensions are ground-truth metadata.

Their presence shall not imply that the perception subsystem predicts complete physical dimensions.

### 14.5 Synchronized Export Contract

For every accepted synthetic sample, the following outputs shall share consistent scene and frame identity:

- RGB
- Depth
- Instance masks
- Camera metadata
- Object metadata
- Arm-reference metadata

The synthetic-data pipeline shall not accept a sample whose required components cannot be associated with the same intended scene and frame.

### 14.6 Camera Metadata Contract

Synthetic camera metadata shall preserve applicable:

- Camera identifier
- Camera intrinsic parameters
- Camera pose
- Camera coordinate-frame identifier
- Image dimensions
- Measurement-unit metadata
- Scene and frame identity

Camera metadata shall support both prediction input and later ground-truth evaluation without ambiguity about which camera configuration produced the sample.

### 14.7 Object Ground-Truth Contract

Each synthetic object shall preserve a unique authoritative identity within the applicable dataset scope.

Ground-truth metadata shall preserve applicable:

- Object class
- Instance mask
- Position
- Orientation
- Known dimensions

Object metadata shall remain associated with the correct scene and frame.

Ground-truth position semantics used for quantitative evaluation shall be compatible with the representative-position convention defined for the perception output being evaluated.

### 14.8 Mechanical-Arm Reference Contract

Synthetic samples shall preserve the mechanical-arm reference position or pose needed for arm-base transformation and arm-relative distance evaluation.

The arm-reference metadata shall identify:

- Reference identity
- Coordinate frame
- Position or pose
- Measurement unit
- Scene and frame association

Detailed arm-base conventions shall be defined in `coordinate_systems.md`.

### 14.9 Coordinate and Unit Contract

Ground-truth spatial values shall preserve explicit:

- Coordinate-frame identifiers
- Measurement units
- Transformation relationships where applicable

Ground-truth values shall not be compared with predictions until their frame and unit semantics are compatible.

### 14.10 Sample Completeness Contract

A synthetic sample shall be accepted into the validated dataset only when all required sample components are present and mutually consistent.

Completeness validation shall include applicable checks for:

- RGB availability
- Depth availability
- Instance-mask availability
- Camera metadata
- Object metadata
- Arm-reference metadata
- Scene identity
- Frame identity
- Coordinate metadata
- Required units

Incomplete or inconsistent samples shall be rejected or marked invalid with a clear validation error.

### 14.11 Reproducibility Contract

Synthetic generation shall preserve enough information to reproduce controlled samples according to the documented reproducibility criteria.

Applicable reproducibility metadata shall include:

- Scene configuration
- Random seed
- Camera configuration
- Lighting configuration
- Object-placement configuration
- Generator or dataset version when applicable

Repeated generation using the same documented deterministic inputs shall support comparison of expected deterministic outputs.

### 14.12 Dataset Partition Contract

Each accepted synthetic scene-frame sample shall belong to one documented partition such as:

- Development
- Validation
- Test

The same `scene_id` and `frame_id` combination shall not appear in more than one partition.

Partition assignment shall remain identifiable for reproducible evaluation and to prevent evaluation leakage.

### 14.13 Lighting Configuration Contract

Synthetic samples shall preserve the lighting configuration used during generation.

The interface shall support:

- A documented nominal controlled-illumination configuration
- Documented lighting variations

Applicable variation metadata may describe changes in:

- Intensity
- Direction
- Color temperature
- Shadow conditions

Lighting metadata shall allow evaluation results to be associated with the conditions under which samples were generated.

### 14.14 Prediction and Ground-Truth Separation Contract

Ground-truth records shall remain distinguishable from prediction records at all times.

The architecture shall preserve three separate concepts:

1. Synthetic data intentionally supplied as perception input
2. Perception predictions generated from those inputs
3. Authoritative Blender ground truth used for evaluation

Ground-truth masks, positions, dimensions, or other answer values shall not silently replace predicted values.

If a controlled experiment intentionally uses ground-truth masks or other ground-truth fields as inputs, that experiment shall declare the substitution explicitly.

### 14.15 Failure Behavior

If synthetic generation or validation fails:

- `sample_validity` shall indicate an invalid or failed state.
- The incomplete sample shall not enter the validated evaluation dataset.
- The failure reason shall be preserved.
- Missing data shall not be fabricated merely to make the sample appear complete.
- Dataset-partition integrity shall not be bypassed.

A failed synthetic sample may be retained separately for debugging, but it shall remain distinguishable from accepted evaluation data.

## 15. Evaluation Interface

The Evaluation Interface connects SmartTruck perception predictions with corresponding authoritative Blender ground truth for controlled quantitative and qualitative evaluation.

Evaluation shall consume prediction and ground-truth records without altering the authoritative prediction path.

### 15.1 Producer and Consumers

**Primary producers:**

- Perception pipeline outputs
- Synthetic Ground-Truth Interface

**Primary consumer:**

- Evaluation subsystem

**Secondary consumers of evaluation results:**

- Verification tooling
- Visualization and diagnostic tooling
- Engineering review and reporting

### 15.2 Interface Purpose

The interface shall provide enough information to:

- Associate predictions with the correct synthetic scene and frame
- Associate predicted objects with corresponding ground-truth objects
- Calculate applicable detection and segmentation metrics
- Calculate representative-range error
- Calculate XYZ-position error
- Calculate arm-to-object distance error
- Preserve unmatched predictions and ground-truth objects
- Preserve missing or invalid ground-truth cases
- Preserve incomplete predictions without fabricating measurements
- Prevent spatial comparison across incompatible coordinate frames
- Preserve representative failure cases
- Produce reproducible aggregate evaluation summaries

### 15.3 Conceptual Evaluation-Pair Record

For an applicable matched prediction and ground-truth object, the evaluation subsystem shall maintain or reference information such as:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `evaluation_id` | String identifier | Required | Identifies the evaluation run |
| `scene_id` | String identifier | Required | Identifies the evaluated scene |
| `frame_id` | String identifier | Required | Identifies the evaluated frame |
| `prediction_id` | Detection or object identifier | Required when prediction exists | Identifies the prediction record |
| `ground_truth_object_id` | String identifier | Required when ground truth exists | Identifies the corresponding authoritative object |
| `match_status` | Enumerated status | Required | Indicates matched, unmatched prediction, or unmatched ground truth |
| `prediction_ref` | Prediction record or reference | Required when prediction exists | References the perception result |
| `ground_truth_ref` | Ground-truth record or reference | Required when ground truth exists | References authoritative Blender data |
| `evaluation_validity` | Validity state | Required | Indicates whether applicable comparisons are valid |
| `exclusion_reason` | Status or diagnostic record | Optional | Explains why a metric comparison was excluded |
| `error` | Error record | Optional | Describes evaluation-processing failure |

Exact implementation field names may differ if the same semantics remain explicit.

### 15.4 Prediction-to-Ground-Truth Association Contract

Evaluation records shall preserve enough identity information to associate:

- Evaluation run
- Scene
- Frame
- Prediction
- Ground-truth object

Association shall not depend solely on implicit collection order.

The matching method used to associate predictions and ground-truth objects shall be documented and reproducible.

### 15.5 Detection and Segmentation Evaluation Contract

The evaluation subsystem shall calculate applicable detection and instance-segmentation metrics from predictions and corresponding Blender ground truth.

Applicable results may include:

- Precision
- Recall
- False positives
- False negatives
- Segmentation metrics defined by the approved evaluation configuration

Unmatched predictions shall be represented as false positives when applicable to the selected metric.

Unmatched ground-truth objects shall be represented as false negatives when applicable.

### 15.6 Representative-Range Evaluation Contract

Predicted `representative_range` may be compared with the corresponding Blender-authoritative camera-to-visible-object range.

The comparison shall require:

- Correct prediction-to-ground-truth association
- Compatible range meaning
- Compatible units
- Valid predicted range
- Valid ground-truth range

Range error shall describe camera-to-visible-object range error.

It shall not be interpreted as error in the object's physical depth dimension.

### 15.7 XYZ-Position Evaluation Contract

Predicted XYZ positions may be compared with corresponding Blender-authoritative positions only when:

- Prediction and ground truth refer to the same intended representative object position
- Coordinate frames are compatible
- Measurement units are compatible
- Both spatial values are valid
- Scene, frame, and object association is established

Applicable results may include:

- Per-axis position error
- Euclidean position error
- Aggregate XYZ-position error statistics

Camera-frame and arm-base-frame comparisons shall remain distinguishable.

### 15.8 Arm-to-Object Distance Evaluation Contract

Predicted arm-relative distance may be compared with corresponding Blender-authoritative arm-relative distance when:

- Arm-reference definitions are equivalent
- Required coordinate-frame relationships are valid
- Units are compatible
- Prediction and ground truth are valid
- Object association is established

The evaluation interface shall preserve both per-object and aggregate distance-error results where applicable.

### 15.9 Incompatible Coordinate-Frame Contract

Spatial error shall not be calculated when predicted and ground-truth quantities are expressed in incompatible coordinate frames.

When a frame incompatibility exists:

- The affected spatial comparison shall be excluded.
- The exclusion reason shall identify coordinate-frame incompatibility.
- Other valid metrics for the same prediction may still be calculated.
- No implicit frame conversion shall occur unless the required transformation is explicitly defined and applied.

### 15.10 Missing or Invalid Ground-Truth Contract

When required ground truth for a specific metric is missing or invalid:

- The affected comparison shall be excluded from that metric.
- The exclusion reason shall be recorded.
- The prediction shall not automatically be discarded from unrelated valid metrics.
- Missing ground truth shall not be fabricated.

Evaluation summaries shall make exclusion behavior reviewable.

### 15.11 Unmatched-Object Contract

The evaluation subsystem shall explicitly identify:

- Unmatched predictions
- Unmatched ground-truth objects

Where applicable to the selected detection metric:

- Unmatched predictions shall contribute as false positives.
- Unmatched ground-truth objects shall contribute as false negatives.

Unmatched records shall preserve enough scene and frame information for later failure analysis.

### 15.12 Incomplete-Prediction Contract

An incomplete prediction may still contribute to metrics for which the required predicted information is valid.

For example, a prediction with:

- Valid detection result
- Valid instance mask
- Invalid arm-base transformation

may still contribute to applicable detection or segmentation metrics while being excluded from arm-base spatial and arm-distance metrics.

Unavailable prediction values shall remain missing.

Artificial zero values or fabricated measurements shall not be introduced to force metric calculation.

### 15.13 Failure-Case Preservation Contract

Representative evaluation failures should be preserved for later analysis.

Failure records may include cases involving:

- Incorrect detection
- Missed object
- False-positive detection
- Poor segmentation
- Invalid depth
- Range error
- Camera-frame spatial error
- Transformation failure
- Arm-base spatial error
- Distance error
- Invalid target-selection behavior

Preserved failure cases shall retain enough prediction, ground-truth, scene, frame, configuration, and diagnostic information to support later inspection.

### 15.14 Evaluation Summary Contract

The evaluation subsystem shall produce an aggregate evaluation summary for the evaluated dataset.

The summary shall contain or reference applicable:

- Dataset or partition identity
- Evaluation configuration
- Number of eligible samples
- Number of evaluated samples
- Detection results
- Segmentation results
- Representative-range results
- XYZ-position results
- Arm-to-object distance results
- Invalid or failed prediction counts
- Excluded comparison counts
- Unmatched prediction counts
- Unmatched ground-truth counts

Aggregate results shall identify the population from which they were calculated.

### 15.15 Evaluation Configuration and Reproducibility Contract

Evaluation records shall preserve enough information to reproduce or audit the evaluation.

Applicable metadata shall include:

- Evaluation identifier
- Dataset or partition identifier
- Dataset version when applicable
- Model or software version
- Evaluation configuration
- Matching configuration
- Metric configuration
- Spatial tolerances where applicable
- Coordinate-system references
- Measurement units

Changes to evaluation configuration that materially affect results shall remain identifiable.

### 15.16 Synthetic Quantitative Evidence Contract

Blender-controlled ground truth is the authoritative source for current MVP quantitative spatial validation.

Quantitative claims shall be based only on comparisons for which:

- Prediction and ground truth are valid
- Matching is established
- Spatial meanings are compatible
- Coordinate frames are compatible
- Units are compatible
- Exclusions and failures are accounted for

Evaluation shall not silently remove failure cases in a way that overstates performance.

### 15.17 Real or Recorded Data Boundary

Real or recorded observations may support:

- Qualitative inspection
- Demonstration
- Failure analysis
- Generalization observations
- Runtime or interface measurements

Unless an independent documented ground-truth method exists, such observations shall not be represented as equivalent to Blender-controlled quantitative spatial-accuracy validation.

### 15.18 Prediction Independence Contract

Evaluation shall consume authoritative prediction outputs rather than modify them.

The same perception result may be:

- Sent to controller-ready output
- Visualized
- Evaluated against ground truth

without evaluation code changing the prediction itself.

Ground-truth answer values shall not feed backward into the prediction result being evaluated.

### 15.19 Evaluation Failure Behavior

If evaluation processing fails:

- The affected evaluation state shall be explicit.
- Existing perception predictions shall remain unchanged.
- Valid unaffected comparisons may continue where practical.
- Failed comparisons shall not receive fabricated metric values.
- The failure reason shall be preserved for review.

Evaluation-processing failure shall remain distinguishable from a valid but poor perception result.

## 16. Visualization and Diagnostic Interface

The Visualization and Diagnostic Interface provides human-reviewable representations of SmartTruck perception results without modifying authoritative perception data.

### 16.1 Producer and Consumers

**Primary producers:**

- Scene Input Interface
- Detection and Instance-Segmentation Interface
- Depth-Association Interface
- Camera-Frame Spatial Reconstruction Interface
- Coordinate-Transformation Interface
- Spatial-Distance Interface
- Perception-Level Target-Selection Interface
- Evaluation Interface

**Primary consumers:**

- Technical reviewer
- Developer
- Evaluator
- Demonstration tooling

### 16.2 Interface Purpose

The interface shall provide enough information to:

- Display detected objects on the corresponding RGB frame
- Display depth information for the processed frame
- Associate visualized objects with their identifiers and classes
- Display applicable spatial measurements
- Display arm-to-object distance
- Visually distinguish the selected perception-level target
- Represent the mechanical-arm reference used for distance calculation
- Surface validity, unavailable, or failure information where useful
- Preserve scene and frame consistency
- Support debugging and engineering review

Visualization shall remain observational and shall not alter authoritative perception results.

### 16.3 Conceptual Visualization Record

A visualization request or record may contain or reference the following information as applicable:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `scene_id` | String identifier | Required | Identifies the visualized scene |
| `frame_id` | String identifier | Required | Identifies the visualized frame |
| `rgb` | Image or image reference | Required for RGB overlay | Source image used for object visualization |
| `depth` | Depth image or depth reference | Required for depth visualization | Depth information associated with the frame |
| `detections` | Collection of detection records | Required when detections exist | Provides object identity, class, mask, and confidence |
| `spatial_records` | Collection of spatial records | Required when spatial results exist | Provides applicable XYZ positions and validity |
| `distance_records` | Collection of distance records | Required when distance results exist | Provides applicable arm-relative distance information |
| `selection_record` | Target-selection record | Required when selection processing occurs | Identifies candidate and selected-target state |
| `arm_reference` | Spatial-reference record | Required when arm-distance visualization is produced | Identifies the mechanical-arm reference |
| `diagnostic_records` | Collection of diagnostic records | Optional | Provides applicable validity or failure information |
| `evaluation_records` | Evaluation references | Optional | Supports prediction-versus-ground-truth inspection |

Exact implementation field names may differ if the same semantics remain explicit.

### 16.4 Detected-Object Visualization Contract

The system shall generate a visualization showing each detected supported object overlaid on the corresponding RGB image.

Each visualized detection shall remain associated with applicable:

- `detection_id`
- Object class
- Instance mask or other approved object overlay
- Detection confidence when displayed

Visualized object identity shall correspond to the same authoritative detection record used elsewhere in the perception pipeline.

### 16.5 Depth Visualization Contract

The system shall provide a human-interpretable visualization of depth information associated with the processed frame.

The visualization shall:

- Correspond to the same `scene_id` and `frame_id` as the RGB observation
- Preserve near-versus-far interpretability
- Avoid changing authoritative depth values merely for presentation
- Make invalid or unavailable depth distinguishable where practical

Display scaling or normalization used for visualization shall not be confused with the physical depth measurements used for spatial calculations.

### 16.6 Spatial-Measurement Visualization Contract

For each valid detected object, the visualization shall display applicable spatial information including:

- XYZ position
- Associated coordinate-frame meaning where needed for interpretation
- Arm-to-object distance
- Measurement units where needed for interpretation

The displayed measurements shall come from authoritative perception records rather than independent recalculation inside the visualization layer.

Invalid or unavailable spatial values shall not be displayed as fabricated valid measurements.

### 16.7 Selected-Target Visualization Contract

When a perception-level target is selected, the visualization shall distinguish that object from other detections.

The visually identified target shall match the object for which:

`selected_target = true`

in the authoritative target-selection and controller-ready records.

No more than one target shall be visually represented as selected for a frame.

When no valid target exists, the visualization shall not fabricate or highlight a selected object.

### 16.8 Mechanical-Arm Reference Visualization Contract

When arm-to-object distance is visualized, the defined mechanical-arm reference used for the distance calculation shall also be identifiable.

The visualization shall use the same authoritative arm-reference metadata used by the Spatial-Distance Interface.

It shall not display an arbitrary graphical arm point that differs from the calculation reference.

### 16.9 Scene and Frame Consistency Contract

All information combined into a visualization shall correspond to the same intended scene and frame unless the visualization explicitly represents a comparison across frames.

A standard perception visualization shall not combine:

- RGB from one frame
- Depth from another frame
- Detection results from another frame
- Spatial results from another frame

without explicitly identifying such a diagnostic comparison.

### 16.10 Validity and Diagnostic Contract

Visualization may expose applicable validity and diagnostic information such as:

- Invalid detection
- Missing mask
- Invalid range
- Invalid camera-frame XYZ
- Transformation failure
- Unavailable arm-base XYZ
- Invalid distance
- `NO_VALID_TARGET`
- Processing failure

Diagnostic overlays shall help explain system state but shall not redefine authoritative validity.

### 16.11 Evaluation Visualization Contract

When evaluation information is available, visualization may display prediction-versus-ground-truth comparisons.

Such visualization shall keep predicted and ground-truth quantities distinguishable.

Applicable displays may include:

- Predicted versus ground-truth masks
- Predicted versus ground-truth positions
- Spatial error annotations
- Distance error annotations
- Failure-case inspection

Evaluation visualization shall not feed ground-truth information back into the prediction path.

### 16.12 Visualization Independence Contract

Core perception processing shall not depend on visualization output.

The perception pipeline shall remain able to produce authoritative controller-ready and evaluation records when visualization is disabled.

Visualization failure shall not modify otherwise valid perception results.

### 16.13 Failure Behavior

If visualization generation fails:

- The visualization failure shall be reported separately from perception validity.
- Existing perception outputs shall remain unchanged.
- Controller-ready output shall remain available when its own processing succeeded.
- Evaluation records shall remain available when their own processing succeeded.

A visualization failure shall not be interpreted as a perception failure unless the underlying authoritative data also failed.

## 17. Configuration Interface

The Configuration Interface provides documented values that influence SmartTruck MVP behavior without scattering tunable parameters throughout core processing logic.

### 17.1 Producer and Consumers

**Primary producer:**

- Configuration loading and validation subsystem

**Primary consumers:**

- Detection and instance-segmentation subsystem
- Depth-association subsystem
- Camera-frame spatial-reconstruction subsystem
- Coordinate-transformation subsystem
- Spatial-distance subsystem
- Perception-level target-selection subsystem
- Synthetic-data generation subsystem
- Controller-ready output subsystem where schema-related configuration applies
- Evaluation subsystem
- Visualization and diagnostic subsystem where presentation configuration applies

### 17.2 Interface Purpose

The interface shall provide enough information to:

- Centralize materially relevant tunable values
- Keep configuration separate from core processing logic where practical
- Make behavior-affecting thresholds reviewable
- Preserve coordinate-frame and unit configuration
- Preserve camera references
- Preserve target-selection parameters
- Preserve dataset and output paths
- Preserve synthetic lighting references
- Support reproducibility
- Support configuration validation before dependent processing

### 17.3 Conceptual Configuration Record

Configuration may contain or reference fields such as:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `configuration_id` | String identifier | Required | Identifies the configuration set |
| `detection_confidence_threshold` | Floating-point threshold | Optional when configurable | Minimum accepted detection-confidence criterion |
| `depth_validity_parameters` | Structured configuration | Optional when configurable | Defines applicable depth-validity criteria |
| `camera_configuration_ref` | Configuration reference | Required when camera processing depends on configured metadata | Identifies camera-related configuration |
| `camera_frame_id` | String identifier | Required when configured | Identifies the camera coordinate frame |
| `arm_base_frame_id` | String identifier | Required when configured | Identifies the arm-base coordinate frame |
| `spatial_unit` | Unit identifier | Required when configured | Defines the configured physical spatial unit |
| `target_selection_parameters` | Structured configuration | Required when selection behavior is configurable | Defines documented target-selection behavior |
| `dataset_path` | Path or resource reference | Optional | Identifies dataset location |
| `output_path` | Path or resource reference | Optional | Identifies output location |
| `lighting_configuration_ref` | Configuration reference | Required for controlled synthetic generation where applicable | Identifies nominal or varied lighting configuration |
| `evaluation_configuration_ref` | Configuration reference | Optional | Identifies evaluation-specific configuration |
| `configuration_validity` | Validity state | Required | Indicates whether required configuration is valid |
| `error` | Error record | Optional | Describes configuration validation failure |

Exact implementation field names may differ if the same semantics remain explicit.

### 17.4 Detection Configuration Contract

Detection-related configuration may include applicable:

- Confidence thresholds
- Model references
- Supported class configuration
- Other documented inference parameters that materially affect behavior

Thresholds used for acceptance or filtering shall be identifiable through configuration or equivalent documented constants.

Detection behavior shall not depend on unexplained numeric literals scattered through processing code.

### 17.5 Depth Configuration Contract

Depth-processing configuration may include applicable:

- Valid depth range
- Invalid-value handling criteria
- Minimum valid depth coverage
- Representative-range calculation parameters

Only parameters actually required by approved processing behavior shall be introduced.

A configurable threshold shall not silently redefine the meaning of representative range or depth validity.

### 17.6 Coordinate and Unit Configuration Contract

Coordinate-related configuration may include applicable:

- Camera-frame identifier
- Arm-base-frame identifier
- Measurement units
- Camera calibration reference
- Transformation reference

Coordinate-frame names and units shall remain consistent with `coordinate_systems.md`.

Configuration shall not override spatial conventions in a way that creates contradictory frame or unit semantics.

### 17.7 Target-Selection Configuration Contract

Target-selection behavior shall be driven by documented configuration when applicable.

Configuration may define:

- Candidate-validity thresholds
- Local workspace criteria
- Ranking parameters
- Selection-rule identifier

The same input data and the same target-selection configuration shall produce the same documented ranking and selection result.

Configuration shall not introduce hidden reachability, inverse-kinematics, motion-planning, grasp, or actuator criteria into perception-level selection.

### 17.8 Synthetic-Generation Configuration Contract

Synthetic-generation configuration may include applicable:

- Scene parameters
- Camera configuration
- Object-placement configuration
- Random seed
- Lighting configuration
- Dataset partition configuration
- Output paths

Configuration used to generate controlled synthetic samples shall remain identifiable for reproducibility.

### 17.9 Evaluation Configuration Contract

Evaluation configuration may include applicable:

- Dataset or partition reference
- Prediction-to-ground-truth matching parameters
- Metric configuration
- Spatial tolerances
- Reporting configuration

Configuration changes that materially affect reported results shall remain identifiable in evaluation evidence.

### 17.10 Path Configuration Contract

Dataset and output paths may be configured rather than embedded directly in processing logic.

Path configuration shall:

- Preserve clear resource purpose
- Be validated where required
- Avoid assuming one developer-specific absolute path
- Support the portability requirements of the MVP where practical

Path values are configuration concerns and shall not change the semantic meaning of the data they reference.

### 17.11 Documented Constants

Some values may remain implementation constants when they are not reasonably tunable or when configuration would add unnecessary complexity.

A behavior-affecting hard-coded constant shall be:

- Intentional
- Documented
- Clearly named
- Reviewable
- Consistent with approved requirements and architecture

Configuration infrastructure shall not be expanded merely to avoid every constant.

### 17.12 Configuration Validation Contract

Required configuration shall be validated before dependent processing treats results as valid.

Validation may include applicable checks for:

- Required field presence
- Threshold ranges
- Supported units
- Known coordinate-frame identifiers
- Valid camera references
- Valid transformation references
- Valid paths
- Valid selection-rule references
- Valid lighting references

Invalid configuration shall produce an explicit configuration error or invalid state.

The system shall not silently substitute undocumented defaults that materially change behavior.

### 17.13 Configuration Traceability Contract

Where configuration materially affects a result, the corresponding processing, evaluation, or synthetic-generation record should preserve enough information to identify the configuration used.

Traceability may use:

- `configuration_id`
- Configuration file reference
- Configuration version
- Experiment reference
- Evaluation reference

Exact persistence mechanisms may be selected during implementation.

### 17.14 Configuration Implementation Boundary

Phase 3 defines configuration semantics and responsibilities only.

It does not require a specific:

- File format
- Configuration library
- Command-line parser
- Environment-variable system
- Dependency-injection framework

The implementation shall prefer the simplest mechanism that preserves clarity, validation, reproducibility, and separation from core processing logic.

## 18. Validity, Error, and Unavailable-Value Semantics

Validity, error, and unavailable-value information are first-class interface data in the SmartTruck MVP.

A processing stage shall not hide a failure or convert invalid upstream information into an apparently valid downstream result.

### 18.1 Common Validity States

Interfaces shall support semantic states sufficient to distinguish:

- `valid` — required conditions are satisfied and the value may be used for its documented purpose
- `uncertain` — a value exists but carries documented degraded confidence or uncertainty
- `invalid` — processing determined that the value shall not be treated as valid
- `unavailable` — the value could not be produced or was not provided
- `not_applicable` — the field does not apply to the current record
- `processing_failure` — processing failed before a usable result could be produced

The exact serialized vocabulary may be refined during implementation, but these semantic distinctions shall remain preserved.

### 18.2 Value-and-Validity Contract

A numeric or structured result whose usability can vary shall preserve enough information to distinguish:

- The value itself
- Whether the value is valid
- Why it is invalid or unavailable when explanation is required

A numeric value shall not be considered valid merely because a field is populated.

### 18.3 Unavailable-Value Contract

Invalid or unavailable physical measurements shall not be replaced by fabricated numeric substitutes.

For example:

- Missing range shall not become `0`
- Invalid XYZ shall not become `[0, 0, 0]`
- Failed arm-distance calculation shall not become `0`

Implementation may use:

- `null`
- Optional values
- Explicit validity fields
- Structured result objects

provided valid measurements remain unambiguously distinguishable from unavailable ones.

### 18.4 Machine-Readable Error Contract

Processing failures shall produce clear machine-readable error or status information.

An applicable error record shall preserve information such as:

| Field | Semantic Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `error_code` | String or enumerated identifier | Required | Identifies the error category |
| `processing_stage` | String or enumerated identifier | Required | Identifies the subsystem or stage where the error occurred |
| `scene_id` | String identifier | Required when scene context exists | Identifies the affected scene |
| `frame_id` | String identifier | Required when frame context exists | Identifies the affected frame |
| `detection_id` | String identifier | Optional | Identifies the affected object-level detection when applicable |
| `message` | Human-readable string | Required | Provides diagnostic explanation |
| `affected_field` | Field identifier | Optional | Identifies the affected interface value when useful |
| `severity` | Enumerated status | Optional | Distinguishes recoverable or fatal conditions when implemented |

Exact implementation field names may differ if the same semantics remain explicit.

### 18.5 Error Context Contract

Error information shall preserve sufficient context for debugging and later failure analysis.

At minimum, applicable processing errors should identify:

- Processing stage
- Scene identifier
- Frame identifier
- Error type or code
- Human-readable diagnostic message

Object-level failures should additionally preserve the affected `detection_id` where available.

### 18.6 Partial-Result Preservation Contract

When a failure affects only one object or one downstream quantity, valid unaffected results should be preserved when doing so cannot create misleading output.

For example:

- One object with invalid depth may remain spatially invalid.
- Other objects with valid depth may continue through spatial processing.
- Valid detection information for the failed object may remain available for diagnostics and evaluation.

Partial-result preservation shall not allow invalid dependent values to be represented as valid.

### 18.7 Object-Level Failure Propagation

An object-level failure shall invalidate only the downstream quantities that depend on the failed information, unless the failure affects shared frame-level data.

Conceptually:

```text
invalid range
    ↓
invalid camera-frame XYZ
    ↓
invalid arm-base XYZ
    ↓
invalid dependent distance
    ↓
not a valid target candidate
```

Independent information such as the original detection record may remain valid.

### 18.8 Frame-Level Fatal Failure Contract

When a required frame-level input fails validation and prevents reliable interpretation of the scene, downstream spatial processing for that frame shall stop.

Fatal frame-level conditions may include applicable:

- Missing required camera metadata
- Unsynchronized RGB and depth observations
- Invalid required coordinate-frame metadata
- Other input failures that prevent reliable spatial interpretation

When such a failure occurs, the affected frame shall not proceed through:

- Valid XYZ reconstruction
- Coordinate transformation
- Dependent distance calculation
- Perception-level target selection

The controller-ready output shall preserve the applicable failure status.

### 18.9 Target-Selection Protection Contract

An object with invalid required spatial data shall not be considered a valid target candidate.

This includes applicable failures involving:

- Invalid representative range
- Invalid camera-frame XYZ
- Failed coordinate transformation
- Invalid arm-base XYZ
- Missing required arm-reference data
- Invalid required distance

Invalid objects shall not become selected targets merely because other fields remain populated.

### 18.10 Independent Validity Dimensions

Different interface quantities shall preserve independent validity where their required inputs differ.

For example:

- Detection may be valid while range is unavailable.
- Camera-frame XYZ may be valid while arm-base transformation fails.
- Camera distance may be valid while arm distance is unavailable.
- Detection and segmentation evaluation may remain valid while arm-relative spatial evaluation is excluded.

The architecture shall avoid collapsing all object state into one overly broad success/failure flag.

### 18.11 Processing Failure Versus Valid Negative Outcome

A processing failure shall remain distinguishable from a valid outcome in which no object satisfies a criterion.

In particular:

- `NO_VALID_TARGET` is a valid target-selection outcome.
- Target-selection processing failure is an error condition.

Similarly, a frame containing no supported detected objects is not equivalent to an input-validation failure.

### 18.12 Error Propagation Contract

Errors shall propagate according to dependency rather than by blindly copying one failure status to every downstream field.

A downstream result may be valid only when all inputs required for that result are valid.

A failed upstream quantity shall cause dependent outputs to become invalid or unavailable while unrelated valid results may continue where permitted.

### 18.13 Controller-Output Error Semantics

Controller-ready JSON shall preserve applicable:

- Frame-level processing status
- Object-level validity state
- Unavailable spatial fields
- Transformation failure
- Distance failure
- Target-selection status
- Error context

Controller output shall not hide internal failure by emitting apparently complete but fabricated spatial records.

### 18.14 Evaluation Error Semantics

Evaluation shall distinguish:

- Invalid prediction
- Missing prediction value
- Invalid ground truth
- Missing ground truth
- Incompatible coordinate frames
- Unmatched prediction
- Unmatched ground-truth object
- Excluded comparison
- Evaluation-processing failure

Unavailable measurements shall remain missing rather than receive artificial values.

Valid unaffected metrics may still be calculated when their required inputs remain valid.

### 18.15 Visualization Error Semantics

Visualization may display validity and error information for review.

Visualization failure shall remain separate from authoritative perception validity.

A visualization component shall not alter a valid perception result because an overlay or diagnostic rendering failed.

### 18.16 Error-Recovery Boundary

Phase 3 defines error semantics and propagation rules rather than implementation-specific recovery algorithms.

Implementation may later define controlled recovery behavior where justified, provided it does not:

- Fabricate measurements
- Hide failures
- Violate spatial validity rules
- Reintroduce invalid objects into target selection
- Circumvent fatal input-validation boundaries

## 19. Interface Verification

Interface verification shall confirm that the Phase 3 contracts are sufficiently explicit, internally consistent, traceable to approved requirements, and suitable to guide later implementation and testing.

Because this document defines architecture rather than executable software, Phase 3 verification relies primarily on inspection, traceability, consistency review, schema review, and controlled interface walkthroughs.

### 19.1 Verification Objectives

Interface review shall confirm that:

- Every major MVP subsystem boundary has a defined information contract.
- Producers and consumers are identifiable.
- Required and optional information is distinguishable.
- Data types are defined at an appropriate semantic level.
- Scene, frame, and object traceability is preserved.
- Coordinate frames are explicit for spatial quantities.
- Measurement units are explicit.
- Camera-frame and arm-base-frame positions remain distinguishable.
- Representative range is not confused with complete physical dimensions.
- Instance masks remain the authoritative boundary for depth association.
- Invalid and unavailable values cannot be mistaken for valid measurements.
- Failure propagation follows data dependencies.
- Partial valid results may be preserved without creating misleading spatial output.
- Fatal frame-level input failures stop dependent spatial processing.
- Invalid objects cannot enter target selection.
- `NO_VALID_TARGET` remains distinguishable from processing failure.
- Controller-ready output remains independent of robot-control implementation.
- Synthetic ground truth remains separated from the prediction path.
- Evaluation handles missing, unmatched, incomplete, and incompatible records explicitly.
- Visualization remains observational rather than authoritative.
- Configuration remains separable from core processing logic.

### 19.2 Interface Verification Methods

Applicable Phase 3 verification methods include:

| Method | Purpose |
| --- | --- |
| Document inspection | Confirm required interface semantics are explicitly defined |
| Requirement traceability | Confirm approved requirements map to appropriate interfaces |
| Decision consistency review | Confirm contracts do not contradict approved engineering decisions |
| Producer-consumer walkthrough | Confirm data can pass between subsystem boundaries without hidden assumptions |
| Spatial-semantics review | Confirm coordinate frames, units, range meaning, and transformation direction are explicit |
| Failure-path walkthrough | Confirm invalid upstream information produces correct downstream invalid or unavailable state |
| Partial-result walkthrough | Confirm unaffected object-level results may remain valid when appropriate |
| Controller-schema review | Confirm required controller-facing fields and status behavior are represented |
| Ground-truth separation review | Confirm Blender answer data remains outside the normal prediction path |
| Evaluation-path walkthrough | Confirm valid, invalid, missing, unmatched, and excluded evaluation cases are representable |
| Scope-boundary review | Confirm robotics-control responsibilities remain outside the perception interface |

### 19.3 Required Interface Walkthroughs

Before this artifact is considered complete, representative walkthroughs shall cover at least:

1. A fully valid synthetic frame with multiple detected objects and one selected target.
2. A valid frame with detections but no valid target.
3. A frame with no supported detected objects.
4. An object with invalid or insufficient mask-associated depth.
5. An object with valid camera-frame XYZ but failed camera-to-arm transformation.
6. A frame-level fatal input-validation failure.
7. Multiple objects where one object fails while another remains valid.
8. Controller-ready output containing unavailable spatial values.
9. Synthetic prediction-to-ground-truth evaluation with valid matching.
10. Evaluation with unmatched predictions and ground-truth objects.
11. Evaluation with incompatible coordinate frames.
12. Evaluation with incomplete prediction data.

These walkthroughs verify interface semantics only and do not substitute for later executable tests or quantitative evaluation.

### 19.4 Controller-Ready Schema Verification

The controller-facing schema shall later be verified using representative JSON records.

Verification shall confirm applicable:

- Required top-level fields
- Scene and frame identifiers
- One object record per detected object
- Required object fields
- Data types
- Coordinate-frame identifiers
- Measurement units
- Validity representation
- Unavailable-value behavior
- Target-candidate state
- Selected-target consistency
- Overall processing status
- Error representation

The schema shall reject or report materially inconsistent controller records rather than silently accepting ambiguous spatial data.

### 19.5 Spatial Interface Verification

Spatial interface verification shall confirm that:

- `representative_range` has explicit visible-object range meaning.
- `position_camera` is explicitly camera-frame XYZ.
- `position_arm_base` is explicitly arm-base-frame XYZ.
- Transformation direction is explicit.
- Transformation metadata is traceable.
- Position and distance units are known.
- Camera-distance and arm-distance references are defined.
- Spatial calculations cannot silently combine incompatible coordinate frames.

Detailed axis and transformation conventions shall additionally be verified against `coordinate_systems.md`.

### 19.6 Error and Validity Verification

Failure-path inspection shall confirm that:

- Invalid depth cannot produce valid range.
- Invalid range cannot produce valid camera-frame XYZ.
- Invalid camera-frame XYZ cannot produce valid arm-base XYZ.
- Failed transformation cannot produce valid arm-relative distance.
- Required invalid spatial data prevents target candidacy.
- Missing physical measurements remain unavailable rather than becoming artificial zeros.
- Independent valid results remain available where safe.
- Fatal frame-level failures stop dependent spatial processing.

### 19.7 Ground-Truth and Evaluation Verification

Evaluation-interface review shall confirm that:

- Prediction records remain separate from ground-truth records.
- Scene and frame association is preserved.
- Prediction-to-ground-truth matching is explicit.
- Unmatched predictions can be represented as applicable false positives.
- Unmatched ground-truth objects can be represented as applicable false negatives.
- Missing or invalid ground truth can be excluded with a recorded reason.
- Incompatible coordinate frames prevent spatial-error calculation.
- Incomplete predictions may still contribute to unaffected valid metrics.
- Evaluation failures do not modify authoritative predictions.

### 19.8 Requirement-to-Evidence Traceability

In accordance with `NFR-TEST-03`, later implementation shall maintain traceability between implemented Must requirements and applicable verification evidence.

Verification evidence may include:

- Automated tests
- Controlled experiments
- Inspection records
- Evaluation results
- Demonstration evidence

Phase 3 shall prepare this traceability by mapping architecture-driving requirements to interfaces and planned verification methods in `architecture_traceability.md`.

Executable evidence is not required to exist merely because an interface is defined in this Phase 3 artifact.

### 19.9 Artifact Completion Checks

Before `interface_contracts.md` is committed as complete, checks shall include:

- Review for unresolved `TODO`, `TBD`, `FIXME`, or placeholder content
- Review for undefined interface terms
- Review for contradictory required or optional field semantics
- Review for ambiguous coordinate-frame statements
- Review for ambiguous measurement units
- Review for fabricated unavailable-value behavior
- Review for hidden robotics-control scope
- Review for accidental prediction dependence on Blender ground truth
- Review for unsupported performance, safety, or physical-operation claims
- Review for employer-specific or proprietary public-facing content
- Verification that referenced FR, NFR, and DEC identifiers resolve
- Git diff inspection
- `git diff --check`

### 19.10 Verification Boundary

Passing Phase 3 interface verification does not demonstrate that the SmartTruck perception pipeline functions correctly.

It demonstrates that the interfaces are sufficiently defined, traceable, internally consistent, and bounded to support controlled implementation and later executable verification.

## 20. Phase 3 Interface Status

This interface-contract artifact is structurally complete for Phase 3 architecture work.

It defines the conceptual software and data contracts required to connect the approved SmartTruck MVP subsystems while preserving:

- Explicit subsystem boundaries
- Producer-consumer responsibilities
- Scene, frame, and object identity
- Coordinate-frame and measurement-unit semantics
- Validity, uncertainty, error, and unavailable-value behavior
- Controller-ready output separation from physical robot control
- Synthetic ground-truth separation from prediction
- Evaluation and visualization boundaries
- Configuration responsibilities
- Requirement-to-verification traceability preparation

This document does not authorize implementation.

Phase 3 remains in progress until the remaining architecture artifacts are completed and the Phase 3 gate is reviewed.

Remaining Phase 3 artifacts include:

- `coordinate_systems.md`
- `architecture_traceability.md`
- `phase_gate.md`

Implementation may begin only after the applicable Phase 3 architecture gate is approved.
