from dataclasses import dataclass
from math import dist, isfinite
from numbers import Real


def _is_finite_real(value):
    return isinstance(value, Real) and not isinstance(value, bool) and isfinite(value)


def _is_valid_vector3(vector):
    return (
        isinstance(vector, (tuple, list))
        and len(vector) == 3
        and all(_is_finite_real(value) for value in vector)
    )


@dataclass(frozen=True)
class SpatialReference:
    reference_id: str
    frame_id: str
    position: tuple[float, float, float]
    position_unit: str
    reference_validity: bool


@dataclass(frozen=True)
class SpatialDistanceResult:
    scene_id: str
    frame_id: str
    detection_id: str
    camera_distance: float | None
    camera_distance_validity: bool
    arm_distance: float | None
    arm_distance_validity: bool
    distance_unit: str
    camera_reference_id: str | None
    arm_reference_id: str | None
    distance_status: str


def calculate_spatial_distances(
    *,
    scene_id,
    frame_id,
    detection_id,
    position_camera,
    camera_spatial_validity,
    camera_frame_id,
    position_arm_base,
    arm_spatial_validity,
    arm_base_frame_id,
    position_unit,
    camera_reference,
    arm_reference,
):
    identity_valid = bool(scene_id and frame_id and detection_id)

    if (
        identity_valid
        and camera_spatial_validity is True
        and _is_valid_vector3(position_camera)
        and isinstance(camera_reference, SpatialReference)
        and camera_reference.reference_validity
        and camera_reference.reference_id
        and _is_valid_vector3(camera_reference.position)
        and camera_frame_id
        and camera_reference.frame_id == camera_frame_id
        and position_unit == "m"
        and camera_reference.position_unit == position_unit
    ):
        camera_distance = dist(camera_reference.position, position_camera)
        camera_distance_validity = True
    else:
        camera_distance = None
        camera_distance_validity = False

    if (
        identity_valid
        and arm_spatial_validity is True
        and _is_valid_vector3(position_arm_base)
        and isinstance(arm_reference, SpatialReference)
        and arm_reference.reference_validity
        and arm_reference.reference_id
        and _is_valid_vector3(arm_reference.position)
        and arm_base_frame_id
        and arm_reference.frame_id == arm_base_frame_id
        and position_unit == "m"
        and arm_reference.position_unit == position_unit
    ):
        arm_distance = dist(arm_reference.position, position_arm_base)
        arm_distance_validity = True
    else:
        arm_distance = None
        arm_distance_validity = False

    if camera_distance_validity and arm_distance_validity:
        distance_status = "valid"
    elif camera_distance_validity or arm_distance_validity:
        distance_status = "partial"
    else:
        distance_status = "invalid"

    return SpatialDistanceResult(
        scene_id=scene_id,
        frame_id=frame_id,
        detection_id=detection_id,
        camera_distance=camera_distance,
        camera_distance_validity=camera_distance_validity,
        arm_distance=arm_distance,
        arm_distance_validity=arm_distance_validity,
        distance_unit=position_unit,
        camera_reference_id=(
            camera_reference.reference_id
            if isinstance(camera_reference, SpatialReference)
            else None
        ),
        arm_reference_id=(
            arm_reference.reference_id
            if isinstance(arm_reference, SpatialReference)
            else None
        ),
        distance_status=distance_status,
    )
