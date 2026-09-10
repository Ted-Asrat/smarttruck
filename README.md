# SmartTruck

SmartTruck is a Python spatial-perception software project that associates object-level depth measurements with detections, reconstructs 3D positions across coordinate frames, selects perception-level targets deterministically, and produces validated controller-ready output for automated unloading systems.

## Overview

Automated material-handling systems need more than object detection. They must associate spatial measurements with candidate objects, reconstruct useful 3D information, reason across coordinate frames, select a target deterministically, and provide validated output to downstream control software.

SmartTruck develops and verifies this software pipeline incrementally.

The current implementation focuses on the perception-to-controller software boundary rather than physical robot control or production deployment.

## Current Status

**Status:** Prototype / Active Development

Implemented and verified capabilities include:

- Mask-associated depth processing
- Representative range estimation
- Camera-frame 3D reconstruction
- Rigid camera-to-arm coordinate transformation
- Euclidean spatial-distance calculations
- Deterministic target selection
- Controller-ready JSON output
- Explicit validation and unavailable-state handling
- Automated regression testing

Current verification:

```text
140 passed
```

## Processing Pipeline

```text
Instance Mask + Depth Data
          |
          v
   Depth Association
          |
          v
 Representative Range
          |
          v
Camera-Frame 3D Reconstruction
          |
          v
Camera-to-Arm Transformation
          |
          v
   Spatial Distance
          |
          v
Deterministic Target Selection
          |
          v
Validated Controller-Ready JSON
```

## Verified End-to-End Example

The following example uses inputs exercised by the automated tests and runs through the implemented perception-to-controller pipeline:

```text
Mask-associated depth
    → representative range: 3.0 m at pixel (1, 1)
    → camera XYZ: [0.0, 0.0, 3.0] m
    → arm-base XYZ: [0.0, 0.0, 3.0] m
    → camera distance: 3.0 m
    → arm distance: 3.0 m
    → selected target: det_001
    → controller status: TARGET_SELECTED
```

The resulting controller-facing JSON is:

```json
{
  "scene_id": "scene_001",
  "frame_id": "frame_001",
  "processing_status": "TARGET_SELECTED",
  "objects": [
    {
      "detection_id": "det_001",
      "object_class": "package",
      "detection_confidence": 0.95,
      "visibility_state": "visible",
      "occlusion_state": null,
      "measurement_validity": {
        "detection_validity": true,
        "range_validity": true,
        "camera_spatial_validity": true,
        "transformation_validity": true,
        "arm_spatial_validity": true,
        "camera_distance_validity": true,
        "arm_distance_validity": true
      },
      "representative_range": 3.0,
      "range_unit": "m",
      "position_camera": [0.0, 0.0, 3.0],
      "camera_frame_id": "camera_01",
      "position_arm_base": [0.0, 0.0, 3.0],
      "arm_base_frame_id": "arm_base_01",
      "position_unit": "m",
      "camera_distance": 3.0,
      "camera_distance_validity": true,
      "arm_distance": 3.0,
      "arm_distance_validity": true,
      "distance_unit": "m",
      "target_candidate": true,
      "selected_target": true,
      "object_status": "valid",
      "error": null
    }
  ],
  "selected_target_id": "det_001",
  "configuration_ref": "config_001",
  "errors": []
}
```

## Project Structure

```text
src/smarttruck/
├── depth/
│   └── association.py
├── geometry/
│   ├── distance.py
│   ├── reconstruction.py
│   └── transform.py
├── output/
│   └── controller.py
└── selection/
    └── target.py

tests/
├── test_arm_transform.py
├── test_camera_reconstruction.py
├── test_controller_output.py
├── test_depth_association.py
├── test_spatial_distance.py
└── test_target_selection.py
```

Engineering requirements, architecture decisions, interface contracts, traceability, and phase-gate documentation are maintained under:

```text
docs/engineering_os/
```

## Technologies

- Python 3.12+
- pytest
- Git
- JSON-based structured output

## Setup

Create and activate an isolated Python environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project with its test dependencies:

```bash
python -m pip install -e ".[test]"
```

Run the verification suite:

```bash
python -m pytest -q
```

## Engineering Approach

The project follows a requirements-driven workflow:

1. Define stakeholder needs and use cases.
2. Establish functional and nonfunctional requirements.
3. Define architecture, coordinate systems, and interface contracts.
4. Implement small, independently testable components.
5. Verify behavior with automated tests.
6. Maintain requirement-to-implementation traceability.
7. Record significant engineering decisions explicitly.

The repository preserves supporting engineering documentation so that design decisions can be reviewed alongside the implementation.

## Current Scope Boundaries

The repository currently demonstrates software-level spatial processing and target-selection behavior.

It does **not** currently claim:

- Physical robotic manipulation
- Inverse kinematics or motion planning
- Grasp planning
- Actuator control
- Production deployment
- Production-scale performance results

These boundaries are intentional so that documented capabilities remain aligned with implemented and verified evidence.

## Repository Goals

SmartTruck is intended to demonstrate practical work in:

- Python software development
- Spatial geometry
- Validation and error handling
- Automated software testing
- Deterministic system behavior
- Interface design
- Technical documentation
- Requirements traceability
