# SmartTruck Non-Functional Requirements

## Document Control

| Field | Value |
|---|---|
| Project | SmartTruck Unloading System |
| Engineering OS phase | Phase 2 — Requirements Analysis |
| Document | Non-Functional Requirements |
| Version | 0.1 |
| Status | Draft |
| Date | 2026-08-07 |
| Owner | Tewodros Asrat |

## 1. Purpose

This document defines the quality attributes, performance expectations, reproducibility constraints, implementation constraints, maintainability goals, validation expectations, and portfolio-quality requirements for the SmartTruck MVP.

These requirements constrain how the system must behave rather than defining new perception functions.

They are derived from:

- Phase 1 project charter
- Phase 2 stakeholder needs
- Phase 2 use cases
- Phase 2 functional requirements
- Engineering decisions DEC-004 through DEC-013
## 2. Requirement Format

Each non-functional requirement contains:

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

- **Inspection:** Review documentation, configuration, structure, or generated artifacts.
- **Test:** Execute the system under controlled conditions and compare observed behavior with the requirement.
- **Analysis:** Evaluate recorded measurements, performance data, or validation results.
- **Demonstration:** Observe the required quality or behavior in an end-to-end workflow.
## 3. Performance Requirements

### NFR-PERF-01 — Measure End-to-End Processing Time

**Requirement:**

The SmartTruck MVP shall measure and report the end-to-end processing time required to convert one valid synchronized RGB-D frame into controller-ready spatial output.

Performance results shall identify the hardware and software environment used for measurement.

Because real-time operation is not required for the initial MVP, the project shall report measured performance rather than claim real-time capability without evidence.

**Source:**

Phase 1 Project Charter, SN-SW-04, SN-REV-03, DEC-011

**Priority:**

Must

**Verification method:**

Run the complete perception pipeline on a fixed evaluation dataset under a documented hardware and software configuration. Record per-frame processing time and report at least the median and 95th-percentile processing time.
### NFR-PERF-02 — Report Major Pipeline Stage Timing

**Requirement:**

The SmartTruck MVP shall measure and report processing time for major pipeline stages when practical, including:

- Object detection or instance segmentation
- Depth association
- RGB-D back-projection
- Coordinate transformation
- Distance calculation
- Target selection
- Controller-output generation

The purpose of stage-level timing is to identify performance bottlenecks without prematurely optimizing the system.

**Source:**

SN-SW-01, SN-SW-04, SN-REV-03, DEC-011

**Priority:**

Should

**Verification method:**

Run the perception pipeline on a fixed evaluation dataset and confirm that timing measurements are recorded for the documented major stages and summarized alongside the end-to-end processing-time results.
### NFR-PERF-03 — Avoid Unsupported Real-Time Claims

**Requirement:**

The SmartTruck MVP shall not be described as real-time unless measured end-to-end performance demonstrates that the system meets a documented frame-rate or latency target under the stated hardware and software configuration.

If the MVP operates offline or below the selected target rate, the limitation shall be reported explicitly.

**Source:**

Phase 1 Project Charter, SN-REV-03, SN-REV-04, DEC-011

**Priority:**

Must

**Verification method:**

Inspect the reported performance results and public project documentation. Confirm that any real-time claim is supported by measured latency or frame-rate evidence and that slower-than-target performance is described accurately.
## 4. Accuracy and Validation Requirements

### NFR-ACC-01 — Report Detection Performance on a Fixed Synthetic Test Set

**Requirement:**

The SmartTruck MVP shall evaluate package and bin detection or instance-segmentation performance on a fixed synthetic test set that is not used for training.

The evaluation shall report, at minimum:

- Precision
- Recall
- Number of evaluated objects
- Number of evaluated frames

The initial engineering targets are:

- Precision of at least 85%
- Recall of at least 90%

These targets are provisional and may be revised if baseline results demonstrate that a different threshold is technically justified.

**Source:**

Phase 1 Project Charter, SN-CV-04, SN-CV-05, SN-REV-03, FR-EVAL-02

**Priority:**

Must

**Verification method:**

Run the final detection or instance-segmentation configuration on the fixed synthetic test partition. Confirm that the required metrics, dataset size, and comparison with the provisional targets are reported.
### NFR-ACC-02 — Report Object-Range Accuracy

**Requirement:**

The SmartTruck MVP shall evaluate representative camera-to-visible-object range against corresponding Blender-generated ground truth on a fixed synthetic test set.

The evaluation shall report, at minimum:

- Median absolute range error
- 90th-percentile absolute range error
- Median percentage range error
- Number of evaluated objects

The initial engineering target is a median range error no greater than 5% of the corresponding ground-truth camera-to-visible-object range.

This range measurement shall not be interpreted as the package’s physical depth dimension.

**Source:**

Phase 1 Project Charter, SN-CV-04, SN-CV-05, FR-EVAL-03, DEC-006, DEC-013

**Priority:**

Must

**Verification method:**

Run the spatial-perception pipeline on the fixed synthetic test partition. Compare predicted object range with Blender-generated camera-to-visible-object ground truth and confirm that the required error statistics and comparison with the provisional target are reported.
### NFR-ACC-03 — Report Camera-Frame XYZ Position Accuracy

