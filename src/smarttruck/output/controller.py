from dataclasses import asdict, dataclass
import json


ALLOWED_PROCESSING_STATUSES = {
    "TARGET_SELECTED",
    "NO_VALID_TARGET",
    "NO_OBJECTS_DETECTED",
    "INPUT_VALIDATION_FAILED",
    "SPATIAL_PROCESSING_FAILED",
    "SCHEMA_VALIDATION_FAILED",
}

REQUIRED_MEASUREMENT_VALIDITY_FIELDS = {
    "detection_validity",
    "range_validity",
    "camera_spatial_validity",
    "transformation_validity",
    "arm_spatial_validity",
    "camera_distance_validity",
    "arm_distance_validity",
}


@dataclass(frozen=True)
class ControllerObjectRecord:
    detection_id: str
    object_class: str
    detection_confidence: float
    visibility_state: str | None
    occlusion_state: str | None
    measurement_validity: dict[str, bool]
    representative_range: float | None
    range_unit: str
    position_camera: tuple[float, float, float] | None
    camera_frame_id: str
    position_arm_base: tuple[float, float, float] | None
    arm_base_frame_id: str
    position_unit: str
    camera_distance: float | None
    camera_distance_validity: bool
    arm_distance: float | None
    arm_distance_validity: bool
    distance_unit: str
    target_candidate: bool
    selected_target: bool
    object_status: str
    error: dict | None


@dataclass(frozen=True)
class ControllerOutput:
    scene_id: str
    frame_id: str
    processing_status: str
    objects: tuple[ControllerObjectRecord, ...]
    selected_target_id: str | None
    configuration_ref: str | None
    errors: tuple[dict, ...]


def serialize_controller_output(output):
    if not output.scene_id:
        raise ValueError("Controller output requires scene_id")

    if not output.frame_id:
        raise ValueError("Controller output requires frame_id")

    if output.processing_status not in ALLOWED_PROCESSING_STATUSES:
        raise ValueError("Unsupported processing_status")

    selected_objects = []
    seen_detection_ids = set()

    for object_record in output.objects:
        if not object_record.detection_id:
            raise ValueError(
                "Controller object record requires detection_id"
            )

        if object_record.detection_id in seen_detection_ids:
            raise ValueError(
                "Controller object detection_id values must be unique"
            )

        seen_detection_ids.add(object_record.detection_id)

        if not object_record.object_class:
            raise ValueError(
                "Controller object record requires object_class"
            )

        if (
            isinstance(object_record.detection_confidence, bool)
            or not isinstance(
                object_record.detection_confidence,
                (int, float),
            )
        ):
            raise ValueError(
                "detection_confidence must be numeric"
            )

        if not isinstance(object_record.measurement_validity, dict):
            raise ValueError(
                "Controller object record requires measurement_validity"
            )

        if not REQUIRED_MEASUREMENT_VALIDITY_FIELDS.issubset(
            object_record.measurement_validity
        ):
            raise ValueError(
                "measurement_validity is missing required fields"
            )

        if not object_record.object_status:
            raise ValueError(
                "Controller object record requires object_status"
            )

        if (
            object_record.representative_range is not None
            and object_record.range_unit != "m"
        ):
            raise ValueError(
                "Representative range must use canonical unit m"
            )

        if (
            object_record.measurement_validity.get("range_validity") is False
            and object_record.representative_range is not None
        ):
            raise ValueError(
                "Invalid representative range must be unavailable"
            )

        if (
            (
                object_record.position_camera is not None
                or object_record.position_arm_base is not None
            )
            and object_record.position_unit != "m"
        ):
            raise ValueError(
                "Spatial positions must use canonical unit m"
            )

        if (
            object_record.measurement_validity.get(
                "camera_spatial_validity"
            ) is False
            and object_record.position_camera is not None
        ):
            raise ValueError(
                "Invalid camera position must be unavailable"
            )

        if (
            object_record.position_camera is not None
            and not object_record.camera_frame_id
        ):
            raise ValueError(
                "Camera position requires camera_frame_id"
            )

        if (
            object_record.measurement_validity.get(
                "arm_spatial_validity"
            ) is False
            and object_record.position_arm_base is not None
        ):
            raise ValueError(
                "Invalid arm-base position must be unavailable"
            )

        if (
            object_record.position_arm_base is not None
            and not object_record.arm_base_frame_id
        ):
            raise ValueError(
                "Arm-base position requires arm_base_frame_id"
            )

        if (
            (
                object_record.camera_distance is not None
                or object_record.arm_distance is not None
            )
            and object_record.distance_unit != "m"
        ):
            raise ValueError(
                "Spatial distances must use canonical unit m"
            )

        if (
            object_record.camera_distance_validity is False
            and object_record.camera_distance is not None
        ):
            raise ValueError(
                "Invalid camera distance must be unavailable"
            )

        if (
            object_record.arm_distance_validity is False
            and object_record.arm_distance is not None
        ):
            raise ValueError(
                "Invalid arm distance must be unavailable"
            )

        if object_record.selected_target and not object_record.target_candidate:
            raise ValueError(
                "Selected target must also be a valid target candidate"
            )

        if object_record.selected_target:
            selected_objects.append(object_record)

    if output.processing_status == "TARGET_SELECTED":
        if (
            len(selected_objects) != 1
            or output.selected_target_id
            != selected_objects[0].detection_id
        ):
            raise ValueError(
                "TARGET_SELECTED requires exactly one matching selected target"
            )

    if output.processing_status == "NO_VALID_TARGET":
        if selected_objects or output.selected_target_id is not None:
            raise ValueError(
                "NO_VALID_TARGET requires no selected target"
            )

    if output.processing_status == "NO_OBJECTS_DETECTED":
        if output.objects or output.selected_target_id is not None:
            raise ValueError(
                "NO_OBJECTS_DETECTED requires an empty object list"
            )

    if output.processing_status == "SPATIAL_PROCESSING_FAILED":
        if selected_objects or output.selected_target_id is not None:
            raise ValueError(
                "SPATIAL_PROCESSING_FAILED requires no selected target"
            )

    return json.dumps(
        asdict(output),
        allow_nan=False,
    )
