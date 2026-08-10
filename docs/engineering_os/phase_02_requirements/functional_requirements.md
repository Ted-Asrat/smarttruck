# SmartTruck Functional Requirements

## Document Control

| Field | Value |
|---|---|
| Project | SmartTruck Unloading System |
| Engineering OS phase | Phase 2 — Requirements Analysis |
| Document | Functional Requirements |
| Version | 0.1 |
| Status | Draft |
| Date | 2026-08-06 |
| Owner | Tewodros Asrat |

## 1. Purpose

This document defines the functional behavior required from the SmartTruck perception prototype.

Each requirement uses a unique identifier and the word **shall** to describe mandatory system behavior.

These requirements are derived from:

- The Phase 1 project charter
- Stakeholder needs
- UC-01 — Generate Spatial Package Data
- UC-02 — Evaluate Predictions Against Blender Ground Truth
- UC-03 — Generate Synchronized Synthetic Scene Data
## 2. Requirement Format

Each functional requirement contains:

- **Requirement ID**
- **Requirement statement**
- **Source**
- **Priority**
- **Verification method**

### Requirement Priorities

- **Must:** Required for the initial portfolio release.
- **Should:** Important but may be limited if time or technical constraints require.
- **Could:** Optional enhancement or future work.

### Verification Methods

- **Inspection:** Review documentation, configuration, or generated files.
- **Test:** Execute the system with controlled inputs and compare the result with expected output.
- **Analysis:** Calculate or evaluate performance using recorded data.
- **Demonstration:** Observe the required behavior in an end-to-end workflow.
## 3. Input and Data-Synchronization Requirements

### FR-DATA-01 — Load RGB Input

**Requirement:**
The system shall load an RGB image or video frame using a supported file format.

**Source:**
UC-01, SN-CV-01

**Priority:**
Must

**Verification method:**
Test the system with a valid RGB input and confirm that the image is loaded without modification to its expected dimensions and channel structure.
### FR-DATA-02 — Load Depth Input

**Requirement:**

The system shall load the depth map corresponding to the current RGB image or video frame.

**Source:**

UC-01, SN-CV-01, SN-CTRL-02

**Priority:**

Must

**Verification method:**

Test the system with a valid RGB-depth pair and confirm that the depth map is loaded with the expected dimensions, numeric data type, units, and frame identifier.
### FR-DATA-03 — Verify RGB and Depth Synchronization

**Requirement:**

The system shall verify that the RGB input and depth input refer to the same scene and frame before spatial processing begins.

**Source:**

UC-01, AF-10, SN-CTRL-07, SN-SW-06

**Priority:**

Must

**Verification method:**

Provide matching and mismatched RGB-depth pairs. Confirm that matching pairs are accepted and mismatched pairs are rejected with a clear synchronization error.
### FR-DATA-04 — Load Scene Metadata

**Requirement:**

The system shall load the metadata required for spatial processing, including scene identifier, frame identifier, camera parameters, camera pose, coordinate-frame definitions, and measurement units.

**Source:**

UC-01, SN-CV-03, SN-CTRL-04, SN-SW-02

**Priority:**

Must

**Verification method:**

Provide a valid metadata file and confirm that all required fields are loaded. Then remove one required field and confirm that the system rejects the input with a clear validation error.
### FR-DATA-05 — Load Mechanical-Arm Reference Data

**Requirement:**

The system shall load the mechanical-arm reference position or pose required for arm-relative spatial calculations.

**Source:**

UC-01, SN-CTRL-03, SN-MECH-02

**Priority:**

Must

**Verification method:**

Provide valid arm-reference metadata and confirm that the position or pose is loaded with its coordinate-frame name and units. Then remove the arm-reference data and confirm that arm-relative distance calculation is disabled with a clear error status.
### FR-DATA-06 — Validate Required Input Data

**Requirement:**

The system shall validate all required RGB, depth, camera, scene, coordinate-frame, unit, and arm-reference data before running spatial calculations.

**Source:**

UC-01, SN-CTRL-07, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the system with a complete valid input set and confirm that processing begins. Then remove each required input individually and confirm that processing stops with a clear error identifying the missing or invalid data.
## 4. Object Detection and Segmentation Requirements

### FR-DET-01 — Detect Supported Object Classes

**Requirement:**

The system shall detect visible objects belonging to the supported classes `package` and `bin`.

**Source:**

UC-01, SN-OPS-02, SN-CV-02, SN-CTRL-01

**Priority:**

Must

**Verification method:**

Run the system on controlled synthetic scenes containing packages, bins, and both classes together. Confirm that supported objects are detected and assigned the correct class label.
### FR-DET-02 — Assign Unique Object Identifiers

**Requirement:**

The system shall assign a unique identifier to every detected package or bin instance within a processed frame.

**Source:**

UC-01, SN-CTRL-01

**Priority:**

Must

**Verification method:**

Run the system on a synthetic scene containing multiple packages and bins. Confirm that every detected instance receives one unique identifier and that no identifier is duplicated within the frame.
### FR-DET-03 — Produce Instance Segmentation Masks

