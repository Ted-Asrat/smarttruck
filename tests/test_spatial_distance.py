from smarttruck.geometry.distance import (
    SpatialReference,
    calculate_spatial_distances,
)


def test_calculates_camera_and_arm_distances_from_compatible_positions():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance == 10.0
    assert result.arm_distance_validity is True
    assert result.distance_unit == "m"
    assert result.camera_reference_id == "camera_origin"
    assert result.arm_reference_id == "arm_base_origin"
    assert result.distance_status == "valid"


def test_preserves_valid_camera_distance_when_arm_position_is_invalid():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=None,
        arm_spatial_validity=False,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_unit == "m"
    assert result.distance_status == "partial"


def test_rejects_camera_distance_when_camera_position_is_invalid():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=None,
        camera_spatial_validity=False,
        camera_frame_id="camera_01",
        position_arm_base=None,
        arm_spatial_validity=False,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "invalid"


def test_rejects_arm_distance_when_arm_reference_is_invalid():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=False,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "partial"


def test_rejects_camera_distance_when_camera_reference_is_invalid():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=False,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance == 10.0
    assert result.arm_distance_validity is True
    assert result.distance_status == "partial"


def test_rejects_camera_distance_when_reference_frame_mismatches():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_other",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance == 10.0
    assert result.arm_distance_validity is True
    assert result.distance_status == "partial"


def test_rejects_arm_distance_when_reference_frame_mismatches():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_other",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "partial"


def test_rejects_camera_distance_when_reference_unit_mismatches():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="cm",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance == 10.0
    assert result.arm_distance_validity is True
    assert result.distance_status == "partial"


def test_rejects_arm_distance_when_reference_unit_mismatches():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="cm",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "partial"


def test_rejects_noncanonical_position_unit():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="cm",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="cm",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(300.0, 400.0, 1200.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 600.0, 800.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="cm",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "invalid"


def test_rejects_nonfinite_camera_position():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(float("nan"), 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance == 10.0
    assert result.arm_distance_validity is True
    assert result.distance_status == "partial"


def test_rejects_nonfinite_arm_position():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, float("inf"), 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "partial"


def test_rejects_nonfinite_camera_reference_position():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(float("nan"), 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance == 10.0
    assert result.arm_distance_validity is True
    assert result.distance_status == "partial"


def test_rejects_nonfinite_arm_reference_position():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, float("inf"), 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "partial"


def test_preserves_camera_distance_when_arm_reference_is_missing():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=None,
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.arm_reference_id is None
    assert result.distance_status == "partial"


def test_preserves_arm_distance_when_camera_reference_is_missing():
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=None,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.camera_reference_id is None
    assert result.arm_distance == 10.0
    assert result.arm_distance_validity is True
    assert result.distance_status == "partial"


def test_rejects_camera_distance_when_reference_identifier_is_missing():
    camera_reference = SpatialReference(
        reference_id="",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance == 10.0
    assert result.arm_distance_validity is True
    assert result.distance_status == "partial"


def test_rejects_arm_distance_when_reference_identifier_is_missing():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "partial"


def test_rejects_distance_record_when_scene_identifier_is_missing():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "invalid"


def test_rejects_distance_record_when_frame_identifier_is_missing():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "invalid"


def test_rejects_distance_record_when_detection_identifier_is_missing():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "invalid"


def test_rejects_camera_distance_when_frame_identifier_is_missing():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance == 10.0
    assert result.arm_distance_validity is True
    assert result.distance_status == "partial"


def test_rejects_arm_distance_when_frame_identifier_is_missing():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "partial"


def test_rejects_malformed_camera_reference_without_crashing():
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference="invalid_reference",
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance == 10.0
    assert result.arm_distance_validity is True
    assert result.distance_status == "partial"


def test_rejects_malformed_arm_reference_without_crashing():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference="invalid_reference",
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "partial"


def test_rejects_nonboolean_camera_spatial_validity():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity="invalid",
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity=True,
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance is None
    assert result.camera_distance_validity is False
    assert result.arm_distance == 10.0
    assert result.arm_distance_validity is True
    assert result.distance_status == "partial"


def test_rejects_nonboolean_arm_spatial_validity():
    camera_reference = SpatialReference(
        reference_id="camera_origin",
        frame_id="camera_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )
    arm_reference = SpatialReference(
        reference_id="arm_base_origin",
        frame_id="arm_base_01",
        position=(0.0, 0.0, 0.0),
        position_unit="m",
        reference_validity=True,
    )

    result = calculate_spatial_distances(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(3.0, 4.0, 12.0),
        camera_spatial_validity=True,
        camera_frame_id="camera_01",
        position_arm_base=(0.0, 6.0, 8.0),
        arm_spatial_validity="invalid",
        arm_base_frame_id="arm_base_01",
        position_unit="m",
        camera_reference=camera_reference,
        arm_reference=arm_reference,
    )

    assert result.camera_distance == 13.0
    assert result.camera_distance_validity is True
    assert result.arm_distance is None
    assert result.arm_distance_validity is False
    assert result.distance_status == "partial"
