# SmartTruck Coordinate Systems and Spatial Conventions

## Document Control

| Field    | Value                                              |
| -------- | -------------------------------------------------- |
| Project  | SmartTruck Unloading System                        |
| Phase    | Phase 3 — System Architecture and Interface Design |
| Document | Coordinate Systems and Spatial Conventions         |
| Version  | 0.1                                                |
| Status   | Draft                                              |
| Date     | 2026-08-12                                         |
| Owner    | Tewodros Asrat                                     |

## 1. Purpose

This document defines the authoritative coordinate-system and spatial conventions for the SmartTruck MVP.

Its purpose is to ensure that every spatial quantity used by perception, transformation, controller-ready output, synthetic ground truth, evaluation, and visualization has an explicit and consistent meaning.

This document defines:

- Image and pixel-coordinate conventions
- Camera coordinate-frame conventions
- Mechanical-arm base coordinate-frame conventions
- Synthetic-world and Blender coordinate relationships
- Frame identifiers
- Axis orientation and handedness
- Physical measurement units
- Camera intrinsic parameters and back-projection semantics
- Camera-to-arm-base transformation relationships
- Transformation direction, notation, and representation
- Ground-truth coordinate conventions
- Spatial metadata and traceability requirements
- Validity and failure behavior for spatial data

The conventions defined here shall govern Phase 3 spatial interfaces and later implementation.

Other SmartTruck artifacts shall reference these conventions rather than silently introducing alternative coordinate-frame, axis, unit, or transformation definitions.

## 2. Scope

This document covers the spatial conventions required by the SmartTruck perception MVP from image-space observation through controller-ready arm-relative spatial output and synthetic evaluation.

### 2.1 In Scope

The coordinate-system design includes:

- Image and pixel coordinates used for RGB-D observations
- Camera coordinate-frame definition
- Mechanical-arm base coordinate-frame definition
- Synthetic-world and Blender frame relationships
- Stable coordinate-frame identifiers
- Axis orientation
- Coordinate-system handedness
- Physical measurement units
- Depth and representative-range units
- XYZ-position units
- Distance units
- Camera intrinsic calibration semantics
- RGB-D back-projection conventions
- Camera-to-arm-base extrinsic transformation
- Source-to-destination transformation direction
- Transformation notation and representation
- Arm-reference spatial meaning
- Frame and unit metadata
- Ground-truth spatial conventions
- Prediction-to-ground-truth frame compatibility
- Spatial validity and transformation-failure behavior

### 2.2 Spatial Processing Boundary

The spatial path governed by this document is conceptually:

```text
image-space observation
        ↓
mask-associated representative range
        ↓
camera-frame representative XYZ
        ↓
camera-to-arm-base transformation
        ↓
arm-base-frame representative XYZ
        ↓
compatible-frame distance calculations
        ↓
controller-ready spatial output
```

Each transition shall preserve explicit frame, unit, validity, and traceability information.

### 2.3 Synthetic Evaluation Boundary

Blender may provide authoritative:

- Camera pose
- Camera intrinsic metadata
- Mechanical-arm base pose
- Object pose
- Object dimensions
- Coordinate-system metadata
- Transformation relationships

for controlled synthetic generation and evaluation.

Ground-truth spatial values shall remain distinguishable from predicted spatial values.

Ground-truth data shall not silently replace perception-derived measurements in the normal prediction path.

### 2.4 Out of Scope

This document does not define:

- Robotic reachability
- Inverse kinematics
- Collision checking
- Motion planning
- Grasp planning
- Actuator control
- Manipulator joint-coordinate conventions
- Tool-center-point control
- Full hidden-surface reconstruction
- Complete physical package-dimension recovery
- Hardware calibration procedures
- Production robot calibration workflows
- Industrial metrology certification

Those responsibilities may require additional coordinate frames or calibration procedures in future phases.

### 2.5 Phase Boundary

This document defines architecture-level spatial conventions only.

It does not implement:

- Back-projection code
- Transformation libraries
- Calibration software
- Distance calculations
- Blender export scripts
- Runtime frame-management infrastructure

Implementation begins only after the applicable Phase 3 architecture gate is approved.

## 3. Governing Requirements and Decisions

The spatial conventions in this document are derived from the approved Phase 2 requirements and engineering decisions.

### 3.1 Governing Functional Requirements

The primary governing functional requirements are:

- `FR-DEPTH-03` — Calculate Representative Object Range
- `FR-DEPTH-05` — Preserve Depth Units
- `FR-GEO-01` — Calculate Camera-Frame Object XYZ Position
- `FR-GEO-02` — Identify Camera-Frame XYZ Coordinates
- `FR-GEO-03` — Back-Project RGB-D Measurements Into the Camera Frame
- `FR-GEO-04` — Report XYZ Measurement Units
- `FR-GEO-05` — Reject Spatial Calculation When Required Geometry Inputs Are Invalid
- `FR-TRANS-01` — Transform Camera-Frame Position Into the Arm-Base Frame
- `FR-TRANS-02` — Validate Transformation Data
- `FR-TRANS-03` — Preserve Coordinate-Frame Traceability
- `FR-TRANS-04` — Report Transformation Failure
- `FR-DIST-01` — Calculate Camera-to-Object Distance
- `FR-DIST-02` — Calculate Arm-to-Object Distance
- `FR-DIST-03` — Report Distance Units
- `FR-DIST-04` — Reject Distance Calculation for Invalid Spatial Data

Together, these requirements establish that:

- Representative range describes camera-to-visible-object range rather than complete package depth.
- Initially reconstructed XYZ positions are expressed explicitly in the camera coordinate frame.
- RGB-D back-projection uses documented camera intrinsic calibration.
- Camera-frame positions are transformed explicitly into the mechanical-arm base frame.
- Transformation metadata is validated and traceable.
- Spatial values preserve explicit units.
- Distance calculations use compatible coordinate frames.
- Invalid spatial inputs shall not produce apparently valid downstream measurements.

### 3.2 Governing Non-Functional Requirement

`NFR-QUAL-02` requires explicit and consistent coordinate-frame identifiers and measurement units throughout:

- Spatial calculations
- Interfaces
- Logs
- Tests
- Controller-ready outputs

It additionally requires the implementation to:

- Identify the coordinate frame associated with spatial values.
- Document measurement units used by each interface.
- Perform unit conversions explicitly when required.
- Avoid undocumented assumptions about axis orientation or units.
- Preserve camera-frame and arm-base-frame values as distinguishable quantities.

### 3.3 Governing Engineering Decisions

The primary spatial decisions are:

- `DEC-006` — Distinguish object range from full physical package dimensions
- `DEC-007` — Focus MVP spatial outputs on visible and measurable geometry
- `DEC-008` — Make camera-to-arm coordinate transformation explicit
- `DEC-009` — Keep robotic reachability outside the perception subsystem
- `DEC-016` — Define representative object range as Euclidean camera-to-visible-object range

These decisions require the coordinate-system architecture to preserve the distinction between:

- Visible-surface range and complete object dimensions
- Camera-frame position and arm-base-frame position
- Perception-derived spatial validity and robotic reachability

### 3.4 Conflict Resolution

If a spatial convention in this document conflicts with an approved requirement or decision, the approved requirement or decision takes precedence.

Any required change to an approved spatial interpretation shall be recorded through the Engineering OS decision process rather than introduced silently in implementation.

## 4. Spatial Convention Principles

The SmartTruck MVP shall apply the following principles to every spatial quantity and transformation.

### 4.1 Explicit Coordinate Frames

Every spatial position shall identify the coordinate frame in which it is expressed.

A generic unlabeled XYZ value shall not be treated as sufficient for controller output, evaluation, logging, or verification.

### 4.2 Distinct Spatial Quantities

Camera-frame and arm-base-frame positions represent the same intended object reference expressed in different coordinate frames.

They shall remain distinct values:

- `position_camera`
- `position_arm_base`

A transformed value shall not overwrite or obscure the semantic identity of its source value.

### 4.3 Explicit Axis Meaning

Each coordinate frame shall define:

- Origin
- Positive X-axis direction
- Positive Y-axis direction
- Positive Z-axis direction
- Handedness

Axis orientation shall not be inferred from software defaults.

### 4.4 Explicit Measurement Units

Every physical spatial value shall have a known measurement unit.

This applies to:

- Representative range
- XYZ position
- Translation components
- Camera-to-object distance
- Arm-to-object distance
- Ground-truth spatial quantities

Unit conversion, when required, shall be explicit.

### 4.5 No Silent Frame Conversion

Coordinates expressed in different frames shall not be directly compared, subtracted, or combined without an explicit transformation establishing compatibility.

A transformation shall identify:

- Source frame
- Destination frame
- Transformation used
- Direction
- Validity

### 4.6 Preserve Spatial Meaning Through Transformation

Coordinate transformation changes the coordinate representation of a spatial point.

It shall not change the intended physical point represented by that value.

For example, `position_camera` and the corresponding valid `position_arm_base` shall represent the same representative visible-object position expressed in different frames.

### 4.7 Separate Range From Physical Dimensions

`representative_range` shall describe camera-to-visible-object range used for spatial reconstruction.

It shall not be interpreted as:

- Package length
- Package width
- Complete package depth
- Hidden-surface geometry

Known Blender dimensions remain ground-truth metadata rather than automatically becoming perception predictions.

### 4.8 Visible and Measurable Geometry

The primary spatial representation shall describe geometry supported by visible RGB-D observations.

The MVP shall not infer hidden geometry merely to produce complete object coordinates or dimensions.

### 4.9 Prediction and Ground Truth Remain Distinct

Predicted spatial values and Blender-authoritative ground-truth values shall remain separately identifiable even when expressed in the same coordinate frame and unit.

Ground truth may validate a prediction but shall not silently replace it.

### 4.10 Transformation Traceability

Every camera-to-arm-base transformation used for a reported spatial value shall be traceable to the applicable transformation metadata.

Transformation traceability shall be sufficient to determine:

- Which transformation was used
- Its source frame
- Its destination frame
- The applicable scene or configuration
- Whether the transformation was valid

### 4.11 Validity Follows Dependency

A downstream spatial result may be valid only when all spatial inputs required to produce it are valid.

For example:

- Invalid representative range prevents valid camera-frame XYZ.
- Invalid camera-frame XYZ prevents valid arm-base transformation.
- Invalid transformation prevents valid dependent arm-relative distance.

Independent upstream results may remain valid when appropriate.

### 4.12 Robotics-Control Independence

Arm-base coordinates provide a mechanically meaningful reference for future controller integration.

They shall not be interpreted as proof of:

- Reachability
- Collision-free access
- Inverse-kinematics feasibility
- Grasp feasibility
- Safe actuator execution

Those properties remain outside the current perception coordinate-system design.

## 5. Coordinate-Frame Registry

The SmartTruck MVP shall use an explicit registry of coordinate-frame identifiers so that spatial values cannot be confused with synchronized observation identifiers.

### 5.1 Observation Frame Identifier Versus Coordinate Frame

`frame_id` identifies one synchronized observation within a scene.

It is not a coordinate-system definition.

For example:

- `frame_id` identifies which RGB-D observation was processed.
- `camera_frame_id` identifies the coordinate frame in which `position_camera` is expressed.
- `arm_base_frame_id` identifies the coordinate frame in which `position_arm_base` is expressed.

These identifiers shall not be used interchangeably.

### 5.2 Required MVP Coordinate Frames

The current MVP requires at least the following coordinate frames:

| Conceptual Identifier | Coordinate Frame | Purpose |
| --- | --- | --- |
| `camera_frame_id` | Camera frame | Represents reconstructed camera-relative XYZ positions |
| `arm_base_frame_id` | Mechanical-arm base frame | Represents controller-facing arm-relative XYZ positions |
| `world_frame_id` | Synthetic world frame | Provides an authoritative common reference for Blender scene metadata and transformation validation |

The exact serialized identifier strings shall be configured or documented consistently during implementation.

### 5.3 Camera Coordinate-Frame Identifier

`camera_frame_id` shall identify the camera coordinate frame associated with:

- RGB-D back-projection
- `position_camera`
- Camera-relative distance calculations
- Camera-frame ground-truth comparison

A camera-frame position shall not be reported as valid without an unambiguous camera-frame identifier.

### 5.4 Mechanical-Arm Base Coordinate-Frame Identifier

`arm_base_frame_id` shall identify the mechanical-arm base coordinate frame associated with:

- `position_arm_base`
- Arm-relative distance calculations
- Controller-facing spatial output
- Arm-base-frame ground-truth comparison

The arm-base frame shall remain distinct from:

- Camera frame
- Synthetic world frame
- Observation `frame_id`

### 5.5 Synthetic World Coordinate-Frame Identifier

`world_frame_id` shall identify the authoritative synthetic world reference used by Blender for controlled scene metadata and transformation validation.

The synthetic world frame may be used to relate:

- Camera pose
- Mechanical-arm base pose
- Object pose
- Ground-truth spatial values

Normal perception output shall not require controller consumers to use world-frame coordinates unless an approved interface explicitly introduces them.

### 5.6 Source and Destination Frame Identifiers

Transformation records shall preserve:

- `source_frame_id`
- `destination_frame_id`

For the primary MVP perception transformation:

- `source_frame_id` shall identify the applicable camera frame.
- `destination_frame_id` shall identify the applicable mechanical-arm base frame.

These identifiers shall agree with the spatial quantities supplied to and produced by the transformation.

### 5.7 Frame Identifier Stability

A coordinate-frame identifier shall have one documented spatial meaning within an applicable configuration or dataset.

The same identifier shall not silently change:

- Origin
- Axis orientation
- Handedness
- Physical meaning

If any of these properties materially change, the resulting frame shall be represented as a different documented frame or configuration.

### 5.8 Frame Registry Metadata

Each registered coordinate frame should preserve enough metadata to identify:

- Frame identifier
- Frame purpose
- Origin definition
- Positive axis directions
- Handedness
- Measurement unit
- Parent or related frame when applicable
- Transformation relationship when applicable
- Applicable configuration or scene scope

Detailed axis definitions for the camera, arm-base, and synthetic world frames are defined in later sections of this document.

## 6. Image and Pixel Coordinate Convention

The SmartTruck MVP shall use an explicit image-coordinate convention for RGB images, depth maps, instance masks, and image-space object measurements.

### 6.1 Image Coordinate Variables

Image-space locations shall use:

- `u` — horizontal pixel coordinate
- `v` — vertical pixel coordinate

The ordered image coordinate is:

`(u, v)`

Image coordinates shall not be represented ambiguously as spatial `X`, `Y`, or `Z` coordinates.

### 6.2 Image Origin

The image-coordinate origin shall be located at the center of the top-left pixel.

Therefore, the top-left pixel has coordinate:

`(u, v) = (0, 0)`

### 6.3 Positive Image Axes

The image-coordinate directions shall be:

- Positive `u` — toward the right side of the image
- Positive `v` — toward the bottom of the image

This convention follows the image-array and computer-vision representation used by the MVP.

### 6.4 Pixel Units

Image-space coordinates shall use pixel units.

Pixel coordinates shall remain distinguishable from physical spatial measurements expressed in units such as meters.

A numeric image coordinate shall not be interpreted as a physical distance.

### 6.5 Image Bounds

For an image with:

- Width `W`
- Height `H`

valid integer pixel indices satisfy:

```text
0 <= u < W
0 <= v < H
```

Subpixel coordinates may be represented by floating-point values when required by calibration, projection, or interpolation.

### 6.6 RGB, Depth, and Mask Correspondence

For synchronized RGB-D processing, RGB images, depth maps, and instance masks used together shall refer to the same intended image-space sampling geometry.

A mask pixel at `(u, v)` shall identify the corresponding image-space location used to obtain the associated depth measurement.

If RGB and depth data originate from different native sensor geometries, any required registration shall occur explicitly before the aligned data are treated as sharing this pixel convention.

### 6.7 Instance-Mask Spatial Role

The instance mask shall define the authoritative image-space region used for object-depth association.

Depth samples used for one detected object shall be selected from pixel locations belonging to that object's instance mask.

Bounding-box coordinates may support visualization or diagnostics but shall not replace the instance mask as the primary depth-association region.

### 6.8 Image Coordinates Versus Camera Coordinates

Image coordinates `(u, v)` are two-dimensional pixel locations.

Camera-frame coordinates `(X_c, Y_c, Z_c)` are three-dimensional physical coordinates.

Conversion from image-space observation to camera-frame position requires:

- Valid image-space measurement
- Valid associated depth or range information
- Valid camera intrinsic calibration
- The documented back-projection convention defined later in this document

The system shall not treat `(u, v)` values directly as physical camera-frame coordinates.

### 6.9 Range-Semantics Boundary

This section defines image-coordinate geometry only.

It does not assume that `representative_range` is numerically identical to the camera-frame `Z_c` coordinate.

The relationship between the supplied depth/range measurement, the camera model, and reconstructed `(X_c, Y_c, Z_c)` shall be defined explicitly in Section 11.

## 7. Camera Coordinate Frame

The SmartTruck MVP shall use one explicit camera coordinate convention for RGB-D back-projection, camera-relative spatial output, distance calculation, and synthetic evaluation.

### 7.1 Camera-Frame Identifier

The camera coordinate frame shall be identified by the applicable:

`camera_frame_id`

Every valid `position_camera` value shall reference this frame identifier.

### 7.2 Camera-Frame Origin

The origin of the camera coordinate frame shall be the camera optical center.

Therefore:

```text
camera origin = (0, 0, 0)
```

represents the optical center from which camera-relative spatial measurements are defined.

### 7.3 Camera-Frame Axes

The SmartTruck camera coordinate frame shall use:

- Positive `X_c` — toward the right side of the image
- Positive `Y_c` — toward the bottom of the image
- Positive `Z_c` — forward from the camera into the observed scene

Conceptually:

```text
                 +Y_c
                  ↓
                  |
                  |
camera origin ----+----→ +X_c
                 /
                /
              +Z_c
        forward into scene
```

The diagram is conceptual only; the axis definitions above are authoritative.

### 7.4 Camera-Frame Handedness

The camera coordinate frame shall be right-handed.

Its axes shall satisfy the orientation relationship:

```text
+X_c × +Y_c = +Z_c
```

Axis handedness shall not be inferred from Blender, image-library, or rendering-engine defaults.

### 7.5 Relationship to Image Coordinates

The camera-frame transverse axes intentionally align with the image-coordinate directions defined in Section 6:

- Increasing image `u` corresponds to the positive `X_c` direction.
- Increasing image `v` corresponds to the positive `Y_c` direction.

This directional relationship does not mean that pixel coordinates and physical camera-frame coordinates have the same units or magnitude.

Image coordinates remain expressed in pixels.

Camera-frame coordinates remain expressed in physical spatial units.

### 7.6 Camera Optical Axis

The positive `Z_c` axis shall represent the forward optical-axis direction.

Objects located in front of the camera under the nominal camera model shall therefore have positive forward camera-frame depth.

A valid camera-frame reconstruction shall not silently use an opposite optical-axis convention.

### 7.7 Camera-Frame Position

A camera-frame object position shall be represented conceptually as:

```text
p_c = [X_c, Y_c, Z_c]
```

where:

- `X_c` is horizontal camera-relative position
- `Y_c` is vertical camera-relative position
- `Z_c` is forward camera-relative position

All three components shall use the same physical position unit.

### 7.8 Camera-Frame Position Semantics

`position_camera` shall represent the approved representative visible-object position reconstructed from RGB-D observations.

It shall not imply:

- Object center of mass
- Complete geometric center
- Hidden-surface center
- Full package reconstruction

unless a later explicitly documented representative-position method defines one of those meanings.

### 7.9 Camera Reference for Distance

For camera-to-object distance calculation, the camera reference point shall be the camera-frame origin unless another explicitly documented camera reference is introduced.

Camera-relative Euclidean distance shall therefore be based on a valid object position and the camera origin expressed in the same camera frame.

The exact distance calculation is an implementation concern, but its coordinate-frame interpretation shall remain consistent with this convention.

### 7.10 Camera-Frame Validity

A valid `position_camera` requires applicable:

- Valid image-space object measurement
- Valid mask-associated spatial measurement
- Valid camera intrinsic calibration
- Known `camera_frame_id`
- Known physical measurement unit
- Consistency with the axis convention defined in this section

If these required conditions are not satisfied, camera-frame XYZ shall not be represented as valid.

### 7.11 Synthetic Camera Compatibility

Blender camera data used for ground truth may originate in Blender-native coordinate conventions.

Before Blender-derived values are treated as SmartTruck camera-frame ground truth, they shall be converted explicitly into the camera convention defined in this section.

Blender-native camera axes shall not be assumed to be identical to the SmartTruck camera axes without an explicit conversion.

The Blender relationship is defined further in Section 9.

## 8. Mechanical-Arm Base Coordinate Frame

The SmartTruck MVP shall use an explicit mechanical-arm base coordinate frame as the primary controller-facing spatial reference.

### 8.1 Arm-Base Frame Identifier

The mechanical-arm base coordinate frame shall be identified by the applicable:

`arm_base_frame_id`

Every valid `position_arm_base` value shall reference this frame identifier.

### 8.2 Arm-Base Frame Origin

The origin of the arm-base coordinate frame shall be the configured mechanical-arm base reference point.

Conceptually:

```text
arm-base origin = (0, 0, 0)
```

This reference shall correspond to the same mechanical reference used by:

- Camera-to-arm-base transformation metadata
- Arm-relative spatial output
- Arm-to-object distance calculations
- Synthetic ground-truth validation

The origin shall not be moved implicitly between processing stages.

### 8.3 Arm-Base Axes

The SmartTruck arm-base coordinate frame shall use:

- Positive `X_a` — forward from the arm base into the nominal local manipulation workspace
- Positive `Y_a` — toward the left side of the local workspace relative to the positive `X_a` direction
- Positive `Z_a` — upward from the arm base

Conceptually:

```text
                  +Z_a
                   ↑
                   |
                   |
                   +------→ +X_a
                  /
                 /
              +Y_a
```

The diagram is conceptual only; the axis definitions above are authoritative.

### 8.4 Arm-Base Handedness

The arm-base coordinate frame shall be right-handed.

Its axes shall satisfy:

```text
+X_a × +Y_a = +Z_a
```

The frame shall not inherit undocumented axis orientation from Blender objects, CAD models, or future robotics libraries.

### 8.5 Arm-Base Position

An arm-base-frame object position shall be represented conceptually as:

```text
p_a = [X_a, Y_a, Z_a]
```

where all components use the same physical position unit.

`position_arm_base` shall represent the same intended representative visible-object position as `position_camera`, expressed in the arm-base coordinate frame.

### 8.6 Relationship to the Camera Frame

The camera and arm-base frames are distinct coordinate systems.

A valid camera-frame position shall become an arm-base-frame position only through the explicitly defined camera-to-arm-base transformation.

The system shall not assume that:

- Camera and arm-base origins coincide
- Camera and arm-base axes are parallel
- Camera and arm-base orientations are identical
- Camera-frame coordinates may be reused directly as arm-base coordinates

### 8.7 Arm Reference for Distance

For the current MVP, the default mechanical-arm reference used for arm-to-object distance shall be the arm-base origin.

Therefore, when the configured arm reference is the arm-base origin, arm-relative distance shall compare:

- The arm-base origin
- The valid `position_arm_base`

within the same coordinate frame and unit system.

If a later approved design uses a different mechanical reference point, that reference shall have its own explicit spatial metadata rather than being silently substituted for the arm-base origin.

### 8.8 Multiple-Arm Boundary

The current coordinate contract defines one applicable arm-base frame for a given spatial-processing configuration.

If future work introduces multiple independently referenced mechanical arms, each arm shall use a distinct coordinate-frame identifier and explicit transformation relationship.

Multiple arm frames shall not share one identifier if their origins or axis definitions differ.

### 8.9 Arm-Base Validity

A valid `position_arm_base` requires applicable:

- Valid `position_camera`
- Valid camera-to-arm-base transformation metadata
- Correct source and destination frame identifiers
- Compatible physical measurement units
- Known `arm_base_frame_id`
- Consistency with the axis convention defined in this section

If transformation data are missing, invalid, or incompatible, `position_arm_base` shall not be represented as valid.

### 8.10 Controller-Facing Meaning

The arm-base frame provides a spatial reference meaningful to a future mechanical controller.

A valid arm-base position indicates where the representative object point is located relative to the configured mechanical-arm base reference.

It does not establish:

- Reachability
- Inverse-kinematics feasibility
- Collision-free access
- Grasp feasibility
- Safe actuator execution