**Requirement:**

The system shall produce an instance segmentation mask for each detected package or bin that is used for spatial processing.

Bounding boxes may also be produced for visualization, debugging, or auxiliary detection output, but they shall not substitute for the instance mask when associating depth with an object.

**Source:**

UC-01, SN-CTRL-01, SN-CV-01, DEC-005

**Priority:**

Must

**Verification method:**

Run the system on a controlled synthetic scene and confirm that every detected object used for spatial processing has an instance segmentation mask associated with the correct object identifier. Confirm that any bounding-box output is treated only as auxiliary information.
### FR-DET-04 — Report Detection Confidence

**Requirement:**

The system shall report a confidence value for every detected package or bin.

**Source:**

UC-01, AF-06, SN-CTRL-07, SN-CV-05

**Priority:**

Must

**Verification method:**

Run the system on a controlled synthetic scene and confirm that every detected object includes a numeric confidence value associated with its object identifier.
### FR-DET-05 — Apply Detection Confidence Threshold

**Requirement:**

The system shall compare each detection confidence value with a configurable minimum-confidence threshold.

**Source:**

UC-01, AF-06, SN-SAFE-03, SN-CTRL-07, SN-SW-03

**Priority:**

Must

**Verification method:**

Run the system with detections above and below the configured threshold. Confirm that detections below the threshold are marked uncertain or excluded from target selection, while detections above the threshold remain eligible for further processing.
### FR-DET-06 — Handle Frames With No Detected Objects

**Requirement:**

The system shall return an empty object list and the status `NO_OBJECTS_DETECTED` when no supported package or bin is detected in a valid input frame.

**Source:**

UC-01, AF-01, SN-OPS-04, SN-CTRL-05, SN-CTRL-07

**Priority:**

Must

**Verification method:**

Run the system on a valid synthetic frame containing no supported objects. Confirm that the system completes without crashing, returns an empty object list, produces the status `NO_OBJECTS_DETECTED`, and does not select a target.
### FR-DET-07 — Report Visibility or Occlusion Status

**Requirement:**

The system shall report a documented visibility or occlusion status for each detected package or bin used in spatial processing.

The status shall describe whether the available visible geometry is sufficient for the MVP spatial measurements and shall not imply reconstruction of hidden object surfaces.

**Source:**

UC-01, SN-CTRL-07, SN-CV-06, DEC-006, DEC-007

**Priority:**

Must

**Verification method:**

Run the system on synthetic scenes containing fully visible and partially occluded objects. Confirm that each detected object receives the appropriate visibility or occlusion status and that the status is associated with the correct object identifier.
## 5. Depth-Processing Requirements

### FR-DEPTH-01 — Associate Depth Using the Instance Mask

**Requirement:**

The system shall associate depth values with each detected object using only pixels contained within that object’s instance segmentation mask.

Depth values from the full bounding-box region shall not be used as the primary source for spatial measurement.

**Source:**

UC-01, SN-CTRL-02, SN-CV-01, DEC-005

**Priority:**

Must

**Verification method:**

Run the system on a synthetic scene containing adjacent or partially overlapping objects at different known depths. Confirm that the depth samples associated with each object come from its instance-mask region and are not contaminated by background pixels or neighboring objects inside the bounding box.
### FR-DEPTH-02 — Reject Invalid Depth Values

**Requirement:**

The system shall identify and reject invalid depth values, including missing, non-numeric, non-positive, infinite, or out-of-range measurements.

**Source:**

UC-01, AF-02, SN-OPS-04, SN-CTRL-07, SN-SW-06

**Priority:**

Must

**Verification method:**

Provide depth maps containing valid and invalid values. Confirm that invalid values are excluded from spatial calculations, the affected object is marked invalid when insufficient valid depth remains, and no invalid value is silently replaced with a valid measurement.
### FR-DEPTH-03 — Calculate Representative Object Range

**Requirement:**

The system shall calculate one representative camera-to-visible-object range value for each valid detected object using depth samples contained within that object’s instance segmentation mask.

For the SmartTruck MVP, this representative range describes the distance from the camera to the visible object surface used for spatial reconstruction. It shall not be interpreted as the package’s full physical depth dimension.

**Source:**

UC-01, SN-CTRL-02, SN-CV-04, DEC-005, DEC-006

**Priority:**

Must

**Verification method:**

Run the system on synthetic objects positioned at known camera-relative distances. Confirm that the representative object range is calculated from valid mask-associated depth samples and can be compared with Blender-generated camera-to-visible-object ground truth.
### FR-DEPTH-04 — Report Object-Range Validity

**Requirement:**

The system shall report whether the representative camera-to-visible-object range for each detected object is valid for subsequent three-dimensional spatial calculations.

**Source:**

UC-01, AF-02, SN-OPS-04, SN-CTRL-07, SN-SW-06, DEC-006

**Priority:**

Must

**Verification method:**

Run the system with objects containing both sufficient valid mask-associated range data and insufficient or invalid range data. Confirm that each object receives the correct range-validity status and that objects with invalid range are excluded from subsequent XYZ-position and target-selection calculations.
### FR-DEPTH-05 — Preserve Depth Units

