# SmartTruck Stakeholder Needs

## Document Control

| Field | Value |
|---|---|
| Project | SmartTruck Unloading System |
| Engineering OS phase | Phase 2 — Requirements Analysis |
| Document | Stakeholder Needs |
| Version | 0.1 |
| Status | Draft |
| Date | 2026-08-06 |
| Owner | Tewodros Asrat |

## 1. Purpose

This document identifies the needs of the stakeholders affected by or interested in the SmartTruck perception prototype.

These needs describe the desired outcomes from the stakeholder perspective. They are not yet detailed technical requirements.

The stakeholder needs will later be converted into traceable functional and nonfunctional system requirements.
## 2. Stakeholder Groups

The SmartTruck project has the following stakeholder groups:

- Operations stakeholders
- Worker-safety stakeholders
- Robotics and controls engineers
- Computer-vision engineers
- Mechanical-system designers
- Software developers
- Technical reviewers and recruiters
## 3. Operations Stakeholder Needs

### SN-OPS-01

Operations stakeholders need the system concept to support faster and more consistent trailer unloading.

### SN-OPS-02

Operations stakeholders need package and bin locations to be identified without relying only on manual visual inspection.

### SN-OPS-03

Operations stakeholders need the system to provide a clear selected target for the simulated unloading controller.

### SN-OPS-04

Operations stakeholders need invalid or uncertain measurements to be reported instead of treated as reliable.

### SN-OPS-05

Operations stakeholders need the system outputs to be understandable and reviewable during a demonstration.
## 4. Worker-Safety Stakeholder Needs

### SN-SAFE-01

Worker-safety stakeholders need the system concept to reduce repetitive manual package handling.

### SN-SAFE-02

Worker-safety stakeholders need the concept to reduce exposure to repeated lifting, reaching, bending, and fatigue-producing tasks.

### SN-SAFE-03

Worker-safety stakeholders need uncertain perception results to be identified before they are passed to a simulated controller.

### SN-SAFE-04

Worker-safety stakeholders need the project to avoid claims of safety improvement that are not supported by evidence.

### SN-SAFE-05

Worker-safety stakeholders need physical actuation and safety-rated control to remain outside the initial prototype scope.
## 5. Robotics and Controls Stakeholder Needs

### SN-CTRL-01

Robotics and controls stakeholders need each detected package or bin to have a unique identifier.

### SN-CTRL-02

Robotics and controls stakeholders need the three-dimensional position of each valid object.

### SN-CTRL-03

Robotics and controls stakeholders need the distance between each valid object and the defined mechanical-arm reference.

### SN-CTRL-04

Robotics and controls stakeholders need all spatial values to include explicit units and coordinate-frame information.

### SN-CTRL-05

Robotics and controls stakeholders need the system to identify one selected target or explicitly report that no valid target exists.

### SN-CTRL-06

Robotics and controls stakeholders need structured, machine-readable output suitable for a simulated central controller.

### SN-CTRL-07

Robotics and controls stakeholders need missing, invalid, or uncertain measurements to be clearly represented in the output.
## 6. Computer-Vision Stakeholder Needs

### SN-CV-01

Computer-vision stakeholders need reproducible RGB images, instance masks, depth maps, and object metadata.

### SN-CV-02

Computer-vision stakeholders need clearly defined package and bin classes.

### SN-CV-03

Computer-vision stakeholders need camera parameters and camera pose for spatial calculations.

### SN-CV-04

Computer-vision stakeholders need predicted detections and spatial measurements to be compared with Blender-generated ground truth.

### SN-CV-05

Computer-vision stakeholders need separate metrics for detection, segmentation, depth, and three-dimensional position.

### SN-CV-06

Computer-vision stakeholders need representative failure cases to be preserved and analyzed.

### SN-CV-07

Computer-vision stakeholders need synthetic and real-image results to be reported separately.
## 7. Mechanical-System Designer Needs

### SN-MECH-01

Mechanical-system designers need the perception outputs to correspond to the trailer geometry and package locations represented in Blender.

### SN-MECH-02