### 8.11 Synthetic Arm-Base Compatibility

Blender may represent the mechanical-arm base using Blender-native object and world transforms.

Before Blender-derived spatial values are treated as SmartTruck arm-base-frame ground truth, they shall be converted explicitly into the arm-base convention defined in this section.

Blender-native object axes shall not be assumed to match the SmartTruck arm-base axes without explicit validation or conversion.

The Blender relationship is defined further in Section 9.

## 9. Synthetic World and Blender Coordinate Conventions

Blender provides the authoritative synthetic scene geometry and pose metadata used for controlled SmartTruck evaluation.

Blender-native spatial data shall remain distinguishable from the SmartTruck camera and arm-base coordinate frames.

### 9.1 Synthetic World Frame

The synthetic world coordinate frame shall be identified by:

`world_frame_id`

For the current Blender-based MVP, this frame shall align with the Blender global world axes.

The world-frame axes shall therefore use:

- `X_w` — Blender global X axis
- `Y_w` — Blender global Y axis
- `Z_w` — Blender global Z axis

Positive `Z_w` shall represent the Blender global upward direction.

### 9.2 World-Frame Origin

The world-frame origin shall correspond to the configured Blender scene origin:

```text
world origin = (0, 0, 0)
```

The scene origin shall remain stable for a given generated scene or dataset configuration.

Objects, camera poses, and arm-base poses exported from Blender shall preserve their relationship to this world reference.

### 9.3 World-Frame Position

A synthetic world-frame position may be represented conceptually as:

```text
p_w = [X_w, Y_w, Z_w]
```

A world-frame value shall identify:

- `world_frame_id`
- Physical measurement unit
- Applicable scene and frame identifiers
- Object or reference identity
- Validity where applicable

### 9.4 Blender World Versus SmartTruck Camera Frame

The Blender global world frame and SmartTruck camera frame are distinct coordinate systems.

A Blender world-space point shall not be treated directly as `position_camera`.

Conversion into the SmartTruck camera frame shall require an explicit world-to-camera relationship derived from the applicable camera pose and approved axis convention.

The resulting camera-frame value shall follow Section 7:

- `+X_c` toward image right
- `+Y_c` toward image down
- `+Z_c` forward into the observed scene

### 9.5 Blender Camera Convention Boundary

Blender camera objects may use native local-axis conventions that differ from the SmartTruck camera convention.

The synthetic export or conversion layer shall therefore explicitly convert Blender camera pose information into the SmartTruck camera-frame convention.

Implementation shall not assume that a Blender camera object's native local XYZ components can be copied directly into:

```text
[X_c, Y_c, Z_c]
```

The conversion shall be documented and verified using known synthetic points.

### 9.6 Blender World Versus Arm-Base Frame

The Blender world frame and SmartTruck arm-base frame are also distinct unless a controlled scene is intentionally configured so that they coincide.

A Blender arm-base object or reference pose shall define the relationship required to express world-space points in the SmartTruck arm-base frame.

The resulting arm-base value shall follow Section 8:

- `+X_a` forward into the nominal local manipulation workspace
- `+Y_a` left relative to `+X_a`
- `+Z_a` upward

### 9.7 Blender Object Local Axes

Object-local axes in Blender shall not automatically define SmartTruck perception coordinate frames.

Object-local coordinates may be useful for:

- Known object pose
- Known object orientation
- Known dimensions
- Ground-truth metadata

but they shall not replace:

- `camera_frame_id`
- `arm_base_frame_id`
- `world_frame_id`

without an explicit documented transformation.

### 9.8 Blender Pose Metadata

Synthetic export shall preserve enough pose metadata to reconstruct applicable relationships among:

- World frame
- Camera frame
- Arm-base frame
- Ground-truth object pose

Applicable metadata may include:

- Position
- Orientation
- Transformation matrix
- Source frame
- Destination frame
- Scene identifier
- Frame identifier
- Measurement unit

Exact serialization is deferred to implementation.

### 9.9 World-to-Camera Relationship

For synthetic validation, the camera pose relative to the world frame shall provide or allow construction of the transformation needed to express a world-space point in the SmartTruck camera frame.

The transformation direction shall remain explicit.

A camera pose stored as camera-to-world information shall not be used as though it were world-to-camera information without the required inversion or conversion.

### 9.10 World-to-Arm-Base Relationship

The configured arm-base pose relative to the world frame shall provide or allow construction of the transformation needed to express a world-space point in the SmartTruck arm-base frame.

The source and destination frames shall remain explicit.

### 9.11 Synthetic Transformation Validation

Known Blender scene geometry shall be used to verify coordinate conversion.

Representative validation shall include known points for which:

- World-frame position is known
- Camera pose is known
- Arm-base pose is known
- Expected camera-frame position can be derived
- Expected arm-base-frame position can be derived

The converted values shall be checked against the SmartTruck axis and unit conventions rather than only against Blender-native coordinates.

### 9.12 Ground-Truth Separation

Blender world, camera, arm-base, and object pose metadata may provide authoritative synthetic ground truth.

These values shall remain ground-truth records.

They shall not silently replace perception-derived:

- `representative_range`
- `position_camera`
- `position_arm_base`
- Distance measurements

during normal prediction processing.

### 9.13 Scene-Configuration Stability

For a reproducible synthetic scene, the following shall remain identifiable:

- World-frame definition
- Camera pose
- Arm-base pose
- Object poses
- Spatial units
- Conversion conventions
- Applicable random seed or configuration reference

A material change to these spatial conventions shall be represented through a new documented configuration rather than silently changing existing dataset meaning.

## 10. Measurement Units

The SmartTruck MVP shall use explicit measurement units for every image-space and physical spatial quantity.

### 10.1 Canonical Physical Spatial Unit

The canonical physical spatial unit for normalized SmartTruck MVP processing shall be:

`meter (m)`

After input normalization, applicable physical quantities shall therefore use meters unless an interface explicitly documents another unit.

This convention applies to:

- Representative object range
- Camera-frame XYZ position
- Arm-base-frame XYZ position
- Transformation translation components
- Camera-to-object distance
- Arm-to-object distance
- Synthetic ground-truth positions
- Synthetic ground-truth distances

### 10.2 Image-Space Unit

Image-space coordinates shall use:

`pixel (px)`

This applies to applicable:

- `u`
- `v`
- Principal-point coordinates
- Focal-length parameters represented in pixel units
- Bounding-box coordinates
- Mask locations

Pixel values shall not be interpreted as physical distances.

### 10.3 Normalized Depth Input Unit

Depth data admitted into the normalized SmartTruck spatial-processing path shall have an explicit physical unit.

For the canonical MVP configuration, normalized depth shall use:

`meter (m)`

If a source provides depth in another unit, such as millimeters, conversion to meters shall occur explicitly before the data are treated as normalized SmartTruck depth input.

The source unit and required conversion shall remain documented or traceable.

### 10.4 Representative-Range Unit

`representative_range` shall use the same normalized physical unit as the depth data from which it is derived.

For the canonical MVP configuration:

```text
representative_range unit = m
```

Range validity and range meaning remain separate from its numeric unit.

### 10.5 XYZ Position Units

All components of one valid XYZ position vector shall use the same physical unit.

For the canonical MVP configuration:

```text
position_camera unit   = m
position_arm_base unit = m
```

A position vector shall not mix units across components.

### 10.6 Transformation Translation Units

Translation components used in rigid transformations shall use physical units compatible with the position vectors to which the transformation is applied.

For the canonical MVP configuration, transformation translation shall use meters.

A transformation containing translation in millimeters shall not be applied directly to meter-based positions without explicit conversion.

### 10.7 Distance Units

Camera-to-object and arm-to-object distances shall preserve explicit units.

For the canonical MVP configuration:

```text
camera_distance unit = m
arm_distance unit    = m
```

Distance calculations shall not combine coordinates expressed in incompatible units.

### 10.8 Accuracy and Reporting Units

Evaluation and engineering reports may express spatial error in a different unit when doing so improves readability.

For example, the Phase 2 provisional spatial-error targets expressed in millimeters may be evaluated from meter-based predictions using an explicit conversion:

```text
1 m = 1000 mm
```

A reported error in millimeters shall remain traceable to the underlying physical measurement and conversion.

### 10.9 Ground-Truth Units

Blender-derived ground-truth spatial values shall be converted or exported into the same documented physical unit used by the corresponding SmartTruck prediction before quantitative comparison.

For the canonical MVP configuration, evaluation-ready ground-truth positions and distances shall use meters.

Blender-native numeric values shall not be assumed to represent meters without validating the applicable scene-unit configuration or export conversion.

### 10.10 Unit Metadata

Applicable spatial records shall preserve explicit unit metadata such as:

- `depth_unit`
- `range_unit`
- `position_unit`
- `distance_unit`
- Ground-truth position unit
- Ground-truth dimension unit

A consumer shall not have to infer a physical unit solely from field name or numeric magnitude.

### 10.11 Unit Conversion Contract

When unit conversion is required, the conversion shall be:

- Explicit
- Deterministic
- Documented
- Applied before incompatible quantities are combined
- Traceable when it materially affects exported or evaluated data

Silent reinterpretation of one unit as another is prohibited.

### 10.12 Unit Validity

A physical spatial value shall not be treated as valid when its required unit is:

- Missing
- Unknown
- Unsupported
- Incompatible with the required calculation

Unknown unit semantics shall produce an invalid or unavailable downstream spatial result rather than an assumed conversion.

### 10.13 Configuration Consistency

The configured physical unit shall remain consistent across a processing run or controlled dataset unless an interface explicitly performs and records a conversion.

A material change to the canonical processing unit shall be treated as a configuration or architecture change rather than an undocumented implementation detail.

## 11. Camera Intrinsics and Back-Projection Convention

The SmartTruck MVP shall use documented camera calibration and measurement semantics when converting image-space RGB-D observations into three-dimensional camera-frame coordinates.

### 11.1 Camera Model

The canonical MVP camera model shall be a calibrated pinhole camera model unless an applicable configuration explicitly documents another supported model.

The camera intrinsic matrix shall be represented conceptually as:

```text
K = [ f_x   0    c_x ]
    [  0   f_y   c_y ]
    [  0    0     1  ]
```

where:

- `f_x` — horizontal focal length in pixels
- `f_y` — vertical focal length in pixels
- `c_x` — principal-point horizontal coordinate in pixels
- `c_y` — principal-point vertical coordinate in pixels

The calibration record shall also identify the applicable image dimensions.

### 11.2 Intrinsic Metadata

Applicable camera intrinsic metadata shall preserve or reference:

- `f_x`
- `f_y`
- `c_x`
- `c_y`
- Image width
- Image height
- Camera identifier
- Calibration identifier or version
- Distortion model or correction state when applicable

Back-projection shall not use undocumented intrinsic values.

### 11.3 Pixel Observation Representation

A valid image-space observation may be represented in homogeneous form as:

```text
q = [u, v, 1]^T
```

where `(u, v)` follows the image-coordinate convention defined in Section 6.

The corresponding unnormalized camera ray is conceptually:

```text
d = K^-1 q
```

This ray is expressed using the SmartTruck camera-axis convention defined in Section 7.

### 11.4 Distortion Boundary

Image coordinates used with the canonical pinhole back-projection equations shall correspond to the calibration model under which `K` is valid.

If a real or synthetic source includes lens distortion, the applicable processing shall explicitly:

- Correct or account for that distortion before canonical back-projection, or
- Use a documented camera model that includes the distortion relationship

Distorted image coordinates shall not be combined silently with incompatible pinhole intrinsics.

### 11.5 Spatial-Measurement Semantics

A numeric RGB-D spatial measurement shall have documented semantics in addition to documented units.

The implementation shall distinguish, when applicable, between:

- **Axial depth** — distance along the camera `+Z_c` direction
- **Euclidean range** — straight-line distance from the camera optical center to the observed surface point

These quantities are not generally numerically equal away from the optical axis.

### 11.6 SmartTruck Representative-Range Semantics

For the SmartTruck MVP:

`representative_range`

means camera-to-visible-object **Euclidean range**.

It shall therefore represent straight-line physical distance from the camera optical center to the applicable representative visible-object geometry.

It shall not be silently interpreted as camera-frame `Z_c`.

### 11.7 Back-Projection With Axial Depth

When an applicable pixel observation `(u, v)` is associated with valid axial depth `z`, the ideal pinhole back-projection relationship is conceptually:

```text
X_c = (u - c_x) * z / f_x
Y_c = (v - c_y) * z / f_y
Z_c = z
```

or equivalently:

```text
p_c = z * K^-1 q
```

under the canonical intrinsic convention.

This formula applies only when the supplied depth quantity has axial-depth semantics.

### 11.8 Back-Projection With Euclidean Range

When an applicable pixel observation is associated with valid Euclidean range `r`, the unnormalized camera ray shall first be normalized:

```text
d_hat = d / ||d||
```

The corresponding camera-frame point is conceptually:

```text
p_c = r * d_hat
```

where:

```text
r = representative_range
```

when the range and image observation describe the same representative visible-object point.

This preserves the SmartTruck definition of range as distance from the camera optical center rather than treating range automatically as `Z_c`.

### 11.9 Raw Depth Conversion Boundary

An RGB-D source may provide spatial samples whose native semantics differ from the SmartTruck representative-range semantics.

For example, a source may provide axial depth rather than Euclidean range.

When such a difference exists, conversion shall be explicit and documented before a value is represented as SmartTruck `representative_range`.

The implementation shall preserve enough metadata to determine:

- Source measurement semantics
- Source unit
- Conversion method
- Normalized measurement semantics
- Normalized unit

### 11.10 Object-Level Representative Position

The exact estimator used to derive one representative object position from valid mask-associated spatial samples is deferred to implementation.

The architecture does not currently prescribe:

- Mask centroid
- Bounding-box center
- Median pixel
- Nearest visible pixel
- Mean three-dimensional point
- Median three-dimensional point

The selected estimator shall be:

- Documented
- Deterministic for the same input and configuration
- Based on valid instance-mask-associated observations
- Consistent with the approved visible-geometry interpretation
- Reviewable through configuration or implementation documentation where appropriate

### 11.11 Representative Range and Position Consistency

`representative_range` and `position_camera` shall describe compatible representative visible-object geometry.

If both values are derived from one representative visible-surface point, their geometry shall be mutually consistent.

For such a point:

```text
representative_range ≈ ||position_camera||
```

subject only to documented numerical tolerance.

If implementation later uses separate aggregate estimators for representative range and representative XYZ position, that relationship shall be documented explicitly and shall not be assumed silently.

### 11.12 Mask-Based Spatial Support

Back-projected object geometry shall originate only from valid image-space samples associated with the object's instance mask.

The implementation shall not use the full bounding-box region as the primary spatial support.

Invalid mask-associated depth samples shall be rejected before they contribute to valid representative spatial output.

### 11.13 Camera-Frame Output

Successful reconstruction shall produce a camera-frame position:

```text
p_c = [X_c, Y_c, Z_c]
```

associated with:

- `camera_frame_id`
- Physical position unit
- Applicable `scene_id`
- Applicable `frame_id`
- Applicable `detection_id`
- Camera calibration reference
- Spatial validity

The output shall conform to the axis convention defined in Section 7.

### 11.14 Calibration Compatibility

Camera-frame reconstruction shall not be represented as valid when applicable calibration information is:

- Missing
- Invalid
- Incompatible with the image dimensions
- Incompatible with the supplied image coordinates
- Incompatible with the documented camera model

Calibration failure shall produce an explicit invalid or unavailable spatial state.

### 11.15 Synthetic Back-Projection Verification

Controlled Blender scenes shall provide sufficient authoritative information to verify the back-projection convention.

Representative tests shall use known:

- Image-space observations
- Camera intrinsics
- Camera pose
- Visible-surface geometry
- Ground-truth camera-frame positions

Verification shall confirm that reconstructed SmartTruck camera-frame positions follow:

- The Section 6 image-coordinate convention
- The Section 7 camera-axis convention
- The Section 10 unit convention
- The measurement semantics defined in this section

## 12. Camera-to-Arm-Base Transformation Relationship

The SmartTruck MVP shall use an explicit rigid spatial relationship to express valid camera-frame object positions in the mechanical-arm base coordinate frame.

### 12.1 Required Transformation

The primary MVP coordinate transformation shall relate:

```text
camera frame -> mechanical-arm base frame
```

Its source frame shall be the applicable:

`camera_frame_id`

Its destination frame shall be the applicable:

`arm_base_frame_id`

### 12.2 Transformation Purpose

The transformation shall convert:

`position_camera`

into:

`position_arm_base`

while preserving the meaning of the representative visible-object point.

The transformation changes the coordinate representation of the point.

It does not change which physical point is being represented.

### 12.3 Rigid-Body Relationship

The camera-to-arm-base relationship shall be modeled as a rigid-body transformation containing:

- Rotation
- Translation

The MVP transformation shall not introduce:

- Non-uniform scaling
- Shearing
- Perspective projection
- Object deformation

Any required unit normalization shall occur explicitly rather than being hidden inside an otherwise rigid transformation.

### 12.4 Extrinsic Transformation Meaning

The camera-to-arm-base transformation is an extrinsic spatial relationship between two physical coordinate frames.

It shall describe the relative pose needed to express a point originally represented in the camera frame in the arm-base frame.

It shall remain distinct from:

- Camera intrinsic calibration
- Image-space coordinates
- Representative-range estimation
- Robot joint coordinates

### 12.5 Source Position

The transformation input shall be a valid camera-frame position:

```text
p_c = [X_c, Y_c, Z_c]
```

associated with the expected:

- `camera_frame_id`
- Physical position unit
- Scene and frame context
- Spatial validity

An invalid or ambiguously framed source position shall not produce a valid transformed position.

### 12.6 Destination Position

A successful transformation shall produce:

```text
p_a = [X_a, Y_a, Z_a]
```

expressed according to the arm-base convention defined in Section 8.

The result shall reference the applicable:

`arm_base_frame_id`

### 12.7 Transformation Metadata

The applicable transformation record shall preserve or reference:

- `transform_id`
- `source_frame_id`
- `destination_frame_id`
- Rotation representation
- Translation representation
- Translation unit
- Transformation validity
- Applicable configuration, calibration, scene, or frame scope where required

The transformation shall be identifiable independently of the object being transformed when the same extrinsic relationship applies to multiple objects.

### 12.8 Static and Configured Relationship

For a controlled MVP configuration, the camera-to-arm-base relationship may be fixed when the camera and mechanical-arm base remain rigidly mounted relative to one another.

A fixed relationship shall still be represented explicitly through configuration or calibration metadata.

It shall not be embedded as an unexplained matrix or collection of numeric constants inside processing logic.

### 12.9 Variable Relationship Boundary

If the relative camera-to-arm-base pose changes between scenes, frames, or configurations, the applicable transformation identity and scope shall change accordingly.

The system shall not reuse transformation metadata beyond the scene, frame, calibration, or configuration for which it is valid.

### 12.10 World-Derived Synthetic Relationship

For Blender-controlled scenes, the camera-to-arm-base relationship may be derived from authoritative world-relative poses.

Conceptually, Blender may provide:

- Camera pose relative to the synthetic world frame
- Arm-base pose relative to the synthetic world frame

These relationships may be combined to derive the required SmartTruck camera-to-arm-base transformation.

The resulting transformation shall still be represented as an explicit camera-frame-to-arm-base-frame relationship before it is used by the perception transformation subsystem.

### 12.11 Unit Compatibility

The source camera-frame position and transformation translation shall use compatible physical units.

For the canonical MVP configuration:

```text
position unit    = m
translation unit = m
```

If source transformation metadata uses another unit, conversion shall be explicit before transformation results are treated as valid.

### 12.12 Frame Compatibility

A transformation shall be applied only when its declared frame relationship matches the spatial data being transformed.

For the primary MVP transformation:

```text
source_frame_id      = camera_frame_id
destination_frame_id = arm_base_frame_id
```

A transformation describing another source or destination frame shall not be silently substituted.

### 12.13 Transformation Validation

Before transformation, applicable validation shall confirm:

- Transformation metadata is present
- Source frame is known
- Destination frame is known
- Source and destination match the intended camera-to-arm-base relationship
- Rotation representation is structurally valid
- Translation representation is structurally valid
- Numeric values are finite
- Units are known and compatible
- Required transformation metadata is complete
- The transformation applies to the current scene, frame, calibration, or configuration

Failure of required validation shall prevent a valid `position_arm_base` result.

### 12.14 Relationship to Arm-Relative Distance

Arm-relative distance calculations shall use spatial quantities represented in a compatible coordinate frame.

For the default MVP arm reference at the arm-base origin, arm-to-object distance shall use:

- The arm-base origin
- Valid `position_arm_base`

expressed in the same arm-base coordinate frame and unit system.

### 12.15 Robotics-Control Boundary

The camera-to-arm-base transformation provides controller-relevant spatial coordinates only.

A successful transformation shall not be interpreted as proof of:

- Robotic reachability
- Inverse-kinematics feasibility
- Collision-free access
- Grasp feasibility
- Executable or safe motion

### 12.16 Failure Behavior

If the camera-to-arm-base relationship is missing, invalid, incompatible, or unavailable:

- Transformation validity shall indicate failure or unavailability.
- `position_arm_base` shall remain unavailable.
- Dependent arm-relative distance shall not be valid.
- Perception-level target selection shall exclude the object when valid arm-base spatial data is required.
- Existing valid `position_camera` data may remain available.
- The failure shall remain explicit in controller-ready, diagnostic, or evaluation records where applicable.

The exact transformation notation and mathematical direction convention are defined in Section 13.

## 13. Transformation Direction and Notation

The SmartTruck MVP shall use one explicit transformation notation so that source frame, destination frame, and mathematical direction cannot be inferred ambiguously.

### 13.1 Frame Symbols

The following shorthand frame symbols shall be used in mathematical notation:

- `c` — SmartTruck camera frame
- `a` — SmartTruck mechanical-arm base frame
- `w` — synthetic world frame

These symbols are mathematical shorthand only.

Runtime and exported records shall continue to preserve explicit frame identifiers such as:

- `camera_frame_id`
- `arm_base_frame_id`
- `world_frame_id`

### 13.2 Transformation Naming Convention

A transformation shall use the conceptual notation:

```text
^destination T_source
```

The superscript identifies the destination frame.

The subscript identifies the source frame.

Therefore:

```text
^aT_c
```

means:

**transform coordinates expressed in camera frame `c` into coordinates expressed in arm-base frame `a`.**

### 13.3 Primary MVP Transformation

The primary SmartTruck transformation shall be:

```text
^aT_c
```

with direction:

```text
camera frame -> arm-base frame
```

It shall satisfy conceptually:

```text
p_a = ^aT_c p_c
```

when homogeneous-coordinate representation is understood.

### 13.4 Column-Vector Convention

SmartTruck spatial calculations shall use column vectors.

A three-dimensional point is conceptually:

```text
p_c = [X_c, Y_c, Z_c]^T
```

and its homogeneous representation is:

```text
p_c_h = [X_c, Y_c, Z_c, 1]^T
```

The transformation shall multiply the point from the left:

```text
p_a_h = ^aT_c p_c_h
```

Row-vector conventions shall not be mixed silently with this representation.

### 13.5 Rotation and Translation Notation

The rigid transformation from source frame `c` to destination frame `a` shall contain:

```text
^aR_c
```

for rotation, and:

```text
^at_c
```

for translation.

Their meanings are:

- `^aR_c` — expresses camera-frame axis orientation in the arm-base frame
- `^at_c` — position of the camera-frame origin expressed in the arm-base frame

The corresponding point relationship is:

```text
p_a = ^aR_c p_c + ^at_c
```

### 13.6 Homogeneous Transformation Form

The conceptual homogeneous transform shall have the form:

```text
         [ ^aR_c   ^at_c ]
^aT_c =  [                 ]
         [ 0 0 0      1   ]
```

where:

- `^aR_c` is a `3 x 3` rotation matrix
- `^at_c` is a `3 x 1` translation vector
- The final row is `[0, 0, 0, 1]`

The exact serialized structure may differ, but its mathematical meaning shall remain equivalent.

### 13.7 Inverse Transformation

The inverse transformation shall reverse the coordinate-conversion direction.

If:

```text
^aT_c
```

maps camera-frame coordinates into arm-base-frame coordinates, then:

```text
^cT_a = (^aT_c)^-1
```

maps arm-base-frame coordinates into camera-frame coordinates.

The inverse shall not be substituted for the forward transformation without explicitly changing source and destination semantics.