**Requirement:**

The system shall preserve and report the measurement units associated with depth values throughout the spatial-processing pipeline.

**Source:**

UC-01, SN-CTRL-04, SN-CV-03, SN-SW-02

**Priority:**

Must

**Verification method:**

Run the system with valid depth input whose units are explicitly defined. Confirm that the same units are carried into the representative object-depth output and are available to downstream XYZ-position and distance calculations.
### FR-DEPTH-06 — Report Depth Coverage

**Requirement:**

The system shall calculate and report the proportion of valid depth samples within each detected object region.

**Source:**

UC-01, AF-02, SN-CTRL-07, SN-CV-05

**Priority:**

Should

**Verification method:**

Run the system on synthetic objects with complete, partial, and sparse valid depth coverage. Confirm that each object receives a depth-coverage value and that the reported value reflects the proportion of valid depth samples within the object region.
## 6. Three-Dimensional Geometry Requirements

### FR-GEO-01 — Calculate Camera-Frame Object XYZ Position

**Requirement:**

The system shall calculate a representative three-dimensional XYZ position in the camera coordinate frame for each detected object that has valid mask-associated range data and valid camera calibration metadata.

The calculated position shall represent visible and measurable object geometry and shall not imply complete reconstruction of hidden object surfaces.

**Source:**

UC-01, SN-CTRL-02, SN-CV-04, SN-MECH-01, DEC-006, DEC-007, DEC-008

**Priority:**

Must

**Verification method:**

Run the system on synthetic scenes for which Blender provides a ground-truth camera-frame reference position defined using the same representative-position convention as the perception algorithm. Confirm that each valid detected object receives a camera-frame XYZ position that can be compared directly with that corresponding ground-truth reference.
### FR-GEO-02 — Identify Camera-Frame XYZ Coordinates

**Requirement:**

The system shall explicitly identify every initially reconstructed object XYZ position as being expressed in the camera coordinate frame.

The reported position shall include or reference an unambiguous camera coordinate-frame identifier.

**Source:**

UC-01, SN-CTRL-04, SN-MECH-06, SN-SW-02, DEC-008

**Priority:**

Must

**Verification method:**

Run the system on a valid synthetic scene and confirm that every initially reconstructed XYZ object position includes or references the expected camera coordinate-frame identifier.
### FR-GEO-03 — Back-Project RGB-D Measurements Into the Camera Frame

**Requirement:**

The system shall use documented camera intrinsic calibration parameters to back-project valid image-space object measurements and mask-associated range values into three-dimensional coordinates in the camera coordinate frame.

**Source:**

UC-01, SN-CV-03, SN-CTRL-02, SN-SW-02, DEC-008

**Priority:**

Must

**Verification method:**

Run the system on synthetic scenes with known camera intrinsics and known object positions. Confirm that the reconstructed camera-frame XYZ coordinates correspond to Blender-generated ground truth within the defined tolerance.
### FR-GEO-04 — Report XYZ Measurement Units

**Requirement:**

The system shall report explicit measurement units for every calculated XYZ object position.

**Source:**

UC-01, SN-CTRL-04, SN-CV-03, SN-SW-02

**Priority:**

Must

**Verification method:**

Run the system on a valid synthetic scene and confirm that every calculated XYZ object position is associated with an explicit measurement unit consistent with the configured spatial measurement system.
### FR-GEO-05 — Reject Spatial Calculation When Required Geometry Inputs Are Invalid

**Requirement:**

The system shall not calculate or report a valid XYZ object position when required depth, camera calibration, or coordinate-frame information is missing or invalid.

**Source:**

UC-01, AF-03, AF-04, SN-CTRL-07, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the system with valid and invalid combinations of depth, camera calibration, and coordinate-frame data. Confirm that valid inputs produce XYZ output, while invalid inputs produce a clear error or invalid-status result without generating misleading coordinates.
## 7. Coordinate Transformation Requirements

### FR-TRANS-01 — Transform Camera-Frame Position Into the Arm-Base Frame

**Requirement:**

The system shall transform each valid object position from the camera coordinate frame into the mechanical-arm base coordinate frame using known or calibrated extrinsic transformation data.

**Source:**

UC-01, SN-CTRL-03, SN-CTRL-04, SN-MECH-02, SN-MECH-06, DEC-008

**Priority:**

Must

**Verification method:**

Run the system on synthetic scenes with known Blender camera pose, arm-base pose, and object positions. Confirm that transformed arm-base-frame object coordinates match the corresponding Blender-generated ground-truth coordinates within the defined tolerance.
### FR-TRANS-02 — Validate Transformation Data

**Requirement:**

The system shall validate the transformation data required to convert object positions between coordinate frames before applying the transformation.

**Source:**

UC-01, AF-04, SN-CTRL-04, SN-CTRL-07, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the system with valid and invalid transformation matrices or poses. Confirm that valid transformation data is accepted and invalid or incomplete transformation data prevents coordinate conversion and produces a clear error status.
### FR-TRANS-03 — Preserve Coordinate-Frame Traceability

