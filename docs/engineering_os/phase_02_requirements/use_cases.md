# SmartTruck Use Cases

## Document Control

| Field | Value |
|---|---|
| Project | SmartTruck Unloading System |
| Engineering OS phase | Phase 2 — Requirements Analysis |
| Document | Use Cases |
| Version | 0.1 |
| Status | Draft |
| Date | 2026-08-06 |
| Owner | Tewodros Asrat |

## 1. Purpose

This document defines how external actors interact with the SmartTruck perception prototype.

The use cases describe the expected system behavior from input through controller-ready output. They will later be used to derive functional requirements, interface requirements, failure-handling requirements, and acceptance tests.
## 2. System Boundary

The SmartTruck perception prototype begins when synchronized scene data is available and ends when structured spatial information is produced for a simulated central controller.

### Inputs

The system may receive:

- RGB image or video frame
- Depth map
- Instance mask ground truth
- Camera parameters
- Camera pose
- Object metadata
- Mechanical-arm reference pose
- Scene and frame identifiers
- Configuration values

### Outputs

The system may produce:

- Detected package and bin instances
- Object boundaries or masks
- Validated depth values
- Object XYZ positions
- Camera-to-object distances
- Arm-to-object distances
- Measurement-validity indicators
- Selected-target identifier
- Controller-ready JSON
- Visualization output
- Evaluation records

### Outside the System Boundary

The following remain outside the initial prototype:

- Physical package grasping
- Actuator control
- Inverse kinematics
- Collision-free motion planning
- Safety-rated stopping
- Physical unloading execution
## 3. Primary Actor

The primary actor is the simulated central controller.

The controller requests or receives spatial information about visible packages and bins so that later robotic subsystems could use the data for target selection, grasp planning, and motion planning.

## 4. Supporting Actors and Systems

Supporting actors and systems include:

- Blender scene generator
- Synthetic-data exporter
- RGB camera simulation
- Depth-sensor simulation
- Detection or segmentation model
- Spatial-geometry module
- Target-selection module
- Visualization module
- Evaluation module
## 5. UC-01 — Generate Spatial Package Data

### Use-Case Goal

Convert RGB and depth scene data into validated three-dimensional package or bin information for a simulated central controller.

### Trigger

A new synchronized RGB frame, depth map, and required scene metadata become available.

### Preconditions

- RGB data is available.
- Corresponding depth data is available.
- Camera parameters are known.
- Camera pose is known or fixed.
- Mechanical-arm reference data is available.
- Coordinate frames and units are defined.
- Required configuration values are valid.
### Main Success Flow

1. The system loads the RGB frame and corresponding depth data.
2. The system validates that the required camera and scene metadata are available.
3. The system detects or segments visible packages and bins.
4. The system assigns a unique identifier to each detected instance.
5. The system extracts an instance segmentation mask for each detected object used for spatial processing; a bounding box may also be retained as auxiliary visualization or detection output.
6. The system associates valid depth values with each detected instance.
7. The system calculates a representative three-dimensional position for each valid object.
8. The system transforms object positions into the required coordinate frame.
9. The system calculates the distance from the mechanical-arm reference to each valid object.
10. The system evaluates object validity and measurement confidence.
11. The system applies the documented target-selection rule.
12. The system selects one valid object or reports that no valid target exists.
13. The system generates controller-ready JSON.
14. The system produces visualization and evaluation records.
### Success Postconditions

- Every valid detected object has a unique identifier.
- Every valid detected object has associated depth information.
- Every valid detected object has a three-dimensional position.
- Every valid detected object has an arm-relative distance.
- One object is selected, or the system explicitly reports that no valid target exists.
- Controller-ready JSON is generated.
- Visualization and evaluation records are available.
### Alternative and Failure Flows

#### AF-01 — No Object Detected

The system returns an empty object list and reports `NO_OBJECTS_DETECTED`.

#### AF-02 — Invalid Depth

The affected object is marked invalid for spatial processing and is excluded from target selection.

#### AF-03 — Missing Camera Metadata

The frame is rejected for spatial processing, and the missing metadata is reported.

#### AF-04 — Coordinate Transformation Failure

The system does not produce an arm-relative distance for the affected object and reports a transformation error.

#### AF-05 — No Valid Target

The system returns the detected objects but reports that no object satisfies the target-selection criteria.
#### AF-06 — Low Detection Confidence

The object is marked uncertain and is excluded from target selection when its confidence is below the configured threshold.

#### AF-07 — Object Outside the Configured Local Perception Workspace

The system may continue to report an object that is visible but outside the configured local manipulation/perception workspace.

The object shall be marked unavailable for perception-level target selection because it is outside the validated local sensing region.

This status shall not be interpreted as a robotic reachability determination.

**Decision basis:** DEC-009, DEC-012

#### AF-08 — Multiple Valid Targets

The system ranks valid objects using the documented target-selection rule and selects the highest-ranked object.

#### AF-09 — Missing Arm-Reference Metadata

The system may report camera-relative object positions, but it does not calculate arm-relative distance or select a target.

#### AF-10 — Unsynchronized RGB and Depth Data

The frame is rejected, and the system reports that the RGB and depth inputs cannot be safely associated.
### Related Stakeholder Needs

- SN-OPS-02
- SN-OPS-03
- SN-OPS-04
- SN-CTRL-01
- SN-CTRL-02
- SN-CTRL-03
- SN-CTRL-04
- SN-CTRL-05
- SN-CTRL-06
- SN-CTRL-07
- SN-CV-03
- SN-CV-04
- SN-MECH-02
- SN-MECH-04
- SN-SW-02
- SN-SW-06
## 6. UC-02 — Evaluate Predictions Against Blender Ground Truth

