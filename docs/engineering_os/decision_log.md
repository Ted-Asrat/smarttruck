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