**Requirement:**

The system shall record the source coordinate frame, destination coordinate frame, and transformation used for every transformed object position.

**Source:**

UC-01, SN-CTRL-04, SN-MECH-06, SN-SW-02

**Priority:**

Must

**Verification method:**

Run the system on a valid synthetic scene and confirm that each transformed object record identifies the source frame, destination frame, and transformation metadata used to produce the final coordinates.
### FR-TRANS-04 — Report Transformation Failure

**Requirement:**

The system shall report a clear transformation-failure status when an object position cannot be converted into the required destination coordinate frame.

**Source:**

UC-01, AF-04, SN-CTRL-07, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the system with missing, invalid, and incompatible transformation data. Confirm that the affected object is marked invalid for downstream arm-relative distance and target-selection calculations and that the transformation failure is explicitly reported.
## 8. Distance Calculation Requirements

### FR-DIST-01 — Calculate Camera-to-Object Distance

**Requirement:**

The system shall calculate the distance between the camera reference and each valid detected object using the object’s three-dimensional position.

**Source:**

UC-01, SN-CTRL-02, SN-CV-04

**Priority:**

Must

**Verification method:**

Run the system on synthetic scenes with objects at known camera-relative positions. Confirm that the calculated camera-to-object distance matches Blender ground truth within the defined tolerance.
### FR-DIST-02 — Calculate Arm-to-Object Distance

**Requirement:**

The system shall calculate the distance between the defined mechanical-arm reference and each valid detected object after both are represented in a compatible coordinate frame.

**Source:**

UC-01, SN-CTRL-03, SN-MECH-02, SN-MECH-06

**Priority:**

Must

**Verification method:**

Run the system on synthetic scenes with known arm-reference and object positions. Confirm that the calculated arm-to-object distance matches Blender ground truth within the defined tolerance.
### FR-DIST-03 — Report Distance Units

**Requirement:**

The system shall report the measurement units associated with every calculated camera-to-object and arm-to-object distance.

**Source:**

UC-01, SN-CTRL-04, SN-SW-02

**Priority:**

Must

**Verification method:**

Run the system on a valid synthetic scene and confirm that every reported distance includes explicit measurement units consistent with the project’s coordinate and depth configuration.
### FR-DIST-04 — Reject Distance Calculation for Invalid Spatial Data

**Requirement:**

The system shall not report a valid camera-to-object or arm-to-object distance when the required object position, arm-reference data, or coordinate transformation is invalid.

**Source:**

UC-01, AF-04, AF-09, SN-CTRL-07, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the system with valid and invalid object positions, arm-reference metadata, and coordinate transformations. Confirm that valid inputs produce distance values, while invalid inputs produce a clear invalid-status result without generating misleading distances.
## 9. Target-Selection Requirements

### FR-SELECT-01 — Identify Perception-Valid Target Candidates

**Requirement:**

The system shall identify which detected objects are valid candidates for perception-level target selection based only on available spatial data, detection confidence, visibility or occlusion status, and measurement validity.

The perception subsystem shall not determine robotic reachability, inverse-kinematic feasibility, collision-free motion, grasp feasibility, or actuator capability.

**Source:**

UC-01, SN-OPS-03, SN-CTRL-05, SN-MECH-04, DEC-007, DEC-009

**Priority:**

Must

**Verification method:**

Run the system on synthetic scenes containing objects with valid and invalid perception data. Confirm that only objects satisfying the documented perception-validity criteria are marked as target candidates and that no reachability or motion-planning calculation is required.
### FR-SELECT-02 — Apply a Documented Target-Selection Rule

**Requirement:**

The system shall rank valid target candidates using a documented and reproducible target-selection rule.

**Source:**

UC-01, AF-08, SN-OPS-03, SN-CTRL-05, SN-MECH-04

**Priority:**

Must

**Verification method:**

Run the system on synthetic scenes containing multiple valid target candidates. Confirm that the selected object matches the documented ranking rule and that the same inputs produce the same selected target.
### FR-SELECT-03 — Select a Single Target

**Requirement:**

The system shall select no more than one target object from the valid target candidates for each processed frame.

**Source:**

UC-01, SN-OPS-03, SN-CTRL-05

**Priority:**

Must

**Verification method:**

Run the system on frames containing zero, one, and multiple valid target candidates. Confirm that the system selects either exactly one target or explicitly reports that no valid target exists.
### FR-SELECT-04 — Report No Valid Target

**Requirement:**

The system shall report a clear `NO_VALID_TARGET` status when no detected object satisfies the target-selection criteria.

**Source:**

UC-01, AF-05, SN-OPS-04, SN-CTRL-05, SN-CTRL-07

**Priority:**

Must

**Verification method:**

Run the system on a valid frame containing detected objects that all fail the target-selection criteria. Confirm that no target is selected and the system reports `NO_VALID_TARGET`.
## 10. Controller Output Requirements

### FR-OUTPUT-01 — Generate Controller-Ready JSON

**Requirement:**

The system shall generate machine-readable JSON containing the processed spatial information required by the simulated central controller.

**Source:**