### 13.8 Composition Convention

Transformations may be composed when intermediate frames match.

For example, if:

```text
^wT_c
```

maps camera-frame coordinates into world-frame coordinates, and:

```text
^aT_w
```

maps world-frame coordinates into arm-base-frame coordinates, then:

```text
^aT_c = ^aT_w ^wT_c
```

The rightmost transformation acts first under the column-vector convention.

Composition shall not occur when adjacent source and destination frame semantics are incompatible.

### 13.9 World-Pose Derivation

If synthetic metadata provides:

```text
^wT_c
```

and:

```text
^wT_a
```

then the required camera-to-arm-base transformation may be derived as:

```text
^aT_c = (^wT_a)^-1 ^wT_c
```

because:

```text
(^wT_a)^-1 = ^aT_w
```

The implementation shall verify the actual meaning of exported Blender pose matrices before applying this relationship.

### 13.10 Transformation Direction Metadata

A serialized transformation shall preserve enough metadata to resolve the same semantics expressed mathematically by the notation.

At minimum, applicable transformation metadata shall include:

- `transform_id`
- `source_frame_id`
- `destination_frame_id`

For `^aT_c`:

```text
source_frame_id      = camera_frame_id
destination_frame_id = arm_base_frame_id
```

### 13.11 Active Coordinate-Conversion Interpretation

The SmartTruck transformation convention shall be interpreted as converting the coordinates of the same physical point from one reference frame into another.

For:

```text
p_a = ^aT_c p_c
```

the physical point does not move.

Only its coordinate representation changes from camera-frame components to arm-base-frame components.

This document shall not use transformation notation ambiguously to mean physical motion of an object.

### 13.12 Direction Validation

Before a transformation is applied, implementation shall confirm that:

- The input point is expressed in the declared source frame.
- The transformation source frame matches that input frame.
- The requested output frame matches the declared destination frame.
- Matrix direction agrees with the stored transformation semantics.

A mathematically valid matrix used in the wrong direction shall be treated as an invalid transformation application.

### 13.13 Notation Versus Storage

The notation defined in this section governs mathematical meaning.

Implementation may store transformations using:

- Homogeneous matrices
- Rotation plus translation
- Equivalent validated rigid-transform objects

provided the stored representation preserves the same:

- Source frame
- Destination frame
- Direction
- Rotation
- Translation
- Unit semantics

The concrete representation requirements are defined further in Section 14.

## 14. Transformation Representation

The SmartTruck MVP shall represent coordinate-frame transformations using explicit rigid-transform data whose mathematical meaning is consistent with Section 13.

### 14.1 Canonical Mathematical Representation

The canonical mathematical representation shall be a `4 x 4` homogeneous rigid transformation:

```text
T = [ R  t ]
    [ 0  1 ]
```

where:

- `R` is a `3 x 3` rotation matrix
- `t` is a `3 x 1` translation vector
- The final row is `[0, 0, 0, 1]`

For the primary camera-to-arm-base relationship, this transformation represents:

```text
^aT_c
```

### 14.2 Rotation Representation

The canonical transformation rotation used for spatial calculation shall be representable as a `3 x 3` rotation matrix.

A valid rotation matrix shall satisfy, within documented numerical tolerance:

```text
R^T R ≈ I
det(R) ≈ +1
```

This ensures that the transform represents a proper rigid rotation rather than:

- Scaling
- Reflection
- Shearing
- General affine deformation

### 14.3 Translation Representation

Translation shall be represented as a three-component physical vector:

```text
t = [t_x, t_y, t_z]^T
```

The translation vector shall:

- Be expressed in the destination frame
- Use a documented physical unit
- Use units compatible with the transformed position data

For the canonical MVP configuration, translation shall use meters.

### 14.4 Homogeneous Bottom Row

A canonical homogeneous rigid transform shall use:

```text
[0, 0, 0, 1]
```

as its final row.

A matrix whose final row materially violates this rigid-transform structure shall not be accepted silently as a valid SmartTruck rigid transformation.

### 14.5 Required Transformation Metadata

A stored or exported transformation shall preserve or reference enough information to identify:

- `transform_id`
- `source_frame_id`
- `destination_frame_id`
- Rotation
- Translation
- Translation unit
- Transformation validity
- Applicable configuration or calibration reference
- Scene or frame scope when the transform is not globally fixed

### 14.6 Storage Alternatives

Implementation may store the same rigid transformation using an equivalent representation such as:

- `4 x 4` homogeneous matrix
- Rotation matrix plus translation vector
- Validated rigid-transform object
- Quaternion plus translation vector

provided conversion into the canonical mathematical meaning is:

- Explicit
- Deterministic
- Documented
- Verified

The architecture does not require one specific Python transformation library.

### 14.7 Quaternion Boundary

If a quaternion is used for storage or interchange, its convention shall be documented explicitly.

Applicable metadata or implementation documentation shall identify:

- Component ordering
- Handedness convention
- Rotation direction semantics
- Normalization requirements
- Source and destination frames

A quaternion shall not be consumed when its ordering or directional meaning is ambiguous.

### 14.8 Euler-Angle Boundary

Euler angles may be used for configuration, inspection, or Blender interoperability when needed.

They shall not be treated as unambiguous without documenting:

- Rotation order
- Axis convention
- Angle units
- Active or passive interpretation where relevant

The canonical transformation used for spatial calculation shall be converted into an unambiguous rigid-transform representation before application.

### 14.9 Angular Units

When angles are represented numerically, their unit shall be explicit.

Accepted configuration or interchange formats may use:

- Radians
- Degrees

but conversion shall occur explicitly before incompatible values are combined.

Internal implementation should prefer one documented angular unit consistently.

### 14.10 Finite Numeric Requirement

Rotation and translation values used for a valid transformation shall be finite numeric values.

A transformation containing applicable:

- `NaN`
- Positive infinity
- Negative infinity
- Missing required components

shall not produce a valid transformed position.

### 14.11 Matrix Shape Validation

A homogeneous transformation represented as a matrix shall have the expected dimensions.

For the canonical representation:

```text
shape = 4 x 4
```

A matrix with incompatible dimensions shall be rejected rather than reshaped or interpreted silently.

### 14.12 Rigid-Transform Validation

Before use, a transformation shall be validated sufficiently to detect applicable:

- Invalid matrix shape
- Non-finite values
- Invalid rotation structure
- Reflection where a proper rotation is required
- Missing translation
- Unknown translation unit
- Unknown source frame
- Unknown destination frame
- Incorrect transformation direction

The exact numerical tolerances shall be defined during implementation and verification.

### 14.13 Inversion

When an inverse transformation is required, inversion shall use rigid-transform semantics.

For:

```text
T = [ R  t ]
    [ 0  1 ]
```

the inverse is conceptually:

```text
T^-1 = [ R^T   -R^T t ]
       [  0        1   ]
```

for a valid rigid rotation matrix.

The resulting inverse shall also exchange source and destination frame semantics.

### 14.14 Composition

Transformation composition shall preserve:

- Mathematical order
- Intermediate-frame compatibility
- Unit compatibility
- Source-frame identity
- Destination-frame identity

A composed transformation shall be assigned or derive a traceable transformation identity when it is used to produce reported spatial output.

### 14.15 Serialization Boundary

The architecture does not require the runtime serialized form to reproduce mathematical notation such as `^aT_c` literally.

A machine-readable representation may instead contain fields such as:

```text
transform_id
source_frame_id
destination_frame_id
rotation
translation
translation_unit
```

provided those fields reconstruct the same unambiguous rigid-transform meaning.

### 14.16 Blender Interoperability

Blender matrices or pose representations shall not be accepted automatically as canonical SmartTruck transformations.

The synthetic export or conversion layer shall verify:

- Matrix meaning
- Local-versus-world interpretation
- Source frame
- Destination frame
- Axis convention
- Unit convention

before converting Blender-derived pose information into a SmartTruck transformation.

### 14.17 Representation Independence

Downstream spatial consumers shall depend on the documented transform semantics rather than on Blender-specific or library-specific storage details.

Changing the implementation library or serialized representation shall not change:

- Coordinate-frame meaning
- Transformation direction
- Axis convention
- Units
- Physical spatial result

## 15. Ground-Truth Coordinate Conventions

Synthetic ground truth shall use coordinate-frame, unit, and spatial-meaning conventions that are compatible with the SmartTruck prediction outputs they are intended to evaluate.

Ground truth shall remain authoritative reference data and shall remain logically separate from perception predictions.

### 15.1 Ground-Truth Reference Frames

Synthetic spatial ground truth may be represented in applicable:

- Synthetic world frame
- SmartTruck camera frame
- SmartTruck mechanical-arm base frame

Each reported ground-truth position shall identify its coordinate frame explicitly.

Applicable coordinate identifiers shall include:

- `world_frame_id`
- `camera_frame_id`
- `arm_base_frame_id`

A ground-truth vector shall not be interpreted without its associated frame semantics.

### 15.2 Authoritative World Reference

The Blender synthetic world frame defined in Section 9 shall serve as the authoritative common spatial reference for controlled synthetic scenes.

Blender-known object, camera, and arm-base poses may first be preserved relative to this world frame.

World-relative data may then be transformed explicitly into SmartTruck camera-frame or arm-base-frame coordinates for evaluation.

### 15.3 Camera-Frame Ground Truth

When a synthetic ground-truth reference position is reported in the camera frame, it shall follow the SmartTruck camera convention defined in Section 7:

- `+X_c` toward image right
- `+Y_c` toward image down
- `+Z_c` forward into the scene
- Right-handed coordinates

The value shall be expressed in the applicable canonical physical unit.

For the current MVP:

```text
position unit = m
```

Blender-native camera coordinates shall not be treated automatically as SmartTruck camera coordinates without the required axis conversion.

### 15.4 Arm-Base-Frame Ground Truth

When a synthetic ground-truth reference position is reported in the arm-base frame, it shall follow the SmartTruck arm-base convention defined in Section 8:

- `+X_a` forward into the nominal local manipulation workspace
- `+Y_a` left
- `+Z_a` upward
- Right-handed coordinates

For the current MVP:

```text
position unit = m
```

Arm-base-frame ground truth shall describe spatial position only and shall not imply reachability, grasp feasibility, or executable motion.

### 15.5 Object Pose Versus Evaluation Reference Position

Blender may provide an authoritative object origin, object pose, geometric center, or other object-level reference.

Such metadata shall remain distinguishable from the representative visible-object position used by the perception subsystem.

An object's Blender origin or complete geometric center shall not automatically be used as ground truth for:

`position_camera`

or:

`position_arm_base`

unless the approved representative-position convention explicitly defines that same physical point.

### 15.6 Representative Visible-Object Ground Truth

Ground truth used to evaluate representative spatial predictions shall correspond to the same visible and measurable object geometry represented by the prediction.

The evaluation reference shall therefore preserve the distinction between:

- Complete object pose
- Complete object dimensions
- Visible-surface spatial measurement
- Representative visible-object position

Known complete object geometry may support creation of authoritative evaluation references, but it shall not change the semantic meaning of the perception prediction.

### 15.7 Representative-Range Ground Truth

In accordance with `DEC-016`, SmartTruck ground-truth:

`representative_range`

shall use Euclidean camera-to-visible-object range semantics.

For an applicable representative visible-object point with camera-frame position:

```text
p_c_gt = [X_c_gt, Y_c_gt, Z_c_gt]^T
```

the corresponding Euclidean range is conceptually:

```text
representative_range_gt = ||p_c_gt||
```

when both values refer to the same representative visible-object point.

Ground-truth representative range shall not be substituted silently with axial camera depth `Z_c_gt`.

### 15.8 Axial Depth Ground Truth

Synthetic depth images may preserve axial-depth semantics when that is the documented meaning of the rendered or exported depth source.

Such axial depth remains valid authoritative source data, but it is not automatically identical to SmartTruck Euclidean `representative_range`.

Any conversion between synthetic axial depth and Euclidean range shall follow the Section 11 measurement semantics explicitly.

### 15.9 Camera-to-Arm Ground-Truth Consistency

When camera-frame and arm-base-frame ground-truth positions describe the same representative point, they shall be related by the authoritative applicable transformation.

Conceptually:

```text
p_a_gt = ^aT_c p_c_gt
```

under the homogeneous-coordinate convention defined in Section 13.

The ground-truth transformation relationship shall use compatible:

