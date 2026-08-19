from smarttruck.geometry.reconstruction import reconstruct_camera_position


def test_reconstructs_euclidean_range_at_principal_point():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.position_camera == (0.0, 0.0, 2.0)
    assert result.camera_frame_id == "camera_01"
    assert result.position_unit == "m"
    assert result.spatial_validity is True


def test_rejects_invalid_representative_range():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=False,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_reconstructs_off_axis_euclidean_range_without_treating_it_as_z():
    from math import isclose, sqrt

    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 0),
        representative_range=sqrt(2.0),
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=1.0,
        fy=1.0,
        cx=0.0,
        cy=0.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    x, y, z = result.position_camera

    assert isclose(x, 1.0)
    assert isclose(y, 0.0)
    assert isclose(z, 1.0)
    assert not isclose(z, sqrt(2.0))


def test_rejects_non_euclidean_measurement_semantics():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="axial_depth",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_zero_focal_length_calibration():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=0.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_nonfinite_focal_length_calibration():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=float("nan"),
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_nonfinite_principal_point_calibration():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=float("nan"),
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_missing_camera_frame_identifier():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_missing_camera_intrinsics_reference():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_unknown_range_unit():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="unknown",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_nonfinite_representative_range():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=float("nan"),
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_missing_representative_pixel():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=None,
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_representative_pixel_outside_image_bounds():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(640, 100),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=500.0,
        fy=500.0,
        cx=320.0,
        cy=240.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_requires_explicit_calibration_image_dimensions():
    try:
        reconstruct_camera_position(
            scene_id="scene_001",
            frame_id="frame_001",
            detection_id="det_001",
            representative_pixel=(1, 1),
            representative_range=2.0,
            range_validity=True,
            range_unit="m",
            measurement_semantics="euclidean_range",
            fx=100.0,
            fy=100.0,
            cx=1.0,
            cy=1.0,
            camera_frame_id="camera_01",
            camera_intrinsics_ref="calibration_01",
        )
    except TypeError:
        return

    raise AssertionError("image_width and image_height must be supplied explicitly")


def test_preserves_scene_frame_and_detection_identity():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.scene_id == "scene_001"
    assert result.frame_id == "frame_001"
    assert result.detection_id == "det_001"


def test_requires_explicit_scene_frame_and_detection_identity():
    try:
        reconstruct_camera_position(
            representative_pixel=(1, 1),
            representative_range=2.0,
            range_validity=True,
            range_unit="m",
            measurement_semantics="euclidean_range",
            fx=100.0,
            fy=100.0,
            cx=1.0,
            cy=1.0,
            image_width=640,
            image_height=480,
            camera_frame_id="camera_01",
            camera_intrinsics_ref="calibration_01",
        )
    except TypeError:
        return

    raise AssertionError("scene_id, frame_id, and detection_id must be supplied explicitly")


def test_rejects_empty_scene_identifier():
    result = reconstruct_camera_position(
        scene_id="",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_negative_focal_length_calibration():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=-100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_missing_calibration_image_dimensions():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=None,
        image_height=None,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_nonnumeric_focal_length_without_crashing():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx="invalid",
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_rejects_nonnumeric_representative_pixel_without_crashing():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=("invalid", 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None


def test_preserves_representative_range_traceability():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.representative_range == 2.0


def test_reports_successful_reconstruction_status():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.reconstruction_status == "valid"


def test_rejects_nonnumeric_image_dimensions_without_crashing():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(1, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=100.0,
        fy=100.0,
        cx=1.0,
        cy=1.0,
        image_width="invalid",
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    assert result.spatial_validity is False
    assert result.position_camera is None
    assert result.reconstruction_status == "invalid"


def test_camera_position_norm_matches_representative_range():
    from math import isclose, sqrt

    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(3, 4),
        representative_range=5.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=2.0,
        fy=2.0,
        cx=1.0,
        cy=2.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    x, y, z = result.position_camera
    reconstructed_range = sqrt(x * x + y * y + z * z)

    assert isclose(reconstructed_range, result.representative_range)


def test_increasing_image_v_maps_to_positive_camera_y():
    result = reconstruct_camera_position(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        representative_pixel=(0, 1),
        representative_range=2.0,
        range_validity=True,
        range_unit="m",
        measurement_semantics="euclidean_range",
        fx=1.0,
        fy=1.0,
        cx=0.0,
        cy=0.0,
        image_width=640,
        image_height=480,
        camera_frame_id="camera_01",
        camera_intrinsics_ref="calibration_01",
    )

    _, y, _ = result.position_camera

    assert y > 0