UC-01, SN-CTRL-06, SN-SW-02

**Priority:**

Must

**Verification method:**

Run the system on a valid synthetic frame and confirm that a JSON output file or object is produced and contains the required controller-facing fields.
### FR-OUTPUT-02 — Include Frame and Scene Identification

**Requirement:**

The controller-ready JSON shall include the scene identifier and frame identifier associated with the processed input.

**Source:**

UC-01, SN-CTRL-06, SN-SW-02

**Priority:**

Must

**Verification method:**

Run the system on a valid synthetic frame and confirm that the JSON output includes scene and frame identifiers matching the source RGB, depth, and metadata records.
### FR-OUTPUT-03 — Include Object Spatial Records

**Requirement:**

The controller-ready JSON shall include one record for each detected object containing, when available:

- Object identifier
- Object class
- Instance segmentation mask reference or representation
- Detection confidence
- Visibility, occlusion, or measurement-validity status
- Representative camera-to-visible-object range
- Camera-frame XYZ position
- Arm-base-frame XYZ position
- Coordinate-frame identifiers
- Arm-to-object distance
- Target-candidate status
- Selected-target status

The object record shall not imply complete reconstruction of hidden object surfaces or physical dimensions when those quantities have not been measured.

**Source:**

UC-01, SN-CTRL-01, SN-CTRL-02, SN-CTRL-03, SN-CTRL-04, SN-CTRL-06, SN-CTRL-07, DEC-005, DEC-006, DEC-007, DEC-008

**Priority:**

Must

**Verification method:**

Run the system on a synthetic frame containing multiple objects. Confirm that each detected object has one corresponding JSON record, that all available required spatial fields are associated with the correct object identifier, and that camera-frame and arm-base-frame positions are explicitly distinguished.
### FR-OUTPUT-04 — Include Measurement Units and Coordinate Frames

**Requirement:**

The controller-ready JSON shall explicitly include the measurement units and coordinate-frame identifiers associated with all reported spatial values.

**Source:**

UC-01, SN-CTRL-04, SN-CTRL-06, SN-SW-02

**Priority:**

Must

**Verification method:**

Run the system on a valid synthetic frame and confirm that all depth, XYZ-position, and distance fields in the JSON output can be interpreted using explicitly reported units and coordinate-frame identifiers.
### FR-OUTPUT-05 — Represent Invalid or Missing Spatial Values Explicitly

**Requirement:**

The controller-ready JSON shall represent invalid or unavailable spatial values explicitly rather than substituting misleading numeric values.

**Source:**

UC-01, SN-OPS-04, SN-SAFE-03, SN-CTRL-07, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the system with objects that contain missing or invalid depth, position, or distance information. Confirm that the corresponding JSON fields are marked invalid, null, or otherwise unavailable according to the documented schema, and that no artificial zero or fabricated measurement is inserted.
### FR-OUTPUT-06 — Report Overall Controller Status

**Requirement:**

The controller-ready JSON shall include an overall processing status for the current frame.

The status shall distinguish at least between:

- Successful processing with a valid target
- Successful processing with no valid target
- No supported objects detected
- Input-validation failure
- Spatial-processing failure

**Source:**

UC-01, AF-01, AF-03, AF-04, AF-05, SN-CTRL-05, SN-CTRL-07, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the system under each supported normal and failure condition. Confirm that the JSON output contains the appropriate overall controller status and that the status is consistent with the detailed object records.
## 11. Visualization Requirements

### FR-VIS-01 — Visualize Detected Objects

**Requirement:**

The system shall generate a visualization showing each detected package or bin overlaid on the corresponding RGB image.

**Source:**

UC-01, SN-OPS-05, SN-CV-06, SN-REV-05

**Priority:**

Must

**Verification method:**

Run the system on a synthetic frame containing multiple objects. Confirm that each detected object is visibly marked and associated with the correct object identifier and class.
### FR-VIS-02 — Visualize Depth Information

**Requirement:**

The system shall generate a visualization of depth information corresponding to the processed frame.

**Source:**

UC-01, SN-CV-01, SN-CV-04, SN-REV-05

**Priority:**

Must

**Verification method:**

Run the system on a valid synthetic frame and confirm that a depth visualization is produced, that near and far regions are distinguishable, and that the visualization corresponds to the same scene and frame as the RGB input.
### FR-VIS-03 — Visualize Spatial Measurements

**Requirement:**

The system shall display the calculated XYZ position and arm-to-object distance for each valid detected object in the perception visualization.

**Source:**

UC-01, SN-CTRL-02, SN-CTRL-03, SN-OPS-05, SN-REV-05

**Priority:**

Must

**Verification method:**

Run the system on a valid synthetic frame and confirm that each valid detected object is visually associated with its reported XYZ position and arm-to-object distance.
### FR-VIS-04 — Visualize the Selected Target

**Requirement:**

The system shall visually distinguish the selected target from other detected objects.

**Source:**

UC-01, SN-OPS-03, SN-OPS-05, SN-CTRL-05, SN-REV-05

**Priority:**

Must

**Verification method:**