- Frame definitions
- Transformation direction
- Axis conventions
- Physical units

### 15.10 World-Derived Ground-Truth Positions

Synthetic ground-truth positions may be derived from authoritative Blender world-relative geometry.

Conceptually:

```text
p_c_gt = ^cT_w p_w_gt
```

and:

```text
p_a_gt = ^aT_w p_w_gt
```

when the applicable transforms and representative point are defined consistently.

Derived values shall preserve references to the source scene and applicable transformation metadata where needed for traceability.

### 15.11 Known Object Dimensions

Blender-known package or bin dimensions are authoritative synthetic metadata when available.

They shall preserve:

- Dimension values
- Dimension unit
- Object identity
- Scene and frame association

Known dimensions shall not imply that the perception subsystem predicts:

- Complete package dimensions
- Hidden surfaces
- Hidden geometry
- Full three-dimensional reconstruction

### 15.12 Ground-Truth Orientation

When object or reference-frame orientation is exported, its representation shall be documented explicitly.

Applicable orientation metadata shall preserve enough information to determine:

- Coordinate frame
- Rotation convention
- Component ordering when applicable
- Angular units when applicable

Ground-truth orientation shall not be used as a perception output unless an applicable requirement explicitly introduces such a predicted output.

### 15.13 Arm Reference Ground Truth

Synthetic scenes shall preserve the mechanical-arm reference needed to construct or validate the arm-base coordinate frame.

Applicable metadata shall identify:

- Arm reference identity
- Arm-base frame
- Reference position or pose
- Physical unit
- Scene and frame association

The same arm-base reference shall be used consistently for transformation and arm-relative distance ground truth.

### 15.14 Ground-Truth Units

Synthetic ground-truth spatial quantities shall preserve explicit units.

Canonical normalized MVP units shall follow Section 10:

```text
position = m
range    = m
distance = m
```

Object dimensions shall also be normalized or converted explicitly into documented physical units before quantitative comparison.

Evaluation reports may express errors in millimeters when the conversion is explicit.

### 15.15 Prediction and Ground-Truth Separation

Prediction records and ground-truth records shall remain separately identifiable.

Ground-truth fields shall not silently populate:

- Predicted instance masks
- Predicted representative range
- Predicted camera-frame position
- Predicted arm-base position
- Predicted target-selection state

A controlled experiment that intentionally substitutes ground truth for a predicted intermediate shall declare that substitution explicitly.

### 15.16 Comparison Compatibility

A prediction and ground-truth spatial value shall be compared quantitatively only when applicable:

- Scene identity matches
- Frame identity matches
- Object or detection association is established
- Coordinate-frame semantics are compatible
- Units are compatible
- Representative-position semantics are compatible
- Range semantics are compatible
- Required transformation relationships are valid

An incompatible comparison shall be rejected or reported as unavailable rather than producing a misleading numeric error.

### 15.17 Ground-Truth Transformation Traceability

Ground-truth values derived through coordinate transformation shall preserve or reference enough information to reproduce the relationship.

Applicable traceability may include:

- Source frame
- Destination frame
- Transformation identity
- Camera pose
- Arm-base pose
- Scene configuration
- Coordinate convention version

This information shall support verification that predicted and authoritative values were expressed under compatible conventions.

### 15.18 Synthetic Validation Points

Controlled Blender scenes should include simple known spatial configurations that can validate coordinate conventions independently of perception-model accuracy.

Representative validation cases should include points:

- On the camera optical axis
- Offset in positive camera `X_c`
- Offset in positive camera `Y_c`
- At known world locations
- At known arm-base-relative locations

These controlled references shall help detect:

- Axis inversion
- Frame reversal
- Transformation-direction errors
- Unit errors
- Blender-to-SmartTruck convention errors

### 15.19 Ground-Truth Validity

A ground-truth spatial value shall not be accepted for quantitative evaluation when applicable required metadata is:

- Missing
- Invalid
- Ambiguous
- Associated with the wrong scene or frame
- Associated with an unknown coordinate frame
- Associated with an unknown unit
- Incompatible with the intended representative-position semantics

Invalid ground truth shall be reported as an evaluation-data problem rather than treated as a failed perception prediction.

## 16. Spatial Metadata and Traceability

SmartTruck spatial values shall preserve enough metadata to determine what each value represents, where it came from, which coordinate frame and unit apply, and whether it is valid for downstream use.

Metadata shall support traceability without relying on undocumented field-name assumptions or array position.

### 16.1 Observation Identity Versus Coordinate-Frame Identity

`frame_id` shall identify a synchronized observation within a scene.

It shall not identify a coordinate system.

Coordinate-system identity shall instead use applicable identifiers such as:

- `camera_frame_id`
- `arm_base_frame_id`
- `world_frame_id`
- `source_frame_id`
- `destination_frame_id`

These concepts shall remain distinct even when one observation contains data from only one camera or one arm reference.

### 16.2 Core Record Identity

Applicable spatial records shall preserve identifiers needed to associate values across processing stages.

These may include:

- `scene_id`
- `frame_id`
- `object_id`
- `detection_id`
- `transform_id`
- `evaluation_id`

Identifiers shall represent semantic identity rather than processing order or array index.

### 16.3 Spatial Quantity Metadata

A reported spatial value shall preserve enough information to determine:

- Spatial quantity meaning
- Coordinate frame
- Measurement unit
- Validity state

Applicable quantity meanings include:

- Axial depth
- Euclidean representative range
- Camera-frame XYZ position
- Arm-base-frame XYZ position
- Camera-to-object distance
- Arm-to-object distance
- Object dimensions when ground truth provides them

Different spatial meanings shall not be treated as interchangeable merely because they share the same numeric unit.

### 16.4 Camera-Frame Position Metadata

A valid `position_camera` shall be associated with applicable:

- `scene_id`
- `frame_id`
- `detection_id`
- `camera_frame_id`
- Position unit
- Camera calibration reference
- Representative-position semantics
- Spatial validity

Where useful for debugging or evaluation, the record may also reference the source range or depth information used to derive the position.

### 16.5 Representative-Range Metadata

A `representative_range` record shall preserve or reference enough information to establish:

- Applicable scene and observation
- Applicable object or detection
- Camera identity
- Euclidean-range semantics
- Physical unit
- Spatial validity
- Applicable representative-position convention

When the source RGB-D measurement has different semantics, applicable metadata shall additionally preserve:

- Source measurement semantics
- Source unit
- Conversion method or conversion reference
- Normalized measurement semantics
- Normalized unit

This traceability prevents axial depth from being silently reinterpreted as Euclidean range.

### 16.6 Arm-Base Position Metadata

A valid `position_arm_base` shall preserve or reference:

- The corresponding `position_camera` identity
- `source_frame_id`
- `destination_frame_id`
- `transform_id`
- `arm_base_frame_id`
- Position unit
- Transformation validity
- Applicable scene and frame identity

The source camera-frame value shall remain distinguishable from the transformed arm-base value.

### 16.7 Transformation Traceability

Every transformation used to produce reported spatial output shall preserve enough information to determine:

- Transformation identity
- Source coordinate frame
- Destination coordinate frame
- Mathematical direction
- Rotation representation
- Translation representation
- Translation unit
- Applicable calibration or configuration
- Scene or frame scope when applicable
- Transformation validity

A consumer shall not be required to infer transformation direction from matrix contents alone.

### 16.8 Calibration Traceability

Camera-frame reconstruction shall preserve or reference the calibration information under which the spatial result was produced.

Applicable traceability shall include:

- Camera identifier
- Calibration identifier or version
- Image dimensions
- Intrinsic parameters or calibration-record reference
- Distortion or correction state when applicable

A spatial result shall not silently remain associated with obsolete or incompatible calibration metadata.

### 16.9 Unit Traceability

Physical measurements shall preserve explicit unit semantics through processing stages.

Applicable records shall identify units for:

- Depth
- Representative range
- XYZ position
- Translation
- Physical distance
- Dimensions
- Angles when represented

If a conversion occurs, the conversion shall be explicit and reviewable.

A converted value shall not lose enough metadata to determine its normalized unit.

### 16.10 Coordinate-Convention Traceability

Persistent synthetic and evaluation records should preserve or reference the coordinate-system convention under which they were produced.

Applicable traceability may include:

- Coordinate-convention document or version
- Camera-axis convention
- Arm-base-axis convention
- World-axis convention
- Transformation convention
- Canonical unit convention

This allows later evaluation artifacts to determine whether values from different runs remain spatially compatible.

### 16.11 Prediction Provenance

Predicted spatial output shall remain traceable to the perception record from which it was derived.

Applicable provenance may include:

- Scene identity
- Frame identity
- Detection identity
- Instance-mask association
- Depth or range processing stage
- Camera calibration reference
- Transformation reference
- Processing configuration

The architecture does not require every intermediate numeric sample to be serialized permanently, but enough provenance shall remain to reproduce or diagnose material spatial results.

### 16.12 Ground-Truth Provenance

Synthetic ground truth shall preserve separate provenance from prediction data.

Applicable ground-truth traceability may include:

- `scene_id`
- `frame_id`
- `object_id`
- Scene-generation configuration
- Random seed
- Camera configuration
- Camera pose
- Arm-base pose
- World-frame identity
- Dataset partition
- Generator or dataset version

Ground-truth provenance shall support reproducible quantitative evaluation.

### 16.13 Prediction and Ground-Truth Identity Separation

A predicted `detection_id` and an authoritative synthetic `object_id` shall remain semantically distinct.

Evaluation may establish an association between them, but matching shall not erase their separate identities.

This distinction shall prevent perception predictions from being mistaken for authoritative object records.

### 16.14 Evaluation Traceability

A quantitative spatial evaluation result shall preserve enough information to identify:

- Prediction being evaluated
- Ground-truth reference
- Association between prediction and ground truth
- Coordinate frame
- Unit
- Representative-position semantics
- Range semantics when applicable
- Transformation reference when applicable
- Evaluation configuration or `evaluation_id`

Reported errors shall remain traceable to compatible prediction and ground-truth values.

### 16.15 Validity Traceability

Validity shall remain associated with the value or processing stage it describes.

Examples include:

- Depth validity
- Representative-range validity
- Camera-position validity
- Transformation validity
- Arm-base-position validity
- Distance validity

One valid upstream quantity shall not automatically imply that every dependent downstream quantity is valid.

### 16.16 Confidence and Uncertainty Separation

Detection confidence, spatial validity, transformation validity, and spatial uncertainty shall remain distinct concepts.

For example:

- Detector confidence describes detection output.
- Depth validity describes whether usable depth information exists.
- Transformation validity describes whether frame conversion can be trusted structurally.
- Spatial uncertainty describes uncertainty in a spatial estimate when represented.

A confidence value shall not be reused silently to represent a different form of validity or uncertainty.

### 16.17 Configuration Traceability

Material spatial behavior controlled by configuration shall remain traceable to the applicable configuration identity or version.

Applicable configuration-controlled behavior may include:

- Camera calibration selection
- Depth-source semantics
- Unit conversion
- Representative-position estimator
- Transformation selection
- Coordinate-frame definitions

Configuration changes that alter spatial semantics shall be reviewable and shall not occur invisibly within processing logic.

### 16.18 Persistent and Controller-Facing Records

Persistent evaluation records and controller-ready outputs shall preserve the spatial metadata required by their interface contracts.

They shall not depend on transient in-memory context to recover essential:

- Frame identity
- Units
- Validity
- Transformation identity
- Spatial quantity meaning

Internal in-memory interfaces may use implementation-native structures provided the same semantics remain available.

### 16.19 Metadata Consistency

Related records shall not report contradictory spatial metadata.

Applicable consistency checks shall detect conditions such as:

- Same value associated with conflicting frame identifiers
- Same spatial quantity associated with conflicting units
- Transformation source or destination inconsistent with the value being transformed
- Ground-truth and prediction comparison using incompatible representative-position semantics
- `frame_id` being mistaken for a coordinate-frame identifier

Detected inconsistency shall produce an explicit invalid or unavailable state rather than being resolved through undocumented assumptions.

### 16.20 Schema Evolution Boundary

Material changes to spatial metadata semantics shall be documented.

Material changes include altering:

- Coordinate-frame meaning
- Axis convention
- Measurement-unit meaning
- Transformation direction
- Range semantics
- Representative-position semantics
- Validity semantics