**Requirement:**

The SmartTruck MVP shall evaluate predicted camera-frame object XYZ position against corresponding Blender-generated camera-frame ground truth on a fixed synthetic test set.

The evaluation shall report, at minimum:

- Median three-dimensional position error
- 90th-percentile three-dimensional position error
- Number of evaluated objects

The initial engineering target is a median three-dimensional position error no greater than 50 millimeters.

The measured position shall represent visible and measurable object geometry and shall not imply complete reconstruction of hidden object surfaces.

**Source:**

Phase 1 Project Charter, SN-CTRL-02, SN-CV-04, SN-CV-05, FR-EVAL-04, DEC-006, DEC-007, DEC-008, DEC-013

**Priority:**

Must

**Verification method:**

Run the spatial-perception pipeline on the fixed synthetic test partition. Compare predicted camera-frame XYZ positions with Blender-generated camera-frame ground truth and confirm that the required error statistics and comparison with the provisional target are reported.
### NFR-ACC-04 — Report Arm-Base-Frame XYZ Position Accuracy

**Requirement:**

The SmartTruck MVP shall evaluate predicted object XYZ position in the mechanical-arm base frame against corresponding Blender-generated arm-base-frame ground truth on a fixed synthetic test set.

The evaluation shall report, at minimum:

- Median three-dimensional arm-base-frame position error
- 90th-percentile arm-base-frame position error
- Number of evaluated objects

The initial engineering target is a median arm-base-frame three-dimensional position error no greater than 50 millimeters.

**Source:**

SN-CTRL-03, SN-CTRL-04, SN-CV-04, SN-CV-05, FR-TRANS-01, FR-EVAL-04, DEC-008, DEC-013

**Priority:**

Must

**Verification method:**

Run the spatial-perception pipeline on the fixed synthetic test partition. Transform predicted camera-frame positions into the mechanical-arm base frame, compare them with Blender-generated arm-base-frame ground truth, and confirm that the required error statistics and comparison with the provisional target are reported.
### NFR-ACC-05 — Report Arm-to-Object Distance Accuracy

**Requirement:**

The SmartTruck MVP shall evaluate predicted arm-to-object distance against corresponding Blender-generated ground truth on a fixed synthetic test set.

The evaluation shall report, at minimum:

- Median absolute arm-to-object distance error
- 90th-percentile arm-to-object distance error
- Number of evaluated objects

The initial engineering target is a median arm-to-object distance error no greater than 50 millimeters.

**Source:**

Phase 1 Project Charter, SN-CTRL-03, SN-CV-04, SN-CV-05, FR-EVAL-05, DEC-008, DEC-013

**Priority:**

Must

**Verification method:**

Run the spatial-perception pipeline on the fixed synthetic test partition. Compare predicted arm-to-object distances with Blender-generated ground-truth distances and confirm that the required error statistics and comparison with the provisional target are reported.
### NFR-ACC-06 — Preserve Separate Synthetic and Real-Image Evaluation Claims

**Requirement:**

The SmartTruck MVP shall report quantitative synthetic-test results separately from qualitative or experimental results obtained from real photographs or video.

Real-image results shall not be presented as equivalent to Blender-ground-truth validation unless reliable real-world calibration and ground truth are available.

**Source:**

SN-CV-07, SN-REV-03, SN-REV-04, DEC-013

**Priority:**

Must

**Verification method:**

Inspect the evaluation report and public project documentation. Confirm that synthetic quantitative results and real-image observations are clearly separated and that no unsupported real-world accuracy claim is made.
## 5. Reproducibility Requirements

### NFR-REP-01 — Reproduce Synthetic Dataset Generation

**Requirement:**

The SmartTruck MVP shall support reproducible generation of synthetic dataset samples using documented Blender scene configuration, export settings, and random seeds.

Repeated generation using the same controlled configuration shall reproduce the same deterministic scene metadata and object placements within the documented reproducibility limits.

**Source:**

SN-CV-01, SN-SW-03, SN-SW-04, FR-SYN-07, DEC-013

**Priority:**

Must

**Verification method:**

Generate the same synthetic sample twice using the same Blender scene configuration and random seed. Compare the resulting scene identifiers, object placements, camera metadata, arm-base metadata, and other deterministic outputs and confirm that they match according to the documented reproducibility criteria.
### NFR-REP-02 — Version Dataset Configuration and Evaluation Inputs

**Requirement:**

The SmartTruck MVP shall version or otherwise uniquely identify the configuration used to generate and evaluate each dataset release.

The recorded configuration shall include, as applicable:

- Dataset version
- Blender scene version
- Random seed or seed set
- Camera configuration
- Lighting configuration
- Object-placement configuration
- Train, validation, and test partition definitions

**Source:**

SN-CV-01, SN-CV-04, SN-SW-03, SN-SW-04, FR-SYN-07, FR-SYN-08, FR-SYN-09, DEC-010, DEC-013

**Priority:**

Must

**Verification method:**

Inspect a generated dataset release and confirm that the configuration required to identify how the dataset was produced and partitioned is recorded and can be traced to the corresponding evaluation results.
### NFR-REP-03 — Record the Software Environment

**Requirement:**