Run the system on a frame containing multiple valid target candidates. Confirm that exactly one selected object is visually distinguished from the remaining detections and that the highlighted object matches the target identified in the controller-ready JSON.
### FR-VIS-05 — Visualize the Mechanical-Arm Reference

**Requirement:**

The system shall visually indicate the defined mechanical-arm reference point or pose used for arm-to-object distance calculations.

**Source:**

UC-01, SN-CTRL-03, SN-MECH-02, SN-OPS-05, SN-REV-05

**Priority:**

Must

**Verification method:**

Run the system on a valid synthetic frame and confirm that the mechanical-arm reference is visibly represented and corresponds to the same reference used in the arm-to-object distance calculation.
## 12. Evaluation and Logging Requirements

### FR-EVAL-01 — Record Prediction and Ground-Truth Pairs

**Requirement:**

The system shall record predicted object results together with the corresponding Blender-generated ground-truth data for evaluation frames.

**Source:**

UC-02, SN-CV-04, SN-REV-03

**Priority:**

Must

**Verification method:**

Run the system on a synthetic evaluation frame and confirm that the stored evaluation record links each prediction to the correct scene, frame, and corresponding ground-truth object data.
### FR-EVAL-02 — Calculate Detection and Segmentation Metrics

**Requirement:**

The system shall calculate applicable object-detection and segmentation metrics using predicted results and corresponding Blender-generated ground truth.

**Source:**

UC-02, SN-CV-04, SN-CV-05, SN-REV-03

**Priority:**

Must

**Verification method:**

Run the evaluation pipeline on a fixed synthetic test set and confirm that the applicable precision, recall, and segmentation metrics are calculated from the recorded predictions and ground-truth annotations.
### FR-EVAL-03 — Calculate Object-Range Error Metrics

**Requirement:**

The system shall calculate object-range error metrics by comparing the predicted representative camera-to-visible-object range with the corresponding Blender-generated ground-truth range.

The evaluated range shall represent camera-to-visible-object distance and shall not be interpreted as the object’s physical depth dimension.

**Source:**

UC-02, SN-CV-04, SN-CV-05, SN-REV-03, DEC-006

**Priority:**

Must

**Verification method:**

Run the evaluation pipeline on a fixed synthetic test set and confirm that per-object range error and aggregate range-error metrics are calculated from predicted and Blender-generated ground-truth camera-to-visible-object ranges.
### FR-EVAL-04 — Calculate XYZ Position Error Metrics

**Requirement:**

The system shall calculate three-dimensional position error metrics by comparing predicted object XYZ positions with corresponding Blender-generated ground-truth positions.

**Source:**

UC-02, SN-CV-04, SN-CV-05, SN-REV-03

**Priority:**

Must

**Verification method:**

Run the evaluation pipeline on a fixed synthetic test set and confirm that per-object three-dimensional position error and aggregate position-error metrics are calculated from prediction and ground-truth pairs.
### FR-EVAL-05 — Calculate Arm-to-Object Distance Error Metrics

**Requirement:**

The system shall calculate arm-to-object distance error metrics by comparing predicted arm-relative distances with corresponding Blender-generated ground-truth distances.

**Source:**

UC-02, SN-CV-04, SN-CV-05, SN-REV-03

**Priority:**

Must

**Verification method:**

Run the evaluation pipeline on a fixed synthetic test set and confirm that per-object arm-to-object distance error and aggregate distance-error metrics are calculated from prediction and ground-truth pairs.
### FR-EVAL-06 — Preserve Representative Failure Cases

**Requirement:**

The system shall preserve representative failure cases from evaluation for later analysis and documentation.

**Source:**

UC-02, SN-CV-06, SN-REV-04

**Priority:**

Should

**Verification method:**

Run the evaluation pipeline on scenes that produce incorrect detections, invalid depth, spatial errors, or target-selection failures. Confirm that representative failures are saved with enough scene, frame, prediction, and ground-truth information to support later analysis.
### FR-EVAL-07 — Generate Evaluation Summary

**Requirement:**

The system shall generate an evaluation summary containing the aggregate detection, depth, XYZ-position, and arm-to-object distance results for the evaluated dataset.

**Source:**

UC-02, SN-CV-05, SN-REV-03, SN-REV-05

**Priority:**

Must

**Verification method:**

Run the evaluation pipeline on a fixed synthetic test set and confirm that a summary is produced containing the required aggregate metrics and references to the evaluated dataset version.
## 13. Synthetic-Data Generation Requirements

### FR-SYN-01 — Generate Synchronized RGB, Mask, and Depth Outputs

**Requirement:**

The synthetic-data pipeline shall generate an RGB image, corresponding instance mask, and corresponding depth map for each exported scene and frame.

**Source:**

UC-03, SN-CV-01, SN-SW-04

**Priority:**

Must

**Verification method:**

Run the Blender export pipeline for a controlled scene and confirm that the RGB image, instance mask, and depth map are all generated and share matching scene and frame identifiers.
### FR-SYN-02 — Export Camera Metadata

**Requirement:**

The synthetic-data pipeline shall export the camera parameters and camera pose associated with each generated scene and frame.

