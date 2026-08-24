import json

from smarttruck.output.controller import (
    ControllerObjectRecord,
    ControllerOutput,
    serialize_controller_output,
)


def test_serializes_valid_selected_target_controller_output():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": True,
            "transformation_validity": True,
            "arm_spatial_validity": True,
            "camera_distance_validity": True,
            "arm_distance_validity": True,
        },
        representative_range=1.25,
        range_unit="m",
        position_camera=(0.10, 0.20, 1.23),
        camera_frame_id="camera",
        position_arm_base=(0.60, 0.20, 1.23),
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=1.25,
        camera_distance_validity=True,
        arm_distance=1.38,
        arm_distance_validity=True,
        distance_unit="m",
        target_candidate=True,
        selected_target=True,
        object_status="valid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="TARGET_SELECTED",
        objects=(object_record,),
        selected_target_id="det_001",
        configuration_ref="config_001",
        errors=(),
    )

    serialized = serialize_controller_output(output)
    decoded = json.loads(serialized)

    assert decoded["scene_id"] == "scene_001"
    assert decoded["frame_id"] == "frame_001"
    assert decoded["processing_status"] == "TARGET_SELECTED"
    assert decoded["selected_target_id"] == "det_001"
    assert len(decoded["objects"]) == 1
    assert decoded["objects"][0]["detection_id"] == "det_001"
    assert decoded["objects"][0]["selected_target"] is True


def test_preserves_object_with_unavailable_spatial_values_as_null():
    object_record = ControllerObjectRecord(
        detection_id="det_002",
        object_class="package",
        detection_confidence=0.91,
        visibility_state="partial",
        occlusion_state="occluded",
        measurement_validity={
            "detection_validity": True,
            "range_validity": False,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
            "arm_distance_validity": False,
        },
        representative_range=None,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error={"stage": "spatial", "type": "invalid_measurement"},
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    decoded = json.loads(serialize_controller_output(output))
    serialized_object = decoded["objects"][0]

    assert len(decoded["objects"]) == 1
    assert serialized_object["representative_range"] is None
    assert serialized_object["position_camera"] is None
    assert serialized_object["position_arm_base"] is None
    assert serialized_object["camera_distance"] is None
    assert serialized_object["arm_distance"] is None


def test_rejects_selected_target_that_is_not_a_target_candidate():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": True,
            "transformation_validity": True,
            "arm_spatial_validity": True,
            "camera_distance_validity": True,
            "arm_distance_validity": True,
        },
        representative_range=1.25,
        range_unit="m",
        position_camera=(0.10, 0.20, 1.23),
        camera_frame_id="camera",
        position_arm_base=(0.60, 0.20, 1.23),
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=1.25,
        camera_distance_validity=True,
        arm_distance=1.38,
        arm_distance_validity=True,
        distance_unit="m",
        target_candidate=False,
        selected_target=True,
        object_status="valid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="TARGET_SELECTED",
        objects=(object_record,),
        selected_target_id="det_001",
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected inconsistent target-selection state to be rejected"
        )


def test_rejects_target_selected_status_when_selected_target_id_mismatches_object():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": True,
            "transformation_validity": True,
            "arm_spatial_validity": True,
            "camera_distance_validity": True,
            "arm_distance_validity": True,
        },
        representative_range=1.25,
        range_unit="m",
        position_camera=(0.10, 0.20, 1.23),
        camera_frame_id="camera",
        position_arm_base=(0.60, 0.20, 1.23),
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=1.25,
        camera_distance_validity=True,
        arm_distance=1.38,
        arm_distance_validity=True,
        distance_unit="m",
        target_candidate=True,
        selected_target=True,
        object_status="valid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="TARGET_SELECTED",
        objects=(object_record,),
        selected_target_id="det_other",
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected mismatched selected_target_id to be rejected"
        )


def test_rejects_no_valid_target_status_when_object_is_selected():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": True,
            "transformation_validity": True,
            "arm_spatial_validity": True,
            "camera_distance_validity": True,
            "arm_distance_validity": True,
        },
        representative_range=1.25,
        range_unit="m",
        position_camera=(0.10, 0.20, 1.23),
        camera_frame_id="camera",
        position_arm_base=(0.60, 0.20, 1.23),
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=1.25,
        camera_distance_validity=True,
        arm_distance=1.38,
        arm_distance_validity=True,
        distance_unit="m",
        target_candidate=True,
        selected_target=True,
        object_status="valid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id="det_001",
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected NO_VALID_TARGET with a selected object to be rejected"
        )


