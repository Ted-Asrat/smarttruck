# SmartTruck Unloading System

## Phase 1 — Project Charter and Problem Definition

## Document Control

| Field | Value |
|---|---|
| Project | SmartTruck Unloading System |
| Engineering OS phase | Phase 1 — Project Charter |
| Version | 0.1 |
| Status | Draft |
| Date | 2026-08-06 |
| Owner | Tewodros Asrat |

## 1. Project Purpose

SmartTruck is a standalone, employer-neutral engineering portfolio project.

The project explores how computer vision, simulated depth sensing, synthetic data, and spatial reasoning can support a conceptual automated trailer-unloading system.

The initial implementation focuses on the perception pipeline. It will detect packages and bins, estimate or obtain depth, calculate three-dimensional object positions, measure distance relative to a conceptual mechanical arm, and produce structured data for a simulated central controller.

The project does not claim to be a complete commercial unloading robot. Physical actuation, grasp control, and full motion planning remain conceptual or simulated.

## 2. Stakeholder Problem

Trailer unloading can require repeated package identification, lifting, repositioning, and transfer inside a constrained environment.

The process may be affected by:

- Package size and shape variation
- Stacked or partially hidden objects
- Limited maneuvering space
- Repetitive manual handling
- Worker fatigue
- Staffing dependency
- Inconsistent package placement

A robotic unloading controller cannot rely on object labels or segmentation masks alone. It also needs spatial information describing where each package is located, how far it is from the mechanical arm, and whether the available measurement is valid.

### Core Engineering Problem

How can an RGB-D or simulated-depth perception system convert trailer-scene imagery into validated three-dimensional package information suitable for a conceptual robotic unloading controller?

## 3. Project Objectives

### Primary Objective

Develop and validate a perception prototype that identifies packages and bins in a simulated trailer environment and converts visual observations into controller-ready three-dimensional spatial data.

### Operational Objective

Demonstrate a system concept intended to reduce trailer package-handling and unloading time by improving object identification, spatial measurement, and target selection.

Any reduction in unloading time will be presented as a design goal unless supported by controlled simulation or experimental evidence.

### Secondary Objectives

The project should also demonstrate potential to:

- Reduce repetitive manual handling
- Reduce worker exposure to lifting and awkward postures
- Reduce labor dependency for routine unloading tasks
- Reduce fatigue-related productivity loss
- Improve consistency of package identification and selection
- Support future robotic grasping and motion-planning development

  ## 4. Stakeholders

### Operations Stakeholder

Needs a system concept that could support reduced unloading time, more consistent throughput, and reduced dependence on repetitive manual package handling.

### Worker-Safety Stakeholder

Needs the system concept to reduce exposure to repeated lifting, reaching, bending, and fatigue-producing tasks.

### Robotics and Controls Stakeholder

Needs reliable spatial information, including:

- Object identity
- Three-dimensional position
- Distance from the arm reference
- Object dimensions
- Confidence
- Coordinate-frame information
- Measurement validity

### Computer-Vision Engineer

Needs reproducible images, masks, depth data, camera parameters, evaluation metrics, and failure-case evidence.

### Mechanical-System Designer

Needs perception outputs that correspond to the trailer geometry, movable frame, arm-reference points, package dimensions, and conceptual workspace.

### Technical Reviewer or Recruiter

Needs clear evidence of engineering reasoning, system decomposition, implementation discipline, quantitative validation, and honest limitations.

## 5. Scope Boundaries

### In Scope

The initial portfolio release includes:

- Selective refinement of the existing Blender model
- Trailer-scene representation
- Packages and bins with known geometry
- Camera placement and calibration data
- Mechanical-arm reference coordinates
- RGB image generation
- Instance-mask generation
- Depth-map generation
- Object-coordinate and dimension export
- Camera-pose export
- Package and bin detection or segmentation
- Depth association with detected objects
- Three-dimensional position calculation
- Camera-to-object distance calculation
- Arm-to-object distance calculation
- Candidate-package selection using a documented rule
- Perception-output visualization
- Controller-ready JSON generation
- Comparison with Blender ground truth
- Evaluation metrics and failure analysis
- Preservation of the Detectron2 experiment as an initial baseline