**Source:**

UC-03, SN-CV-03, SN-MECH-01, SN-SW-02

**Priority:**

Must

**Verification method:**

Run the Blender export pipeline for a controlled scene and confirm that the exported metadata contains the required camera parameters and pose, and that the metadata shares the same scene and frame identifiers as the corresponding RGB, mask, and depth outputs.
### FR-SYN-03 — Export Object Ground-Truth Metadata

**Requirement:**

The synthetic-data pipeline shall export ground-truth metadata for each package and bin instance, including object identifier, object class, dimensions, position, and orientation when available.

**Source:**

UC-03, SN-CV-01, SN-CV-04, SN-MECH-03, SN-SW-02

**Priority:**

Must

**Verification method:**

Run the Blender export pipeline for a controlled scene and confirm that each exported object has a unique identifier and corresponding class, dimensions, and spatial metadata associated with the correct scene and frame.
### FR-SYN-04 — Export Mechanical-Arm Reference Metadata

**Requirement:**

The synthetic-data pipeline shall export the mechanical-arm reference position or pose associated with each generated scene and frame.

**Source:**

UC-03, SN-CTRL-03, SN-MECH-02, SN-SW-02

**Priority:**

Must

**Verification method:**

Run the Blender export pipeline for a controlled scene and confirm that the mechanical-arm reference metadata is exported with the correct coordinate-frame identifier, units, scene identifier, and frame identifier.
### FR-SYN-05 — Export Consistent Scene and Frame Identifiers

**Requirement:**

The synthetic-data pipeline shall assign consistent scene and frame identifiers to all RGB, mask, depth, camera, object, and arm-reference outputs generated from the same sample.

**Source:**

UC-03, AF-03-05, SN-CV-01, SN-SW-02, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the Blender export pipeline for multiple samples and confirm that every file and metadata record belonging to the same sample shares matching scene and frame identifiers, while different samples receive distinct identifiers.
### FR-SYN-06 — Validate Synthetic Sample Completeness

**Requirement:**

The synthetic-data pipeline shall validate that all required RGB, mask, depth, camera, object, arm-reference, scene, and frame data are present before a generated sample is accepted into the validated dataset.

**Source:**

UC-03, AF-03-04, AF-03-05, SN-CV-01, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the Blender export pipeline with both complete and intentionally incomplete samples. Confirm that complete samples are accepted and incomplete samples are rejected with a clear validation error identifying the missing or inconsistent data.
### FR-SYN-07 — Support Reproducible Synthetic Generation

**Requirement:**

The synthetic-data pipeline shall support reproducible generation of synthetic samples using documented scene configuration values and random seeds.

**Source:**

UC-03, SN-CV-01, SN-SW-03, SN-SW-04

**Priority:**

Must

**Verification method:**

Run the synthetic-data pipeline twice using the same scene configuration and random seed. Confirm that the generated object placements, metadata, and other deterministic outputs match according to the documented reproducibility criteria.
### FR-SYN-08 — Preserve Dataset Split Integrity

**Requirement:**

The synthetic-data pipeline shall assign generated samples to documented development, validation, or test partitions without allowing the same scene-frame sample to appear in more than one partition.

**Source:**

UC-03, SN-CV-04, SN-CV-05, SN-REV-03

**Priority:**

Must

**Verification method:**

Generate or inspect the dataset partitions and confirm that every scene-frame identifier appears in only one partition and that the partition assignment is recorded for reproducible evaluation.
### FR-SYN-09 — Support Nominal Controlled Illumination and Lighting Variation

**Requirement:**

The synthetic-data pipeline shall define a documented nominal controlled-illumination configuration for the local manipulation workspace and shall support reasonable lighting variation during dataset generation.

Lighting variation may include changes in intensity, direction, color temperature, or shadow conditions within documented bounds.

**Source:**

UC-03, SN-CV-01, SN-CV-04, DEC-010, DEC-012

**Priority:**

Must

**Verification method:**

Generate synthetic samples using the nominal lighting configuration and at least one documented lighting variation. Confirm that the exported scene metadata identifies the lighting configuration used and that dataset generation does not depend on one perfectly fixed illumination condition.
## 14. Error-Handling Requirements

### FR-ERROR-01 — Report Processing Errors Explicitly

**Requirement:**

The system shall report processing errors using clear, machine-readable status information rather than failing silently.

**Source:**

UC-01, UC-03, SN-CTRL-07, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the system with intentionally invalid input, missing metadata, invalid depth data, and failed coordinate transformations. Confirm that each failure produces an explicit error status identifying the affected processing stage.
### FR-ERROR-02 — Preserve Partial Results When Safe

**Requirement:**

The system shall preserve valid intermediate or object-level results when a failure affects only part of the processing pipeline and when retaining those results does not create misleading spatial output.

**Source:**

UC-01, AF-02, AF-04, AF-09, SN-CTRL-07, SN-SW-06

**Priority:**

Should

**Verification method:**

