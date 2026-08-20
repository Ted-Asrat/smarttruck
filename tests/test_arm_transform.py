from smarttruck.geometry.transform import (
    RigidTransform,
    transform_camera_to_arm_base,
)


def test_identity_transform_preserves_position_in_arm_base_frame():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base == (1.0, 2.0, 3.0)
    assert result.arm_base_frame_id == "arm_base_01"
    assert result.transformation_validity is True
    assert result.transformation_status == "valid"


def test_translation_is_applied_in_arm_base_frame():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.5, -1.0, 2.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base == (1.5, 1.0, 5.0)


def test_rotation_is_applied_before_translation():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (0.0, -1.0, 0.0),
            (1.0, 0.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(1.0, 2.0, 3.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 0.0, 0.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base == (1.0, 3.0, 3.0)


def test_rejects_transform_marked_invalid():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=False,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_invalid_camera_frame_position():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=False,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_source_frame_mismatch():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_other",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_destination_frame_mismatch():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_other",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_translation_unit_mismatch():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(100.0, 0.0, 0.0),
        translation_unit="cm",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_nonrigid_scaling_rotation_matrix():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (2.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_reflection_rotation_matrix():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (-1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_nonfinite_translation():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(float("nan"), 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_nonfinite_camera_position():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(float("nan"), 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_preserves_source_camera_position_traceability():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(1.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_camera == (1.0, 2.0, 3.0)
    assert result.position_arm_base == (2.0, 2.0, 3.0)


def test_preserves_transform_configuration_traceability():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.configuration_ref == "config_001"


def test_rejects_missing_transform_identifier():
    transform = RigidTransform(
        transform_id="",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_missing_transform_configuration_reference():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_missing_source_frame_identifier():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_missing_destination_frame_identifier():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_missing_scene_identifier():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_missing_frame_identifier():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_missing_detection_identifier():
    transform = RigidTransform(
        transform_id="camera_to_arm_001",
        source_frame_id="camera_01",
        destination_frame_id="arm_base_01",
        rotation=(
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
        ),
        translation=(0.0, 0.0, 0.0),
        translation_unit="m",
        transformation_validity=True,
        configuration_ref="config_001",
    )

    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=transform,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"


def test_rejects_missing_transform_without_crashing():
    result = transform_camera_to_arm_base(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        position_camera=(1.0, 2.0, 3.0),
        camera_spatial_validity=True,
        position_unit="m",
        camera_frame_id="camera_01",
        arm_base_frame_id="arm_base_01",
        transform=None,
    )

    assert result.position_arm_base is None
    assert result.transformation_validity is False
    assert result.transformation_status == "invalid"