def test_rejects_no_objects_detected_status_when_objects_are_present():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": True,
            "transformation_validity": True,
            "arm_spatial_validity": True,
            "camera_distance_validity": True,
            "arm_distance_validity": True,
        },
        representative_range=1.25,
        range_unit="m",
        position_camera=(0.10, 0.20, 1.23),
        camera_frame_id="camera",
        position_arm_base=(0.60, 0.20, 1.23),
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=1.25,
        camera_distance_validity=True,
        arm_distance=1.38,
        arm_distance_validity=True,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="valid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_OBJECTS_DETECTED",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected NO_OBJECTS_DETECTED with object records to be rejected"
        )


def test_rejects_unknown_processing_status():
    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="UNKNOWN_STATUS",
        objects=(),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected unknown processing_status to be rejected"
        )


def test_rejects_valid_spatial_measurement_with_noncanonical_unit():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": True,
            "transformation_validity": True,
            "arm_spatial_validity": True,
            "camera_distance_validity": True,
            "arm_distance_validity": True,
        },
        representative_range=125.0,
        range_unit="cm",
        position_camera=(10.0, 20.0, 123.0),
        camera_frame_id="camera",
        position_arm_base=(60.0, 20.0, 123.0),
        arm_base_frame_id="arm_base",
        position_unit="cm",
        camera_distance=125.0,
        camera_distance_validity=True,
        arm_distance=138.0,
        arm_distance_validity=True,
        distance_unit="cm",
        target_candidate=True,
        selected_target=True,
        object_status="valid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="TARGET_SELECTED",
        objects=(object_record,),
        selected_target_id="det_001",
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected noncanonical spatial units to be rejected"
        )


def test_rejects_spatial_position_with_missing_coordinate_frame_id():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": True,
            "transformation_validity": True,
            "arm_spatial_validity": True,
            "camera_distance_validity": True,
            "arm_distance_validity": True,
        },
        representative_range=1.25,
        range_unit="m",
        position_camera=(0.10, 0.20, 1.23),
        camera_frame_id="",
        position_arm_base=(0.60, 0.20, 1.23),
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=1.25,
        camera_distance_validity=True,
        arm_distance=1.38,
        arm_distance_validity=True,
        distance_unit="m",
        target_candidate=True,
        selected_target=True,
        object_status="valid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="TARGET_SELECTED",
        objects=(object_record,),
        selected_target_id="det_001",
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected spatial position without frame identity to be rejected"
        )


def test_rejects_missing_top_level_scene_identity():
    output = ControllerOutput(
        scene_id="",
        frame_id="frame_001",
        processing_status="NO_OBJECTS_DETECTED",
        objects=(),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected missing scene_id to be rejected"
        )


def test_rejects_missing_top_level_frame_identity():
    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="",
        processing_status="NO_OBJECTS_DETECTED",
        objects=(),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected missing frame_id to be rejected"
        )


def test_rejects_object_record_with_missing_detection_id():
    object_record = ControllerObjectRecord(
        detection_id="",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": True,
            "transformation_validity": True,
            "arm_spatial_validity": True,
            "camera_distance_validity": True,
            "arm_distance_validity": True,
        },
        representative_range=1.25,
        range_unit="m",
        position_camera=(0.10, 0.20, 1.23),
        camera_frame_id="camera",
        position_arm_base=(0.60, 0.20, 1.23),
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=1.25,
        camera_distance_validity=True,
        arm_distance=1.38,
        arm_distance_validity=True,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="valid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected object record without detection_id to be rejected"
        )


def test_rejects_object_record_with_missing_object_class():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": True,
            "transformation_validity": True,
            "arm_spatial_validity": True,
            "camera_distance_validity": True,
            "arm_distance_validity": True,
        },
        representative_range=None,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected object record without object_class to be rejected"
        )


def test_rejects_nonfinite_detection_confidence():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=float("nan"),
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": False,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
            "arm_distance_validity": False,
        },
        representative_range=None,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected non-finite detection_confidence to be rejected"
        )


def test_rejects_spatial_processing_failure_with_selected_target():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
            "arm_distance_validity": False,
        },
        representative_range=1.25,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=True,
        selected_target=True,
        object_status="spatial_invalid",
        error={"stage": "spatial", "type": "processing_failure"},
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="SPATIAL_PROCESSING_FAILED",
        objects=(object_record,),
        selected_target_id="det_001",
        configuration_ref="config_001",
        errors=({"stage": "spatial", "type": "processing_failure"},),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected processing failure with selected target to be rejected"
        )


def test_rejects_object_record_without_measurement_validity():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity=None,
        representative_range=None,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected missing measurement_validity to be rejected"
        )


def test_rejects_object_record_with_missing_object_status():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": False,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
            "arm_distance_validity": False,
        },
        representative_range=None,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected object record without object_status to be rejected"
        )