The SmartTruck MVP shall document the software environment required to reproduce dataset generation, perception processing, evaluation, and visualization.

The documented environment shall identify, as applicable:

- Python version
- Blender version
- Major Python package versions
- Operating-system environment
- Required configuration files
- Installation or environment-creation commands

**Source:**

SN-SW-04, SN-REV-05, DEC-011, DEC-013

**Priority:**

Must

**Verification method:**

Inspect the project environment documentation and confirm that a reviewer can identify the required software versions and setup steps needed to reproduce the MVP workflow.
## 6. Maintainability and Modularity Requirements

### NFR-MOD-01 — Separate Major Pipeline Responsibilities

**Requirement:**

The SmartTruck MVP shall organize the implementation into distinct modules or components for major responsibilities, including:

- Synthetic-data generation
- Object detection or instance segmentation
- Depth association
- Three-dimensional reconstruction
- Coordinate transformation
- Distance calculation
- Target selection
- Controller-output generation
- Evaluation
- Visualization

The implementation shall avoid placing the complete workflow in one monolithic script when the responsibilities can be separated cleanly.

**Source:**

SN-SW-01, SN-SW-02, SN-REV-02, DEC-004, DEC-011

**Priority:**

Must

**Verification method:**

Inspect the source-code structure and confirm that major pipeline responsibilities are separated into clearly named modules, packages, or components with documented responsibilities.
### NFR-MOD-02 — Define Clear Module Interfaces

**Requirement:**

Each major SmartTruck software module shall have a clearly defined interface describing:

- Expected inputs
- Produced outputs
- Data types
- Coordinate frames where applicable
- Measurement units where applicable
- Error or invalid-data behavior

Module interfaces shall minimize hidden assumptions between processing stages.

**Source:**

SN-SW-01, SN-SW-02, SN-CTRL-04, SN-MECH-06, DEC-008, DEC-011

**Priority:**

Must

**Verification method:**

Inspect the source-code interfaces and corresponding documentation. Confirm that each major module documents its required inputs, outputs, units, coordinate-frame assumptions, and failure behavior.
### NFR-MOD-03 — Separate Configuration From Processing Logic

**Requirement:**

The SmartTruck MVP shall store configurable values separately from core processing logic when practical.

Configurable values may include:

- Detection-confidence thresholds
- Depth-validity thresholds
- Coordinate-frame names
- Measurement units
- Camera configuration references
- Target-selection parameters
- Dataset paths
- Output paths
- Lighting configuration references

Hard-coded values that materially affect system behavior shall be avoided unless they are documented constants.

**Source:**

SN-SW-03, SN-SW-04, DEC-010, DEC-011

**Priority:**

Should

**Verification method:**

Inspect the implementation and confirm that major tunable parameters are loaded from configuration files, command-line arguments, or documented configuration objects rather than being scattered throughout processing code.
## 7. Implementation-Constraint Requirements

### NFR-IMPL-01 — Use Python as the Primary MVP Implementation Language

**Requirement:**

The SmartTruck MVP shall use Python as the primary implementation language for perception, synthetic-data automation, geometry processing, evaluation, visualization, and controller-output generation.

C++ shall not be introduced solely for portfolio value.

A future component may use C++ only when a documented technical need justifies it, such as:

- Real-time performance
- Low-level sensor integration
- Actuator or controller integration
- Deployment constraints
- Performance-critical processing

**Source:**

SN-SW-01, SN-SW-04, DEC-011

**Priority:**

Must

**Verification method:**

Inspect the MVP source-code structure and technical documentation. Confirm that the implemented MVP pipeline uses Python as its primary language and that any non-Python component has a documented technical justification.
### NFR-IMPL-02 — Limit Perception to the Local Manipulation Workspace

**Requirement:**

The SmartTruck MVP shall be designed and evaluated primarily for a configured local perception workspace surrounding the conceptual mechanical arms.

The MVP shall not require a single sensor to observe or measure the full trailer interior from the entrance.

The documented local workspace shall define, at minimum:

- The intended sensing region
- The camera placement assumption
- The expected object-distance range used for evaluation
- The relationship between the camera and arm-base reference

**Source:**

SN-MECH-01, SN-MECH-02, SN-MECH-06, DEC-008, DEC-012

**Priority:**

Must

**Verification method:**

Inspect the system configuration, Blender scene setup, and evaluation dataset. Confirm that camera placement and spatial validation are defined around the local manipulation workspace and that no whole-trailer long-range sensing requirement is assumed.
### NFR-IMPL-03 — Use Controlled Illumination as the Nominal RGB Operating Condition

**Requirement:**

The SmartTruck MVP shall define controlled illumination as the nominal RGB operating condition for the local manipulation workspace.

The Blender simulation and synthetic-data pipeline shall document:

- The nominal lighting configuration
- The intended local workspace being illuminated
- The lighting parameters or scene objects that materially affect RGB appearance

Training and evaluation data shall also include reasonable lighting variation so the perception pipeline is not dependent on one perfectly fixed illumination condition.

Exact physical lamp hardware, electrical specifications, and final industrial lighting design are outside the MVP scope.

**Source:**

SN-CV-01, SN-CV-04, FR-SYN-09, DEC-010, DEC-012

**Priority:**

Must