Implementation refactoring that preserves these approved meanings does not constitute a coordinate-system architecture change.

## 17. Validity and Failure Semantics

Spatial validity is a first-class part of the SmartTruck coordinate-system architecture.

A numeric spatial value shall not be treated as valid merely because a number exists.

Failures shall propagate according to spatial dependency while preserving valid independent information where possible.

### 17.1 Common Spatial Validity States

Spatial interfaces shall preserve semantic states sufficient to distinguish:

- `valid` — required spatial conditions are satisfied
- `uncertain` — a value exists but carries documented degraded confidence or uncertainty
- `invalid` — processing determined that the value shall not be used as valid
- `unavailable` — the value could not be produced or was not provided
- `not_applicable` — the spatial quantity does not apply to the current record
- `processing_failure` — processing failed before a usable result could be produced

The exact serialized vocabulary may be refined during implementation, but these distinctions shall remain preserved.

### 17.2 Value and Validity Separation

A spatial result whose usability can vary shall preserve enough information to distinguish:

- The spatial value
- Its coordinate frame
- Its unit
- Its validity state
- Applicable failure reason

A populated XYZ vector, range, distance, or transformation shall not automatically be considered valid.

### 17.3 Unavailable Numeric Values

Invalid or unavailable spatial quantities shall not be replaced by fabricated numeric substitutes.

Examples include:

- Missing `representative_range` shall not become `0`
- Invalid `position_camera` shall not become `[0, 0, 0]`
- Failed `position_arm_base` shall not become `[0, 0, 0]`
- Unavailable arm-relative distance shall not become `0`

Zero may be represented only when zero is itself the valid documented physical value.

### 17.4 Depth and Range Validity

A depth or range sample shall not contribute to valid spatial output when applicable data is:

- Missing
- Non-numeric
- Non-finite
- Nonpositive when positive distance is required
- Outside the supported measurement range
- Associated with incompatible units
- Associated with unknown measurement semantics

Mask-associated valid depth or range support shall be sufficient for the configured representative estimator before `representative_range` is represented as valid.

### 17.5 Measurement-Semantics Validity

A numeric spatial measurement with ambiguous semantics shall not be normalized silently.

In particular, the system shall distinguish:

- Axial camera depth
- Euclidean camera-to-visible-object range

If source semantics are unknown or incompatible with the configured conversion path, SmartTruck `representative_range` shall remain invalid or unavailable.

This protects the Euclidean-range meaning established by `DEC-016`.

### 17.6 Camera-Reconstruction Validity

A valid `position_camera` requires applicable:

- Valid representative spatial measurement
- Valid image-space observation
- Valid instance-mask association
- Valid camera intrinsics
- Compatible image dimensions
- Known camera coordinate frame
- Known and compatible unit semantics
- Back-projection semantics consistent with the source measurement

If a required input fails, `position_camera` shall not be represented as valid.

### 17.7 Calibration Failure

Camera-frame spatial reconstruction shall fail explicitly when required calibration information is:

- Missing
- Structurally invalid
- Associated with the wrong camera
- Incompatible with image dimensions
- Incompatible with the applicable distortion state
- Otherwise unsuitable for the documented camera model

Calibration failure shall not be repaired through undocumented default values.

### 17.8 Coordinate-Frame Validity

A spatial value shall not be represented as valid when its required coordinate frame is:

- Missing
- Unknown
- Ambiguous
- Inconsistent with the documented axis convention
- Inconsistent with the processing stage consuming it

`frame_id` shall not be substituted for a missing coordinate-frame identifier.

### 17.9 Unit Validity

A spatial operation shall require known and compatible units for all applicable physical quantities.

Unknown, ambiguous, or incompatible units shall prevent valid:

- Back-projection
- Coordinate transformation
- Distance comparison
- Prediction-to-ground-truth comparison

Unit conversion may restore compatibility only when the conversion is explicit and documented.

### 17.10 Transformation Validity

A camera-to-arm-base transformation shall not be valid unless applicable checks confirm:

- Transformation metadata exists
- Source frame is known
- Destination frame is known
- Transformation direction is correct
- Matrix or equivalent representation is structurally valid
- Rotation is a valid rigid rotation within documented tolerance
- Translation is present
- Numeric values are finite
- Translation unit is known and compatible
- Transformation scope applies to the current scene, frame, calibration, or configuration

Failure of required transformation validation shall make `position_arm_base` unavailable or invalid.

### 17.11 Direction Failure

A mathematically valid transform used in the wrong direction is a spatial failure.

For example, using:

```text
^cT_a
```

as though it were:

```text
^aT_c
```

shall not be accepted merely because matrix multiplication succeeds.

Source and destination semantics shall determine whether the operation is valid.

### 17.12 Arm-Base Position Validity

A valid `position_arm_base` requires:

- Valid `position_camera`
- Valid camera-to-arm-base transformation
- Compatible source and destination frame semantics
- Compatible physical units

If any required dependency fails, `position_arm_base` shall not be represented as valid.

The original valid `position_camera` may remain available.

### 17.13 Distance Validity

A spatial distance shall be valid only when the positions or references used to calculate it are valid and expressed under compatible frame and unit semantics.

Camera-to-object distance may remain valid when camera-frame position is valid even if arm-base transformation fails.

Arm-to-object distance shall not remain valid when required arm-base position or arm reference is invalid.

### 17.14 Object-Level Failure Propagation

Object-level spatial failures shall propagate only to dependent quantities unless shared frame-level information is affected.

Conceptually:

```text
invalid representative range
    ↓
invalid position_camera
    ↓
invalid position_arm_base
    ↓
invalid dependent arm-relative distance
    ↓
not a valid target candidate
```

Independent information such as:

- Detection class
- Detection confidence
- Instance mask

may remain valid when its own requirements remain satisfied.

### 17.15 Transformation-Failure Propagation

When camera-frame reconstruction succeeds but the camera-to-arm-base transformation fails:

```text
valid position_camera
    ↓
invalid or unavailable position_arm_base
    ↓
invalid or unavailable arm-relative distance
```

The valid camera-frame result shall not be discarded merely because a later transformation fails.

### 17.16 Frame-Level Spatial Failure

A shared frame-level failure shall invalidate downstream spatial processing for every object that depends on the failed shared information.

Applicable examples include:

- Missing required camera calibration
- Unsynchronized RGB and depth
- Invalid shared coordinate-frame metadata
- Missing required camera-to-arm-base transformation
- Unknown shared unit semantics

When reliable spatial interpretation of the frame is impossible, downstream valid spatial output shall not be fabricated.

### 17.17 Per-Object Failure Isolation

When shared frame-level data remains valid, failure for one object shall not automatically invalidate unrelated objects.

For example, one detection may have insufficient valid mask-associated depth while another detection in the same frame has sufficient valid depth.

The valid object may continue through spatial processing independently.

### 17.18 Target-Selection Protection

An object shall not become a valid target candidate when spatial information required by the configured target-selection policy is invalid or unavailable.

Applicable disqualifying failures may include:

- Invalid representative range
- Invalid camera-frame XYZ
- Failed required coordinate transformation
- Invalid arm-base XYZ
- Invalid required arm-relative distance

This rule protects the perception-to-controller boundary from misleading spatial output.

### 17.19 Independent Validity Dimensions

SmartTruck shall not collapse all spatial processing into one undifferentiated success flag.

Examples of valid independent states include:

- Detection valid while range unavailable
- Range valid while camera reconstruction invalid because calibration is unavailable
- Camera-frame XYZ valid while transformation fails
- Camera distance valid while arm distance is unavailable
- Synthetic sample valid while one optional evaluation quantity is unavailable

Each quantity shall preserve validity according to its own dependencies.

### 17.20 Uncertainty Boundary

Uncertainty shall remain distinct from invalidity.

An `uncertain` value may exist and remain inspectable when the interface permits it, but downstream consumers shall respect the uncertainty semantics defined for that quantity.

Uncertainty shall not be represented merely by lowering unrelated detector confidence.

The exact quantitative uncertainty model may be defined during implementation when supported by the applicable requirements and evidence.

### 17.21 Ground-Truth Validity

Ground-truth validity shall remain distinct from prediction validity.

A comparison shall not proceed when authoritative ground truth is:

- Missing
- Incomplete
- Associated with the wrong scene or object
- In an incompatible coordinate frame
- In an incompatible unit
- Incompatible with the representative-position semantics being evaluated

Invalid ground truth shall be reported as an evaluation-data failure rather than automatically counted as a perception prediction error.

### 17.22 Comparison Validity

A spatial prediction-to-ground-truth comparison shall require compatible:

- Scene and observation identity
- Object association
- Coordinate frame
- Units
- Representative-position semantics
- Range semantics where applicable
- Transformation semantics where applicable

If compatibility cannot be established, the comparison shall remain unavailable or excluded explicitly.

### 17.23 Machine-Readable Spatial Error Context

Applicable spatial failures shall preserve enough machine-readable context to identify:

- Error category or code
- Processing stage
- `scene_id`
- `frame_id`
- `detection_id` when applicable
- Affected field when useful
- Human-readable diagnostic message

Transformation failures should additionally preserve applicable:

- `transform_id`
- `source_frame_id`
- `destination_frame_id`

### 17.24 Partial-Result Preservation

Valid spatial results that do not depend on a failed quantity should be preserved when doing so does not create misleading output.

For example:

- Valid detection output may survive depth failure.
- Valid camera-frame position may survive transformation failure.
- Valid camera-distance evaluation may survive arm-distance exclusion.

Partial-result preservation shall never convert an invalid dependent value into an apparently valid one.

### 17.25 Processing Failure Versus Valid Negative Outcome

A spatial processing failure shall remain distinguishable from a valid result in which no suitable object exists.

For example:

```text
NO_VALID_TARGET
```

is a valid target-selection outcome when processing completed correctly but no object satisfied the required criteria.

It is not equivalent to:

- Input-validation failure
- Camera-calibration failure
- Spatial-reconstruction failure
- Transformation-processing failure

### 17.26 Controller-Facing Failure Semantics

Controller-ready output shall preserve applicable:

- Object-level spatial validity
- Unavailable spatial values
- Coordinate-frame identity
- Unit identity
- Transformation failure
- Distance failure
- Target-selection state
- Error context

A controller-facing record shall not appear spatially complete through fabricated values when required spatial processing failed.

### 17.27 Recovery Boundary

Phase 3 defines spatial failure detection and propagation semantics rather than implementation-specific recovery algorithms.

Future implementation may define controlled recovery behavior when justified, provided recovery does not:

- Fabricate measurements
- Guess unknown coordinate frames
- Guess unknown units
- Hide transformation-direction errors
- Substitute incompatible calibration
- Treat axial depth silently as Euclidean range
- Reintroduce invalid objects into target selection

## 18. Coordinate-System Verification

Coordinate-system verification shall confirm that the SmartTruck spatial conventions are explicit, internally consistent, traceable to approved requirements and decisions, and suitable to guide later implementation and executable testing.

Because this Phase 3 artifact defines architecture rather than software implementation, verification shall rely primarily on document inspection, mathematical consistency review, traceability review, and controlled spatial walkthroughs.

### 18.1 Verification Objectives

Coordinate-system review shall confirm that:

- Image coordinates are defined explicitly.
- Camera-frame origin, axes, direction, and handedness are explicit.
- Arm-base-frame origin, axes, direction, and handedness are explicit.
- Synthetic world-frame meaning is explicit.
- `frame_id` remains distinct from coordinate-frame identifiers.
- Canonical physical units are explicit.
- Depth and Euclidean range semantics remain distinguishable.
- `representative_range` follows the Euclidean meaning established by `DEC-016`.
- Camera back-projection equations match the actual source measurement semantics.
- Camera-frame and arm-base-frame positions remain distinct.
- Transformation direction is explicit.
- Transformation notation is unambiguous.
- Rotation and translation representation preserve rigid-body semantics.
- Prediction and ground-truth coordinate conventions are compatible when compared.
- Invalid frames, units, calibration, or transforms cannot produce apparently valid downstream spatial values.
- Robotics-control meaning is not inferred from arm-base position alone.

### 18.2 Verification Methods

Applicable Phase 3 coordinate-system verification methods include:

| Method | Purpose |
| --- | --- |
| Document inspection | Confirm all required frame, axis, unit, and transformation conventions are explicitly defined |
| Requirement traceability | Confirm approved spatial requirements map to the defined conventions |
| Decision consistency review | Confirm coordinate semantics do not contradict approved engineering decisions |
| Mathematical review | Confirm back-projection, inversion, and transformation relationships are internally consistent |
| Frame walkthrough | Confirm a point can be traced correctly between image, camera, world, and arm-base representations |
| Unit walkthrough | Confirm physical values are not combined under incompatible units |
| Failure-path walkthrough | Confirm invalid calibration, frames, units, or transforms propagate correctly |
| Synthetic-reference walkthrough | Confirm Blender-known geometry can validate SmartTruck spatial conventions |
| Prediction-ground-truth review | Confirm quantitative comparison requires compatible spatial semantics |
| Scope-boundary review | Confirm coordinate outputs do not imply robot-control feasibility |

### 18.3 Image-to-Camera Axis Sanity Checks

Controlled verification shall confirm the Section 6 and Section 7 relationship.

For an ideal pinhole camera with valid axial depth:

- A point at the principal point should reconstruct with approximately `X_c = 0`.
- A point at the principal point should reconstruct with approximately `Y_c = 0`.
- A point in front of the camera should have positive `Z_c`.
- Increasing image coordinate `u` relative to `c_x` should produce positive `X_c`.
- Increasing image coordinate `v` relative to `c_y` should produce positive `Y_c`.

These checks shall help detect:

- Horizontal-axis inversion
- Vertical-axis inversion
- Incorrect optical-axis direction
- Incorrect principal-point handling

### 18.4 Axial-Depth Back-Projection Check

For a valid axial-depth sample `z` at image location `(u, v)`, verification shall confirm consistency with:

```text
X_c = (u - c_x) * z / f_x
Y_c = (v - c_y) * z / f_y
Z_c = z
```

A controlled example shall confirm that axial depth is interpreted as camera-axis `Z_c` rather than Euclidean range.

### 18.5 Euclidean-Range Back-Projection Check

For a valid Euclidean range `r`, verification shall confirm that:

```text
d = K^-1 q
d_hat = d / ||d||
p_c = r * d_hat
```

and therefore, subject to documented numerical tolerance:

```text
||p_c|| ≈ r
```

This check shall explicitly verify the `DEC-016` representative-range semantics.

### 18.6 Axial Depth Versus Euclidean Range Check

A controlled point away from the optical axis shall be used to verify that:

```text
Z_c != ||p_c||
```

in the general case.

The test shall demonstrate that axial depth and Euclidean range are not interchangeable for off-axis geometry.

This verification protects against silently substituting RGB-D axial depth for SmartTruck `representative_range`.

### 18.7 Camera-Frame Handedness Check

Verification shall confirm the camera-frame relationship:

```text
+X_c x +Y_c = +Z_c
```

under the documented right-handed convention.

Known basis directions or equivalent controlled points shall be inspected to ensure the configured frame is not reflected or left-handed accidentally.

### 18.8 Arm-Base-Frame Handedness Check

Verification shall confirm the arm-base relationship:

```text
+X_a x +Y_a = +Z_a
```

using the Section 8 definitions:

- `+X_a` forward into the nominal local manipulation workspace
- `+Y_a` left
- `+Z_a` upward

The check shall verify that the implemented frame orientation matches the documented right-handed convention.

### 18.9 Camera-to-Arm Transformation Check

For a known valid camera-frame point and known valid:

```text
^aT_c
```

verification shall confirm:

```text
p_a = ^aT_c p_c
```

under the column-vector and homogeneous-coordinate conventions defined in Section 13.

The result shall be checked against an independently known or derived arm-base-frame reference.

### 18.10 Transformation-Direction Check

Verification shall explicitly test that:

```text
^aT_c
```

and:

```text
^cT_a
```

are not treated as interchangeable.

Applying the inverse transformation in place of the required forward transformation shall be detected as a direction mismatch when metadata declares incompatible source and destination frames.

### 18.11 Transformation-Inverse Check

For a valid rigid transformation, verification shall confirm conceptually:

```text
^cT_a = (^aT_c)^-1
```

and a round-trip point transformation should satisfy approximately:

```text
p_c ≈ ^cT_a (^aT_c p_c)
```

within documented numerical tolerance.

### 18.12 Transformation-Composition Check

When world-relative poses are used, verification shall confirm:

```text
^aT_c = ^aT_w ^wT_c
```

and, when authoritative world poses are available:

```text
^aT_c = (^wT_a)^-1 ^wT_c
```

The test shall verify both matrix order and intermediate-frame compatibility.

### 18.13 Rigid-Transform Structure Check

A candidate transformation shall be reviewed or tested for applicable:

- `4 x 4` structure
- Finite numeric values
- Final row approximately `[0, 0, 0, 1]`
- Rotation orthonormality
- Rotation determinant approximately `+1`
- Translation completeness
- Known translation unit
- Explicit source frame
- Explicit destination frame

Transforms containing reflection, scaling, malformed rotation, or ambiguous direction shall not pass as valid rigid transforms.

### 18.14 Unit-Consistency Check

Controlled verification shall confirm that spatial calculations use compatible units.

Representative cases shall include:

- Position in meters with translation in meters
- Explicit millimeter-to-meter conversion
- Rejection of unknown units
- Rejection of silently mixed meter and millimeter values

Where evaluation reports errors in millimeters, the conversion from canonical meters shall be explicit.

### 18.15 Blender World-to-SmartTruck Camera Check

Controlled synthetic scenes shall verify conversion from Blender world-relative geometry into the SmartTruck camera frame.

Known world points shall confirm that the resulting SmartTruck camera coordinates follow:

- `+X_c` image right
- `+Y_c` image down
- `+Z_c` forward

The verification shall detect accidental reuse of Blender-native camera-axis semantics without the required conversion.

### 18.16 Blender World-to-Arm-Base Check

Controlled synthetic scenes shall verify that known world points transformed into the arm-base frame follow:

- `+X_a` forward
- `+Y_a` left
- `+Z_a` upward

The check shall confirm that Blender object or reference-frame axes are not treated automatically as SmartTruck arm-base axes.

### 18.17 Ground-Truth Compatibility Check

Before quantitative spatial comparison, verification shall confirm compatibility of:

- Scene identity
- Observation identity
- Object association
- Coordinate frame
- Position unit
- Representative-position semantics
- Range semantics
- Applicable transformation relationship

An incompatible prediction and ground-truth pair shall be excluded or reported explicitly rather than producing a misleading numeric error.

### 18.18 Representative-Position Compatibility Check

A controlled synthetic evaluation shall verify that Blender object origin or complete geometric center is not automatically used as ground truth for the representative visible-object position.

The evaluation reference shall match the configured representative-position semantics.

If the implementation changes the representative estimator, the compatible ground-truth construction shall be reviewed accordingly.

### 18.19 Invalid Calibration Walkthrough

A verification walkthrough shall confirm that missing or incompatible camera calibration prevents valid camera-frame reconstruction.

Expected behavior shall include:

- No valid `position_camera`
- No valid dependent `position_arm_base`
- No valid dependent arm-relative distance
- Explicit failure context
- Preservation of independent valid detection information where applicable

### 18.20 Invalid Transformation Walkthrough

A walkthrough shall confirm that a valid camera-frame position combined with invalid or unavailable camera-to-arm-base transformation metadata results in:

- Preserved valid `position_camera`
- Invalid or unavailable `position_arm_base`
- Invalid or unavailable dependent arm-relative distance
- Explicit transformation failure
- Exclusion from target candidacy when valid arm-base data is required

### 18.21 Frame-Mismatch Walkthrough

A controlled case shall attempt to apply a transformation whose declared `source_frame_id` does not match the coordinate frame of the input point.

The transformation shall be rejected rather than applied numerically.

A comparable check shall cover incorrect destination-frame semantics.

### 18.22 Missing-Unit Walkthrough

A controlled case shall provide otherwise numeric spatial data with unknown or missing physical units.

The applicable spatial operation shall remain invalid or unavailable until unit compatibility is established explicitly.

No default unit shall be guessed.

### 18.23 Per-Object Failure-Isolation Walkthrough

A multi-object frame shall demonstrate that one object's spatial failure does not invalidate unrelated objects when shared frame-level metadata remains valid.

For example:

- Object A has insufficient valid mask-associated depth.
- Object B has valid mask-associated depth and valid spatial reconstruction.

Object B may continue through spatial processing while Object A remains spatially invalid.

### 18.24 Frame-Level Failure Walkthrough

A controlled frame-level failure shall demonstrate that shared invalid metadata prevents all dependent spatial processing.

Representative cases may include:

- Missing required camera calibration
- Unsynchronized RGB and depth
- Invalid shared coordinate-frame definition
- Missing required frame-level transform metadata

The controller-ready result shall preserve the applicable failure state rather than fabricate spatial values.

### 18.25 Prediction and Ground-Truth Separation Check

Verification shall confirm that authoritative Blender answer data remains separate from predicted perception output.

Ground-truth:

- Masks
- Ranges
- Positions
- Dimensions
- Poses

shall not enter the normal prediction path unless a controlled experiment explicitly declares that substitution.

### 18.26 Requirement and Decision Traceability

Coordinate-system verification shall confirm that the artifact remains traceable to applicable approved requirements and decisions, including:

- Depth semantics and units
- Camera-frame XYZ
- Explicit frame identification
- Camera calibration
- Transformation validation and traceability
- Distance-frame compatibility
- `NFR-QUAL-02`
- `DEC-006`
- `DEC-007`
- `DEC-008`
- `DEC-009`
- `DEC-016`

Detailed architecture-to-requirement mapping shall be maintained in `architecture_traceability.md`.

### 18.27 Artifact Completion Checks

Before `coordinate_systems.md` is committed as complete, checks shall include:

- Review for unresolved `TODO`, `TBD`, `FIXME`, or placeholder content
- Review for undefined coordinate-frame terms
- Review for contradictory axis conventions
- Review for inconsistent handedness
- Review for ambiguous physical units
- Review for ambiguous depth-versus-range semantics
- Review for transformation-direction inconsistencies
- Review for matrix-notation inconsistencies
- Review for prediction and ground-truth semantic mismatch
- Review for fabricated unavailable-value behavior
- Review for hidden robotics-control assumptions
- Review for unsupported safety, operational, real-time, or physical-performance claims
- Review for employer-specific or proprietary public-facing content
- Verification that referenced FR, NFR, and DEC identifiers resolve
- Git diff inspection
- `git diff --check`

### 18.28 Verification Boundary

Passing Phase 3 coordinate-system verification does not demonstrate that spatial perception accuracy targets have been achieved.

It demonstrates that the coordinate frames, measurement semantics, units, transformation conventions, ground-truth relationships, and failure rules are sufficiently explicit and internally consistent to support later implementation and executable verification.

Quantitative performance evidence shall be produced only through controlled implementation and evaluation after the applicable architecture gate authorizes that work.

## 19. Phase 3 Coordinate-System Status

This coordinate-system artifact is structurally complete for Phase 3 architecture work.

It defines the SmartTruck MVP spatial conventions required to support later implementation, including:

- Image and pixel coordinates
- Camera coordinate frame
- Mechanical-arm base coordinate frame
- Synthetic Blender world frame
- Coordinate-frame identifiers
- Axis directions and handedness
- Canonical physical units
- Axial-depth and Euclidean-range semantics
- `DEC-016` representative-range semantics
- Camera intrinsics and back-projection
- Camera-to-arm-base transformation relationship
- Transformation direction and notation
- Rigid-transform representation
- Synthetic ground-truth coordinate conventions
- Spatial metadata and traceability
- Validity and failure propagation
- Coordinate-system verification expectations

The artifact preserves the approved distinction between:

- Observation identity and coordinate-frame identity
- Axial camera depth and Euclidean representative range
- Camera-frame position and arm-base-frame position
- Predicted spatial values and authoritative synthetic ground truth
- Spatial coordinate availability and robotic reachability or motion feasibility

This document does not authorize implementation.

Phase 3 remains in progress until the remaining architecture artifacts are completed, traced to the approved requirements and decisions, and reviewed through the Phase 3 gate.

Remaining Phase 3 artifacts include:

- `architecture_traceability.md`
- `phase_gate.md`

Implementation may begin only after the applicable Phase 3 architecture gate is approved.

Before this artifact is committed, the Engineering OS completion checks defined in Section 18.27 shall be executed, including requirement and decision resolution, scope review, repository diff inspection, and whitespace verification.