def test_rejects_numeric_arm_distance_when_marked_invalid():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="partial",
        occlusion_state="occluded",
        measurement_validity={
            "detection_validity": True,
            "range_validity": False,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
            "arm_distance_validity": False,
        },
        representative_range=None,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=0.0,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error={"stage": "distance", "type": "invalid_measurement"},
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected invalid arm distance with numeric value to be rejected"
        )


def test_rejects_numeric_representative_range_when_marked_invalid():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="partial",
        occlusion_state="occluded",
        measurement_validity={
            "detection_validity": True,
            "range_validity": False,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
            "arm_distance_validity": False,
        },
        representative_range=0.0,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error={"stage": "depth", "type": "invalid_measurement"},
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected invalid representative range with numeric value to be rejected"
        )


def test_rejects_numeric_camera_distance_when_marked_invalid():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="partial",
        occlusion_state="occluded",
        measurement_validity={
            "detection_validity": True,
            "range_validity": False,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
            "arm_distance_validity": False,
        },
        representative_range=None,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=0.0,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error={"stage": "distance", "type": "invalid_measurement"},
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected invalid camera distance with numeric value to be rejected"
        )


def test_rejects_duplicate_detection_ids_in_object_records():
    first = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": False,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
            "arm_distance_validity": False,
        },
        representative_range=None,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error=None,
    )

    second = ControllerObjectRecord(
        detection_id="det_001",
        object_class="bin",
        detection_confidence=0.90,
        visibility_state="visible",
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": False,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
            "arm_distance_validity": False,
        },
        representative_range=None,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(first, second),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected duplicate detection_id values to be rejected"
        )


def test_rejects_measurement_validity_missing_required_field():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="partial",
        occlusion_state="occluded",
        measurement_validity={
            "detection_validity": True,
            "range_validity": False,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
        },
        representative_range=None,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected incomplete measurement_validity to be rejected"
        )


def test_serializes_no_objects_detected_controller_output():
    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_OBJECTS_DETECTED",
        objects=(),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    decoded = json.loads(serialize_controller_output(output))

    assert decoded["scene_id"] == "scene_001"
    assert decoded["frame_id"] == "frame_001"
    assert decoded["processing_status"] == "NO_OBJECTS_DETECTED"
    assert decoded["objects"] == []
    assert decoded["selected_target_id"] is None


def test_rejects_camera_position_when_marked_spatially_invalid():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="partial",
        occlusion_state="occluded",
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
            "arm_distance_validity": False,
        },
        representative_range=1.25,
        range_unit="m",
        position_camera=(0.10, 0.20, 1.23),
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error={"stage": "reconstruction", "type": "invalid_position"},
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected invalid camera position to be unavailable"
        )


def test_rejects_arm_base_position_when_marked_spatially_invalid():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence=0.95,
        visibility_state="partial",
        occlusion_state="occluded",
        measurement_validity={
            "detection_validity": True,
            "range_validity": True,
            "camera_spatial_validity": True,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": True,
            "arm_distance_validity": False,
        },
        representative_range=1.25,
        range_unit="m",
        position_camera=(0.10, 0.20, 1.23),
        camera_frame_id="camera",
        position_arm_base=(0.60, 0.20, 1.23),
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=1.25,
        camera_distance_validity=True,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error={"stage": "transform", "type": "invalid_position"},
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected invalid arm-base position to be unavailable"
        )


def test_rejects_non_numeric_detection_confidence():
    object_record = ControllerObjectRecord(
        detection_id="det_001",
        object_class="package",
        detection_confidence="0.95",
        visibility_state=None,
        occlusion_state=None,
        measurement_validity={
            "detection_validity": True,
            "range_validity": False,
            "camera_spatial_validity": False,
            "transformation_validity": False,
            "arm_spatial_validity": False,
            "camera_distance_validity": False,
            "arm_distance_validity": False,
        },
        representative_range=None,
        range_unit="m",
        position_camera=None,
        camera_frame_id="camera",
        position_arm_base=None,
        arm_base_frame_id="arm_base",
        position_unit="m",
        camera_distance=None,
        camera_distance_validity=False,
        arm_distance=None,
        arm_distance_validity=False,
        distance_unit="m",
        target_candidate=False,
        selected_target=False,
        object_status="spatial_invalid",
        error=None,
    )

    output = ControllerOutput(
        scene_id="scene_001",
        frame_id="frame_001",
        processing_status="NO_VALID_TARGET",
        objects=(object_record,),
        selected_target_id=None,
        configuration_ref="config_001",
        errors=(),
    )

    try:
        serialize_controller_output(output)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Expected non-numeric detection confidence to be rejected"
        )