**Verification method:**

Inspect the Blender scene configuration and synthetic-data generation settings. Confirm that a documented nominal lighting setup exists and that at least one controlled variation is included in generated training or evaluation data.
## 8. Reliability and Failure-Handling Requirements

### NFR-REL-01 — Fail Safely on Invalid Spatial Inputs

**Requirement:**

The SmartTruck MVP shall avoid producing valid-looking spatial outputs when required depth, calibration, coordinate-frame, or arm-reference data is missing, invalid, or inconsistent.

Invalid spatial inputs shall result in:

- Explicit invalid-status reporting
- Suppression of misleading XYZ or distance values
- Exclusion of affected objects from perception-level target selection

**Source:**

SN-OPS-04, SN-CTRL-07, SN-SW-06, FR-ERROR-01, FR-ERROR-03, FR-ERROR-04, DEC-008, DEC-009

**Priority:**

Must

**Verification method:**

Run the system with intentionally invalid depth data, missing calibration metadata, failed coordinate transformations, and missing arm-reference data. Confirm that no misleading spatial values are reported and that affected objects are excluded from target selection.
### NFR-REL-02 — Preserve Valid Partial Results Without Creating Misleading Output

**Requirement:**

The SmartTruck MVP shall preserve valid object-level results when a failure affects only part of a frame and when retaining those results does not create misleading spatial information.

For an affected object, invalid downstream values shall remain unavailable rather than being inferred or fabricated.

**Source:**

SN-CTRL-07, SN-SW-06, FR-ERROR-02, FR-EVAL-11

**Priority:**

Should

**Verification method:**

Run the system on a frame containing multiple objects where one object has invalid depth or transformation data and the others remain valid. Confirm that valid object results are preserved, the affected object is marked invalid for unavailable spatial outputs, and no fabricated values are introduced.
### NFR-REL-03 — Record Sufficient Failure Context

**Requirement:**

The SmartTruck MVP shall record sufficient context for processing failures to support debugging, reproducibility, and later failure analysis.

Recorded failure context shall include, when available:

- Scene identifier
- Frame identifier
- Processing stage
- Error type
- Human-readable error message
- Affected object identifier
- Relevant configuration or validation status

**Source:**

SN-CV-06, SN-SW-06, SN-REV-04, FR-ERROR-05

**Priority:**

Should

**Verification method:**

Trigger representative input-validation, depth-processing, coordinate-transformation, and evaluation failures. Confirm that each recorded failure contains sufficient context to identify where and why the failure occurred.
## 9. Testability Requirements

### NFR-TEST-01 — Provide Automated Tests for Critical Spatial Functions

**Requirement:**

The SmartTruck MVP shall include automated tests for critical deterministic functions used in spatial processing.

At minimum, automated tests shall cover:

- Depth-value validation
- RGB-D back-projection
- Camera-frame XYZ calculation
- Camera-to-arm-base coordinate transformation
- Distance calculation
- Invalid-input handling
- Controller-output schema validation

Where practical, synthetic test cases with known expected values shall be used.

**Source:**

SN-SW-05, SN-SW-06, SN-REV-02, DEC-008, DEC-013

**Priority:**

Must

**Verification method:**

Run the project’s automated test suite and confirm that tests covering the documented critical spatial functions execute successfully and compare calculated results with known expected values.
### NFR-TEST-02 — Use Known Synthetic Ground Truth for Spatial Tests

**Requirement:**

The SmartTruck MVP shall use controlled synthetic test cases with known Blender-generated ground truth to verify critical spatial calculations.

Ground-truth test cases shall include, as applicable:

- Known object range
- Known camera-frame position
- Known arm-base-frame position
- Known camera-to-arm transformation
- Known arm-to-object distance

**Source:**

SN-CV-04, SN-SW-05, SN-REV-03, DEC-008, DEC-013

**Priority:**

Must

**Verification method:**

Run the automated or controlled spatial tests using Blender scenes with known geometry and poses. Confirm that calculated results are compared against the corresponding known ground-truth values.
### NFR-TEST-03 — Preserve Requirement-to-Test Traceability

**Requirement:**

The SmartTruck MVP shall maintain traceability between implemented requirements and their corresponding verification evidence.

For each implemented Must requirement, the project shall identify at least one applicable verification artifact, such as:

- Automated test
- Controlled experiment
- Inspection record
- Evaluation result
- Demonstration evidence

**Source:**

SN-REV-02, SN-REV-03, SN-SW-05

**Priority:**

Must

**Verification method:**

Inspect the Phase 2 traceability matrix and final verification records. Confirm that each implemented Must requirement is linked to at least one documented verification method and evidence artifact.
## 10. Documentation and Portfolio Requirements

### NFR-DOC-01 — Document Setup and Execution

**Requirement:**

The SmartTruck MVP shall provide documentation sufficient for a technical reviewer to understand how to set up and run the main project workflows.

The documentation shall include, as applicable:

- Environment setup
- Dependency installation
- Dataset-generation command or procedure
- Perception-pipeline execution
- Evaluation execution
- Test execution
- Example input and output locations

**Source:**

SN-SW-04, SN-REV-02, SN-REV-05

**Priority:**

Must

**Verification method:**