### Use-Case Goal

Compare predicted object detections and spatial measurements with Blender-generated ground truth.

### Trigger

A processed evaluation frame contains both predicted outputs and corresponding ground-truth metadata.

### Preconditions

- Predicted object results are available.
- Ground-truth object identifiers and classes are available.
- Ground-truth depth and object coordinates are available.
- Camera and coordinate-frame metadata are valid.
- Prediction and ground-truth records refer to the same scene and frame.
### Main Success Flow

1. The system matches predicted objects with corresponding ground-truth objects.
2. The system compares predicted class labels with ground-truth class labels.
3. The system calculates detection or segmentation metrics.
4. The system compares predicted depth with ground-truth depth.
5. The system compares predicted XYZ position with ground-truth position.
6. The system compares predicted arm-to-object distance with ground-truth distance.
7. The system records per-object errors.
8. The system calculates aggregate evaluation metrics.
9. The system stores representative successes and failures.
10. The system generates evaluation tables and visualizations.
### Success Postconditions

- Per-object prediction errors are recorded.
- Aggregate detection or segmentation metrics are available.
- Aggregate depth-error metrics are available.
- Aggregate XYZ-position error metrics are available.
- Aggregate arm-to-object distance error metrics are available.
- Representative success and failure cases are preserved.
- Evaluation results can be traced to the correct scene and frame.
### Alternative and Failure Flows

#### AF-02-01 — Ground Truth Missing

The evaluation is skipped for the affected frame, and the missing ground-truth data is reported.

#### AF-02-02 — Prediction and Ground Truth Do Not Match

Unmatched predictions are recorded as false positives, and unmatched ground-truth objects are recorded as false negatives.

#### AF-02-03 — Invalid Ground-Truth Metadata

The affected measurement is excluded from aggregate calculations, and the validation error is recorded.

#### AF-02-04 — Coordinate-Frame Mismatch

Spatial errors are not calculated until the prediction and ground-truth values are represented in compatible coordinate frames.

#### AF-02-05 — Incomplete Prediction

Available metrics are calculated, while unavailable measurements are marked as missing rather than assigned artificial values.
### Related Stakeholder Needs

- SN-CV-04
- SN-CV-05
- SN-CV-06
- SN-CV-07
- SN-SW-05
- SN-SW-06
- SN-REV-02
- SN-REV-03
- SN-REV-04
## 7. UC-03 — Generate Synchronized Synthetic Scene Data

### Use-Case Goal

Generate reproducible RGB images, instance masks, depth maps, and metadata from Blender for perception development and evaluation.

### Trigger

The user starts the synthetic-data export process using a valid Blender scene and dataset configuration.

### Preconditions

- The Blender scene opens without critical errors.
- Packages, bins, camera objects, and arm-reference objects follow the documented naming convention.
- Camera parameters are defined.
- Scene units are defined.
- Output directories are available.
- Dataset configuration and random seeds are valid.
### Main Success Flow

1. The system loads the configured Blender scene.
2. The system applies the selected scene configuration and random seed.
3. The system positions packages, bins, camera objects, and arm-reference objects.
4. The system renders the RGB image.
5. The system generates the corresponding instance mask.
6. The system generates the corresponding depth map.
7. The system exports camera parameters and camera pose.
8. The system exports object identifiers, classes, dimensions, and coordinates.
9. The system exports the mechanical-arm reference pose.
10. The system assigns matching scene and frame identifiers to all outputs.
11. The system validates that the required files and metadata were generated.
12. The system stores the sample in the configured dataset directory.
### Success Postconditions

- RGB, mask, depth, and metadata files are generated for the same scene and frame.
- Every exported sample has a unique scene and frame identifier.
- Camera parameters and pose are recorded.
- Object identifiers, classes, dimensions, and coordinates are recorded.
- Mechanical-arm reference data is recorded.
- File paths and metadata references are internally consistent.
- The generated sample passes the required validation checks.
- A nominal synthetic-scene lighting configuration is defined, with allowable lighting variation documented for dataset generation.
### Alternative and Failure Flows

#### AF-03-01 — Blender Scene Validation Failure

The export process stops, and the system reports the missing or invalid scene objects.

#### AF-03-02 — Missing Camera Configuration

The sample is not exported until valid camera parameters and pose information are available.

#### AF-03-03 — Missing Object Metadata

The affected object is excluded from the validated dataset, and the missing metadata is recorded.

#### AF-03-04 — Output File Generation Failure

The incomplete sample is rejected and is not added to the validated dataset.

#### AF-03-05 — Identifier Mismatch

The sample fails validation when the RGB image, mask, depth map, and metadata do not share matching scene and frame identifiers.

#### AF-03-06 — Invalid Depth Output

The affected sample is rejected when the depth map contains invalid values that cannot be explained by the documented sensor or rendering model.
### Related Stakeholder Needs

- SN-CV-01
- SN-CV-02
- SN-CV-03
- SN-CV-04
- SN-MECH-01
- SN-MECH-02
- SN-MECH-03
- SN-SW-02
- SN-SW-03
- SN-SW-04
- SN-SW-06
- SN-SW-07
- SN-REV-02
- SN-REV-03
## 8. Use-Case Priorities

| Use case | Priority | Initial release |
|---|---|---|
| UC-01 — Generate Spatial Package Data | Must | Required |
| UC-02 — Evaluate Predictions Against Blender Ground Truth | Must | Required |
| UC-03 — Generate Synchronized Synthetic Scene Data | Must | Required |

All three use cases must be implemented or supported before the initial SmartTruck portfolio release can pass validation.