Run the system with a frame in which one detected object has invalid spatial data while other objects remain valid. Confirm that valid object results are preserved, the affected object is marked invalid, and no invalid downstream measurement is generated for that object.
### FR-ERROR-03 — Prevent Invalid Results From Entering Target Selection

**Requirement:**

The system shall prevent any object with invalid required spatial data from being considered a valid target candidate.

**Source:**

UC-01, AF-02, AF-04, AF-09, SN-SAFE-03, SN-CTRL-05, SN-CTRL-07, SN-MECH-04

**Priority:**

Must

**Verification method:**

Run the system with objects that contain invalid depth, invalid XYZ position, failed coordinate transformation, or missing arm-reference data. Confirm that those objects are excluded from target selection and cannot be reported as the selected target.
### FR-ERROR-04 — Stop Downstream Processing After Fatal Input Failure

**Requirement:**

The system shall stop downstream spatial processing for a frame when a required input fails validation and the failure prevents reliable interpretation of the scene.

**Source:**

UC-01, AF-03, AF-09, AF-10, SN-CTRL-07, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the system with missing camera metadata, unsynchronized RGB-depth data, and other fatal input-validation failures. Confirm that downstream XYZ calculation, coordinate transformation, distance calculation, and target selection do not execute for the affected frame and that the failure is clearly reported.
### FR-ERROR-05 — Record Error Context

**Requirement:**

The system shall record sufficient context for each processing error to support debugging and later failure analysis.

**Source:**

UC-01, UC-02, UC-03, SN-CV-06, SN-SW-06, SN-REV-04

**Priority:**

Should

**Verification method:**

Trigger representative input-validation, depth, transformation, and evaluation failures. Confirm that the recorded error information includes the processing stage, scene identifier, frame identifier, error type, and a human-readable message.
## 15. Evaluation Failure-Handling Requirements

### FR-EVAL-08 — Handle Missing or Invalid Ground Truth

**Requirement:**

The evaluation pipeline shall exclude a prediction-ground-truth comparison from affected metric calculations when the required ground-truth data is missing or invalid and shall record the reason for exclusion.

**Source:**

UC-02, AF-02-01, AF-02-03, SN-CV-04, SN-SW-06, SN-REV-03

**Priority:**

Must

**Verification method:**

Run the evaluation pipeline with complete ground truth and with intentionally missing or invalid ground-truth fields. Confirm that valid samples are evaluated, affected comparisons are excluded from the relevant metrics, and the reason for exclusion is recorded.
### FR-EVAL-09 — Handle Unmatched Predictions and Ground Truth

**Requirement:**

The evaluation pipeline shall identify unmatched predictions and unmatched ground-truth objects during object matching.

Unmatched predictions shall be recorded as false positives, and unmatched ground-truth objects shall be recorded as false negatives when applicable to the selected evaluation metric.

**Source:**

UC-02, AF-02-02, SN-CV-04, SN-CV-05, SN-REV-03

**Priority:**

Must

**Verification method:**

Run the evaluation pipeline on controlled scenes containing known matched objects, extra predictions, and missed ground-truth objects. Confirm that unmatched predictions and unmatched ground-truth objects are classified correctly and included in the applicable evaluation metrics.
### FR-EVAL-10 — Prevent Spatial Error Calculation Across Incompatible Coordinate Frames

**Requirement:**

The evaluation pipeline shall not calculate spatial error metrics when predicted and ground-truth spatial values are expressed in incompatible coordinate frames.

**Source:**

UC-02, AF-02-04, SN-CV-04, SN-SW-06, SN-REV-03

**Priority:**

Must

**Verification method:**

Run the evaluation pipeline with prediction and ground-truth positions expressed in matching and mismatched coordinate frames. Confirm that matching frames are evaluated normally, while mismatched frames are rejected from spatial error calculation and the coordinate-frame incompatibility is recorded.
### FR-EVAL-11 — Handle Incomplete Predictions

**Requirement:**

The evaluation pipeline shall calculate all valid available metrics for an incomplete prediction while marking unavailable measurements as missing rather than assigning artificial values.

**Source:**

UC-02, AF-02-05, SN-CV-04, SN-CV-05, SN-SW-06

**Priority:**

Must

**Verification method:**

Run the evaluation pipeline with predictions that contain valid detection results but are missing one or more spatial measurements. Confirm that available metrics are still calculated, unavailable measurements are marked as missing, and no fabricated numeric values are introduced.
## 16. Functional Requirements Summary

| Requirement group | Number of requirements |
|---|---:|
| FR-DATA | 6 |
| FR-DET | 7 |
| FR-DEPTH | 6 |
| FR-GEO | 5 |
| FR-TRANS | 4 |
| FR-DIST | 4 |
| FR-SELECT | 4 |
| FR-OUTPUT | 6 |
| FR-VIS | 5 |
| FR-EVAL | 11 |
| FR-SYN | 9 |
| FR-ERROR | 5 |
| **Total** | **72** |

These functional requirements define the required behavior for the initial SmartTruck perception prototype.

Detailed performance thresholds, software-quality constraints, reproducibility expectations, portability, runtime expectations, and documentation requirements will be defined separately in the nonfunctional requirements document.