Inspect the project documentation and confirm that the main development, testing, and evaluation workflows can be followed without relying on undocumented local knowledge.
### NFR-DOC-02 — Document Architecture and Data Flow

**Requirement:**

The SmartTruck MVP shall document the system architecture and major data flow from synthetic scene generation through controller-ready output.

The architecture documentation shall identify, at minimum:

- Blender scene and synthetic-data generation
- RGB input
- Instance segmentation
- Mask-associated depth
- RGB-D back-projection
- Camera-frame XYZ position
- Camera-to-arm-base transformation
- Arm-base-frame XYZ position
- Arm-to-object distance
- Perception-level target selection
- Controller-ready JSON
- Evaluation against Blender ground truth

**Source:**

SN-REV-01, SN-REV-02, SN-MECH-06, SN-SW-01, DEC-004, DEC-008, DEC-013

**Priority:**

Must

**Verification method:**

Inspect the project architecture documentation and confirm that each major MVP subsystem and the data passed between them are represented clearly enough for a technical reviewer to understand the complete perception workflow.
### NFR-DOC-03 — Document Limitations and Scope Boundaries

**Requirement:**

The SmartTruck MVP shall document the limitations, assumptions, deferred capabilities, and validation boundaries of the current release.

The documentation shall clearly state that the MVP does not implement or prove:

- Robotic reachability
- Inverse kinematics
- Collision avoidance
- Motion planning
- Grasp execution
- Actuator control
- Full hidden-surface reconstruction
- Complete physical package-dimension recovery
- Industrial safety certification
- Real-world unloading-time reduction

**Source:**

SN-REV-04, SN-REV-07, SN-MECH-05, DEC-006, DEC-009, DEC-012

**Priority:**

Must

**Verification method:**

Inspect the public project documentation and confirm that the MVP limitations and out-of-scope capabilities are explicitly stated and that no unsupported implementation or performance claims are made.
### NFR-DOC-04 — Preserve Employer-Neutral Public Documentation

**Requirement:**

All public-facing SmartTruck documentation, demonstrations, diagrams, screenshots, examples, and repository content shall remain employer-neutral.

Public materials shall not include:

- Employer names
- Confidential workplace information
- Proprietary operational details
- Private internal metrics
- Unrelated project references

Any operating quantities used publicly shall be identified as generalized assumptions, representative scenarios, or design parameters rather than employer-specific operational data.

**Source:**

DEC-001, Phase 1 Project Charter, SN-REV-01, SN-REV-04, SN-REV-07

**Priority:**

Must

**Verification method:**

Inspect all public-facing repository and demonstration materials before release. Confirm that employer-specific and confidential information is absent and that any operational quantities are clearly framed as generalized or representative assumptions.
### NFR-DOC-05 — Present Quantitative Results With Supporting Evidence

**Requirement:**

The SmartTruck MVP shall ensure that quantitative claims presented in public project materials are traceable to documented evaluation evidence.

For each reported performance or accuracy result, the project shall identify, as applicable:

- Metric definition
- Evaluation dataset or dataset version
- Number of evaluated samples
- Relevant configuration
- Hardware or software environment when performance-related
- Known limitations or exclusions

**Source:**

SN-REV-03, SN-REV-04, SN-REV-05, NFR-ACC-01 through NFR-ACC-05

**Priority:**

Must

**Verification method:**

Inspect the README, evaluation report, and demonstration materials. Confirm that reported quantitative claims can be traced to documented evaluation results and are not presented without supporting context.
### NFR-DOC-06 — Make the Repository Easy to Navigate

**Requirement:**

The SmartTruck MVP repository shall organize project files so that a technical reviewer can quickly locate:

- Project overview
- Engineering OS documentation
- Source code
- Tests
- Blender assets
- Configuration files
- Sample data or dataset instructions
- Evaluation results
- Demonstration outputs

The repository shall avoid unnecessary duplication and unclear file placement.

**Source:**

SN-REV-02, SN-REV-05, SN-REV-06, SN-SW-01, SN-SW-04

**Priority:**

Must

**Verification method:**

Inspect the repository structure and confirm that the major project artifacts are organized into clearly named locations and can be identified without searching through unrelated files.
## 11. Portability and Environment Requirements

### NFR-PORT-01 — Run in the Documented Development Environment

**Requirement:**

The SmartTruck MVP shall run in the documented development environment without depending on undocumented machine-specific paths, settings, or manually installed components.

The primary development environment may use WSL Ubuntu, Python, Blender, and the documented project dependencies.

Machine-specific values such as dataset paths, output paths, or optional hardware settings shall be configurable when practical.

**Source:**

SN-SW-03, SN-SW-04, SN-REV-05, DEC-011

**Priority:**

Must

**Verification method:**

Follow the documented setup procedure in the supported development environment and confirm that the main SmartTruck workflow can locate its required configuration, data, and output locations without modifying hard-coded machine-specific paths in the source code.
### NFR-PORT-02 — Declare Project Dependencies

**Requirement:**

The SmartTruck MVP shall declare the Python and other software dependencies required to execute the documented project workflows.

Dependency information shall be stored in version-controlled environment or dependency files appropriate to the selected toolchain.