### Out of Scope

The initial portfolio release will not claim implementation of:

- A physical robotic unloading machine
- Production-ready industrial hardware
- Final mechanical design
- Structural certification
- Motor or actuator sizing
- Real-time actuator control
- Closed-loop grasp control
- Complete inverse kinematics
- Collision-free motion planning
- Package grasp-stability analysis
- End-effector validation
- Human detection or safety-rated stopping
- Industrial safety certification
- Real-world unloading-time reduction
- Generalization to every package type and trailer condition
- Deployment in an active workplace
- Integration with confidential operational systems

## 6. Assumptions

- The first validated implementation will use Blender-generated scenes with known object geometry, depth, coordinates, and camera parameters.
- Packages and bins will initially be treated as rigid objects.
- Depth will come from Blender-generated depth maps or a simulated RGB-D sensor.
- The project will define world, camera, arm-reference, and object coordinate frames.
- The mechanical arm will initially be represented by a known reference point or pose.
- Completely hidden objects are not expected to be detected.
- The first target-selection method may use a simple documented rule such as nearest valid object or highest-confidence reachable object.
- The initial prototype may operate offline or below real-time speed.
- Real photographs and videos may be used for qualitative testing, but not as quantitative ground truth unless reliable measurements are available.
- Operational figures will be treated as representative design assumptions rather than confidential or site-specific measurements.

## 7. Constraints

- Development time is limited, so work must prioritize visible, testable portfolio value.
- Blender refinement must be limited to geometry and metadata required for perception, validation, and demonstration.
- The current Blender model is conceptual and may not contain production-quality dimensions, materials, rigging, or mechanical constraints.
- The existing synthetic dataset may not include all required depth, camera, object, and coordinate metadata.
- Synthetic scenes may not fully represent real lighting, clutter, deformation, sensor noise, and package variation.
- Real images and videos may not provide reliable calibration, object dimensions, or depth ground truth.
- Available computing resources may limit dataset size, model complexity, and training duration.
- The mechanical arm and reachable workspace may remain simplified or conceptual.
- Public materials must exclude confidential workplace details, internal metrics, proprietary layouts, and employer-specific information.
- The project must remain reproducible on the documented development environment.

## 8. Major Risks and Mitigations

### Risk 1 — Scope Expansion

The project may expand into mechanical design, grasping, controls, motion planning, and hardware before the perception prototype is validated.

**Mitigation:**

- Keep perception and controller-ready spatial data as the initial product.
- Treat actuation and grasping as conceptual or simulated.
- Require a documented decision before adding a major subsystem.

### Risk 2 — Excessive Blender Refinement

Too much time may be spent improving visual appearance without improving validation.

**Mitigation:**

Refine only:

- Camera geometry
- Package and bin geometry
- Package placement
- Arm-reference geometry
- Lighting needed for dataset diversity
- Ground-truth export capability
- Demonstration-critical trailer elements

### Risk 3 — Incorrect Depth Interpretation

Blender depth values, clipping ranges, units, or normalization may be interpreted incorrectly.

**Mitigation:**

- Validate depth using scenes with known distances.
- Document units and conversion formulas.
- Inspect raw depth values.
- Add automated depth sanity tests.

### Risk 4 — Coordinate-Frame Errors

Camera, world, object, and arm coordinates may be mixed, producing plausible but incorrect measurements.

**Mitigation:**

- Define every coordinate frame explicitly.
- Store transformation matrices.
- Test transformations using known synthetic positions.
- Visualize axes and reference points.

### Risk 5 — Synthetic-to-Real Gap

Strong synthetic performance may not transfer to photographs or video.

**Mitigation:**

- Use domain randomization.
- Vary lighting, texture, camera pose, distance, and occlusion.
- Report synthetic and real-image results separately.
- Avoid claims of real-world readiness.

### Risk 6 — Unsupported Operational Claims

Public materials may imply proven reductions in labor, injuries, or unloading time.

**Mitigation:**

Use language such as:

- Designed to support
- Intended to reduce
- Conceptual benefit
- Representative scenario
- Requires real-world validation

### Risk 7 — Weak Reproducibility

The demonstration may work only in one notebook or on one machine.

**Mitigation:**

- Document the development environment.
- Separate data generation, perception, geometry, evaluation, and visualization.
- Use configuration files.
- Include reproducible commands and automated tests.

## 9. Existing Evidence

### Blender Conceptual Model

An existing Blender model represents:

- Trailer interior
- Movable structural frame
- Mechanical arms
- Packages
- Bins

The model provides the initial system concept and synthetic-scene foundation, but it requires selective refinement.

### Synthetic Dataset

Synthetic images were previously generated using Blender.

The existing dataset must be audited for:

- Image quality
- Annotation quality
- Class definitions
- Depth availability
- Camera metadata
- Object-coordinate metadata
- Dataset balance
- Reproducibility

### Detectron2 Baseline

A Detectron2 fine-tuning experiment was previously completed for package detection or segmentation.

This work will be preserved as an initial two-dimensional perception baseline.

It will not remain the center of the final system because segmentation alone does not provide the depth, three-dimensional position, or arm-relative distance required by a robotic controller.

### Photograph and Video Testing

Some qualitative testing was previously performed using photographs and video.

These results may demonstrate preliminary synthetic-to-real behavior, but they will not be treated as formal quantitative validation unless reliable ground truth is available.

### Validated Technical Pivot

The project focus has shifted from segmentation-centered perception to an RGB-D or simulated-depth pipeline that produces validated spatial data.

## 10. Measurable Success Criteria

The following targets are provisional engineering targets for the controlled synthetic prototype. They may be revised after the first baseline evaluation.

### Object Detection or Segmentation

- Report precision and recall on a fixed synthetic test set.
- Initial target: at least 85% precision.
- Initial target: at least 90% recall.
- Detection and segmentation results must be reported separately when both are used.

### Depth Measurement

- Compare predicted object depth with Blender-generated ground truth.
- Initial target: median depth error no greater than 5% of the true camera-to-object distance.
- Invalid depth values must be reported rather than silently replaced.

### Three-Dimensional Position

- Calculate a representative XYZ position for each valid detected object.
- Compare predicted XYZ position with Blender ground truth.
- Initial target: median position error no greater than 50 millimeters.
- Report both median and 90th-percentile position error.

### Arm-to-Object Distance

- Calculate the distance between the defined arm reference and each valid object.
- Compare the predicted distance with Blender ground truth.
- Initial target: median distance error no greater than 50 millimeters.

### Controller Output

- Generate controller-ready JSON for each processed frame.
- Validate the JSON against a documented schema.
- Include coordinate-frame names, units, validity status, and selected-target information.

### End-to-End Demonstration

The demonstration must show:

- RGB scene
- Detected or segmented objects
- Depth information
- Object XYZ coordinates
- Arm-reference position
- Selected target
- Arm-to-object distance
- Controller-ready JSON
- Ground-truth comparison

### Failure Analysis

Document at least three representative failure cases, including the cause, observed effect, and proposed mitigation.

## 11. Definition of Done

The initial SmartTruck portfolio release is complete when:

- The project charter is approved.
- Functional and nonfunctional requirements are documented.
- Coordinate frames and units are defined.
- A reproducible Blender data-generation process exists.
- RGB images, masks, depth maps, camera data, object data, and arm-reference data are exported.
- At least one detection or segmentation method is integrated.
- Object depth is extracted or estimated.
- Object XYZ position is calculated.
- Arm-to-object distance is calculated.
- A target-selection rule is implemented and documented.
- Controller-ready JSON is generated.
- JSON output is validated against a schema.
- Predictions are compared with Blender ground truth.
- Detection, depth, position, and distance metrics are reported.
- Failure cases are documented.
- The Detectron2 work is preserved as a baseline.
- At least one end-to-end demonstration runs from scene input to structured controller output.
- The public repository remains employer-neutral.
- Unsupported claims about safety, productivity, or commercial readiness are avoided.