Mechanical-system designers need a defined mechanical-arm reference point or pose.

### SN-MECH-03

Mechanical-system designers need package and bin dimensions to be available when known.

### SN-MECH-04

Mechanical-system designers need the system to distinguish between detected objects and objects considered valid for target selection.

### SN-MECH-05

Mechanical-system designers need the prototype to avoid implying that every detected object is physically reachable or graspable.

### SN-MECH-06

Mechanical-system designers need coordinate systems and spatial relationships to be documented clearly enough for future integration with reachability, grasping, and motion-planning modules.
## 8. Software Developer Needs

### SN-SW-01

Software developers need the perception pipeline to be divided into clear, modular components.

### SN-SW-02

Software developers need documented inputs, outputs, data types, units, and error behavior for each component.

### SN-SW-03

Software developers need configuration values to be separated from source code when practical.

### SN-SW-04

Software developers need reproducible setup and execution instructions.

### SN-SW-05

Software developers need automated tests for critical geometry, depth, transformation, and output functions.

### SN-SW-06

Software developers need errors and invalid data conditions to produce clear messages rather than silent failures.

### SN-SW-07

Software developers need generated datasets, model files, and outputs to be managed without unnecessarily increasing repository size.
## 9. Technical Reviewer and Recruiter Needs

### SN-REV-01

Technical reviewers need the project problem, scope, and technical contribution to be understandable without confidential workplace context.

### SN-REV-02

Technical reviewers need clear evidence of requirements analysis, architecture, implementation, testing, and validation.

### SN-REV-03

Technical reviewers need quantitative results supported by documented ground truth and evaluation methods.

### SN-REV-04

Technical reviewers need the project limitations and unresolved risks to be stated honestly.

### SN-REV-05

Technical reviewers need the repository structure, setup instructions, sample outputs, and demonstration materials to be easy to navigate.

### SN-REV-06

Recruiters need to identify the candidate’s contributions in computer vision, synthetic data, spatial geometry, software engineering, and systems thinking within several minutes.

### SN-REV-07

Recruiters need the project to remain relevant to internships and junior-level roles without making unsupported claims of industrial or commercial readiness.
## 10. Stakeholder-Need Priorities

The stakeholder needs use the following priorities:

- **Must:** Required for the initial portfolio release.
- **Should:** Important, but may be limited if time or technical constraints require.
- **Could:** Valuable future enhancement outside the minimum release.

| Stakeholder need | Priority |
|---|---|
| SN-OPS-01 | Should |
| SN-OPS-02 | Must |
| SN-OPS-03 | Must |
| SN-OPS-04 | Must |
| SN-OPS-05 | Should |
| SN-SAFE-01 | Should |
| SN-SAFE-02 | Should |
| SN-SAFE-03 | Must |
| SN-SAFE-04 | Must |
| SN-SAFE-05 | Must |
| SN-CTRL-01 | Must |
| SN-CTRL-02 | Must |
| SN-CTRL-03 | Must |
| SN-CTRL-04 | Must |
| SN-CTRL-05 | Must |
| SN-CTRL-06 | Must |
| SN-CTRL-07 | Must |
| SN-CV-01 | Must |
| SN-CV-02 | Must |
| SN-CV-03 | Must |
| SN-CV-04 | Must |
| SN-CV-05 | Must |
| SN-CV-06 | Should |
| SN-CV-07 | Should |
| SN-MECH-01 | Must |
| SN-MECH-02 | Must |
| SN-MECH-03 | Should |
| SN-MECH-04 | Must |
| SN-MECH-05 | Must |
| SN-MECH-06 | Should |
| SN-SW-01 | Must |
| SN-SW-02 | Must |
| SN-SW-03 | Should |
| SN-SW-04 | Must |
| SN-SW-05 | Must |
| SN-SW-06 | Must |
| SN-SW-07 | Should |
| SN-REV-01 | Must |
| SN-REV-02 | Must |
| SN-REV-03 | Must |
| SN-REV-04 | Must |
| SN-REV-05 | Must |
| SN-REV-06 | Should |
| SN-REV-07 | Must |