The project shall avoid relying on packages that are installed locally but are absent from the documented environment specification.

**Source:**

SN-SW-04, SN-REV-05, NFR-REP-03, DEC-011

**Priority:**

Must

**Verification method:**

Inspect the project dependency and environment files and confirm that the major libraries required by the SmartTruck workflow are declared and consistent with the documented setup instructions.
## 12. Data and Repository Management Requirements

### NFR-DATA-01 — Keep Generated Data and Large Artifacts Out of Normal Git History

**Requirement:**

The SmartTruck MVP shall avoid committing large generated datasets, temporary render outputs, model checkpoints, caches, and other reproducible artifacts directly into normal Git history unless a specific artifact is intentionally included as a small portfolio example.

The repository shall use appropriate ignore rules and documentation to distinguish between:

- Version-controlled source assets
- Small representative samples
- Generated datasets
- Model artifacts
- Evaluation outputs
- Temporary files

**Source:**

SN-SW-07, SN-REV-05, NFR-DOC-06

**Priority:**

Must

**Verification method:**

Inspect the repository, `.gitignore`, and tracked files. Confirm that large or reproducible generated artifacts are excluded from normal Git tracking and that any intentionally committed sample artifacts are limited and documented.
### NFR-DATA-02 — Preserve Dataset and Output Traceability

**Requirement:**

The SmartTruck MVP shall preserve enough metadata to trace generated samples, prediction outputs, and evaluation results back to the corresponding dataset version, scene, frame, and configuration.

Traceability metadata shall include, when applicable:

- Dataset version
- Scene identifier
- Frame identifier
- Configuration identifier or reference
- Train, validation, or test partition
- Prediction or evaluation run identifier

**Source:**

SN-CV-04, SN-SW-02, SN-REV-03, FR-SYN-05, FR-SYN-08, FR-EVAL-01, NFR-REP-02

**Priority:**

Must

**Verification method:**

Select representative generated samples and evaluation outputs and confirm that each can be traced back to its source scene, frame, dataset version, partition, and relevant configuration.
## 13. Robustness Requirements

### NFR-ROB-01 — Evaluate Reasonable Lighting Variation

**Requirement:**

The SmartTruck MVP shall evaluate perception performance under reasonable lighting variation around the documented nominal controlled-illumination condition.

The evaluation shall include at least one variation from the nominal configuration, such as:

- Light intensity
- Light direction
- Shadow condition
- Color temperature

The MVP is not required to support unrestricted low-light or uncontrolled outdoor illumination.

**Source:**

SN-CV-04, SN-CV-06, FR-SYN-09, DEC-010

**Priority:**

Should

**Verification method:**

Run the perception pipeline on synthetic evaluation scenes using the nominal lighting configuration and documented lighting variations. Compare the resulting detection and spatial-measurement behavior and record any significant degradation or failure cases.
### NFR-ROB-02 — Evaluate Occlusion and Clutter Conditions

**Requirement:**

The SmartTruck MVP shall evaluate perception behavior on synthetic scenes containing partial occlusion, adjacent objects, and stacked or cluttered package arrangements within the local manipulation workspace.

The evaluation shall determine whether:

- Instance masks remain associated with the correct objects
- Mask-associated range measurements remain valid
- Camera-frame XYZ reconstruction remains usable
- Arm-base-frame transformation remains valid
- Invalid or unreliable objects are identified appropriately

Complete reconstruction of hidden object surfaces is not required.

**Source:**

SN-CV-06, SN-CTRL-07, FR-DET-07, FR-DEPTH-01, DEC-005, DEC-006, DEC-007, DEC-012

**Priority:**

Should

**Verification method:**

Run the perception pipeline on controlled synthetic scenes containing isolated objects, partially occluded objects, adjacent objects, and stacked or cluttered arrangements. Compare detection and spatial-processing behavior across the conditions and preserve representative failure cases.
### NFR-ROB-03 — Evaluate Spatial Variation Within the Local Workspace

**Requirement:**

The SmartTruck MVP shall evaluate spatial-perception performance across representative object positions and viewing conditions within the configured local manipulation workspace.

The evaluation shall include variation in, as applicable:

- Object distance from the camera
- Horizontal and vertical object position
- Object orientation
- Camera-relative viewing angle
- Object height or stack position

Evaluation conditions shall remain within the documented operating assumptions of the MVP.

**Source:**

SN-CV-04, SN-CV-06, SN-MECH-01, SN-MECH-02, DEC-012, DEC-013

**Priority:**

Should

**Verification method:**

Generate controlled Blender evaluation scenes that vary object position, distance, orientation, and viewing geometry within the defined local workspace. Compare detection, range, XYZ-position, and validity behavior across the tested conditions and document significant failure cases.
## 14. Code Quality Requirements

### NFR-QUAL-01 — Maintain Readable and Reviewable Source Code

**Requirement:**

The SmartTruck MVP source code shall be organized and documented so that another technical reviewer can understand the major processing logic without relying on undocumented developer knowledge.

The codebase shall use, as applicable:

- Descriptive module, class, function, and variable names
- Consistent formatting
- Docstrings for non-trivial public functions and modules
- Type annotations where they improve interface clarity
- Comments for non-obvious coordinate, geometry, or algorithmic assumptions
- Removal of obsolete debugging code before public release

**Source:**

SN-SW-01, SN-SW-02, SN-REV-02, SN-REV-05

**Priority:**

Must

**Verification method:**

Inspect representative modules from each major pipeline stage and confirm that their responsibilities, interfaces, coordinate assumptions, and non-obvious processing logic can be understood from the source code and associated documentation.
### NFR-QUAL-02 — Use Explicit Coordinate Frames and Units

**Requirement:**

The SmartTruck MVP shall use explicit and consistent coordinate-frame identifiers and measurement units throughout spatial calculations, interfaces, logs, tests, and controller-ready outputs.

The implementation shall:

- Identify the coordinate frame associated with spatial values
- Document the measurement units used by each interface
- Perform unit conversions explicitly when required
- Avoid relying on undocumented assumptions about axis orientation or units
- Preserve camera-frame and arm-base-frame values as distinguishable quantities

**Source:**

SN-CTRL-04, SN-SW-02, NFR-MOD-02, DEC-008

**Priority:**

Must

**Verification method:**

Inspect representative spatial-processing modules, tests, configuration, and controller outputs. Confirm that coordinate frames and units are explicitly identified and that any required frame or unit conversions are documented and reproducible.
## 15. Interface and Interoperability Requirements

### NFR-INT-01 — Validate the Controller-Ready Output Schema

**Requirement:**

The SmartTruck MVP shall define and validate a consistent machine-readable schema for controller-ready perception output.

The schema shall specify, as applicable:

- Field names
- Data types
- Required and optional fields
- Coordinate-frame identifiers
- Measurement units
- Object identifiers and classes
- Confidence and validity fields
- Spatial measurements
- Target-selection status
- Error or unavailable-value representation

Changes to the schema that affect downstream consumers shall be documented.

**Source:**

SN-CTRL-04, SN-CTRL-06, SN-MECH-06, SN-SW-02, FR-OUTPUT-03, DEC-008, DEC-009

**Priority:**

Must

**Verification method:**

Validate representative controller-ready JSON outputs against the documented schema and confirm that required fields, data types, coordinate frames, units, validity indicators, and unavailable-value behavior are represented consistently.
### NFR-INT-02 — Keep the Perception Interface Independent of Robot-Control Implementation

**Requirement:**

The SmartTruck MVP shall keep the perception output interface decoupled from any specific inverse-kinematics, motion-planning, grasp-control, or actuator implementation.

The perception layer shall provide spatial and validity information needed by a future controller without embedding controller-specific assumptions into the perception pipeline.

The interface shall therefore expose controller-relevant information such as:

- Object identity and class
- Spatial coordinates
- Coordinate-frame identifiers
- Arm-to-object distance
- Confidence and validity status
- Visibility or occlusion status
- Perception-level target-selection status

The interface shall not represent a selected object as physically reachable, graspable, or executable unless those properties are determined by a future robotics-control layer.

**Source:**

SN-CTRL-06, SN-MECH-05, SN-MECH-06, SN-SW-02, DEC-004, DEC-009

**Priority:**

Must

**Verification method:**

Inspect the perception modules and controller-ready output schema. Confirm that the perception pipeline does not depend on inverse kinematics, motion planning, collision checking, grasp execution, or actuator-control implementations and does not report perception-level target selection as proof of robotic reachability.
## 16. Evaluation Integrity Requirements

### NFR-EVAL-01 — Preserve Train, Validation, and Test Separation

**Requirement:**

The SmartTruck MVP shall maintain separation between training, validation, and final test data used for quantitative model evaluation.

The final synthetic test set shall not be used for:

- Model training
- Hyperparameter fitting
- Threshold tuning based on test performance
- Iterative selection of a preferred model based on test results

Scene or frame identifiers shall be used where necessary to prevent unintended overlap between dataset partitions.

If the final test set is intentionally changed, the new dataset version and reason for the change shall be documented.

**Source:**

SN-CV-04, SN-CV-05, SN-REV-03, FR-SYN-08, NFR-REP-02

**Priority:**

Must

**Verification method:**

Inspect dataset-generation configuration, partition identifiers, training records, and evaluation configuration. Confirm that final test samples are distinct from training and validation samples and that the final test set was not used for model fitting or iterative tuning.
### NFR-EVAL-02 — Account for Invalid and Failed Evaluation Samples

**Requirement:**

The SmartTruck MVP shall not silently exclude failed or invalid samples from quantitative evaluation results.

Evaluation reports shall identify, as applicable:

- Total attempted samples or objects
- Successfully evaluated samples or objects
- Samples excluded because required ground truth was unavailable
- Samples rejected because perception or spatial measurements were invalid
- Processing failures
- The reason for each category of exclusion

Metrics that require valid spatial estimates may be calculated only on valid samples, but the corresponding validity or failure rate shall be reported alongside those metrics.

**Source:**

SN-CV-05, SN-CV-06, SN-REV-03, SN-REV-04, FR-EVAL-11, NFR-REL-01, NFR-REL-02

**Priority:**

Must

**Verification method:**

Inspect the evaluation implementation and a completed evaluation report. Confirm that failed, invalid, and excluded samples are counted and categorized and that reported spatial-accuracy metrics clearly state the number of valid samples on which they were calculated.
## 17. Safety and Claim-Boundary Requirements

### NFR-SAFE-01 — Do Not Represent the MVP as a Safety-Rated Control System

**Requirement:**

The SmartTruck MVP shall not present its perception results, target-selection output, or controller-ready interface as a safety-certified or safety-rated control system.

Public documentation and demonstrations shall make clear that:

- Perception confidence does not constitute a safety guarantee
- Perception-level target selection does not establish robotic reachability or grasp safety
- Collision avoidance and motion safety are outside the MVP scope
- Human-presence detection and safety interlocks are not implemented unless explicitly added and validated in a future phase
- Physical deployment would require additional robotics, controls, hazard analysis, and safety validation

**Source:**

SN-SAFE-01, SN-SAFE-04, SN-SAFE-05, SN-MECH-05, SN-REV-04, DEC-003, DEC-009

**Priority:**

Must

**Verification method:**

Inspect the README, architecture documentation, demonstrations, controller-interface documentation, and other public-facing materials. Confirm that the MVP is described as a perception prototype and that no safety-certification, safe-motion, or safe-autonomous-operation claim is made.
### NFR-SAFE-02 — Keep Controller-Ready Output Separate From Physical Actuation

**Requirement:**

The SmartTruck MVP controller-ready output shall be treated as a simulated or software-interface output and shall not directly command physical actuators.

The MVP shall not automatically convert perception results into:

- Motor commands
- Joint commands
- End-effector trajectories
- Gripper commands
- Vehicle or frame movement
- Other physical actuator signals

Any future connection to physical hardware shall require a separately designed and validated robotics-control layer, including appropriate motion planning, safety controls, and hardware interfaces.

**Source:**

SN-SAFE-01, SN-SAFE-04, SN-SAFE-05, SN-CTRL-06, SN-CTRL-07, SN-MECH-06, DEC-003, DEC-009

**Priority:**

Must

**Verification method:**

Inspect the software architecture, controller-ready output interface, and MVP demonstration. Confirm that perception output terminates at the documented software interface or simulation boundary and that no module directly issues physical actuator commands.
## 18. Privacy and Public-Data Requirements

### NFR-PRIV-01 — Use Release-Safe Data in Public Project Materials

**Requirement:**

Publicly released SmartTruck datasets, examples, screenshots, videos, evaluation artifacts, and demonstrations shall use synthetic data or other media that can be shared appropriately.

The public repository shall not include:

- Private workplace imagery
- Confidential operational footage
- Personally identifying employee information
- Proprietary documents or datasets
- Media whose redistribution rights are unclear

Real-world images or videos used only for experimental testing shall be kept separate from public release when their sharing status is uncertain.

**Source:**

Phase 1 Project Charter, SN-REV-01, SN-REV-04, SN-REV-07, DEC-001, DEC-013

**Priority:**

Must

**Verification method:**

Inspect all media, datasets, demonstrations, and evaluation artifacts intended for public release. Confirm that each item is synthetic, explicitly shareable, or otherwise appropriate for inclusion in the public portfolio repository.
## 19. Security Requirements

### NFR-SEC-01 — Keep Credentials and Secrets Out of the Repository

**Requirement:**

The SmartTruck MVP shall not store credentials, access tokens, API keys, passwords, private keys, or other secrets directly in version-controlled source files, configuration files, notebooks, logs, or documentation.

If a future component requires a secret or credential, the project shall use an appropriate external configuration mechanism such as environment variables or an untracked local configuration file.

Example configuration files intended for public use shall contain placeholders rather than real credentials.

**Source:**

SN-SW-03, SN-SW-07, SN-REV-05

**Priority:**

Must

**Verification method:**

Inspect tracked source files, configuration files, notebooks, documentation, and Git-visible project artifacts. Confirm that no real credentials or secrets are present and that any required sensitive values are supplied through documented external configuration.
## 20. Non-Functional Requirements Summary

| Category | Must | Should | Could | Total |
|---|---:|---:|---:|---:|
| Performance | 2 | 1 | 0 | 3 |
| Accuracy and Validation | 6 | 0 | 0 | 6 |
| Reproducibility | 3 | 0 | 0 | 3 |
| Maintainability and Modularity | 2 | 1 | 0 | 3 |
| Implementation Constraints | 3 | 0 | 0 | 3 |
| Reliability and Failure Handling | 1 | 2 | 0 | 3 |
| Testability | 3 | 0 | 0 | 3 |
| Documentation and Portfolio | 6 | 0 | 0 | 6 |
| Portability and Environment | 2 | 0 | 0 | 2 |
| Data and Repository Management | 2 | 0 | 0 | 2 |
| Robustness | 0 | 3 | 0 | 3 |
| Code Quality | 2 | 0 | 0 | 2 |
| Interface and Interoperability | 2 | 0 | 0 | 2 |
| Evaluation Integrity | 2 | 0 | 0 | 2 |
| Safety and Claim Boundaries | 2 | 0 | 0 | 2 |
| Privacy and Public Data | 1 | 0 | 0 | 1 |
| Security | 1 | 0 | 0 | 1 |
| **Total** | **40** | **7** | **0** | **47** |
