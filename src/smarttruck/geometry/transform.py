from dataclasses import dataclass
from math import isclose, isfinite
from numbers import Real


ROTATION_TOLERANCE = 1e-6


def _is_finite_real(value):
    return isinstance(value, Real) and not isinstance(value, bool) and isfinite(value)


def _is_valid_vector3(vector):
    return (
        isinstance(vector, (tuple, list))
        and len(vector) == 3
        and all(_is_finite_real(value) for value in vector)
    )


def _is_valid_rotation(rotation):
    if (
        not isinstance(rotation, (tuple, list))
        or len(rotation) != 3
        or any(
            not isinstance(row, (tuple, list)) or len(row) != 3
            for row in rotation
        )
        or any(
            not _is_finite_real(value)
            for row in rotation
            for value in row
        )
    ):
        return False

    for i in range(3):
        for j in range(3):
            dot = sum(rotation[k][i] * rotation[k][j] for k in range(3))
            expected = 1.0 if i == j else 0.0

            if not isclose(
                dot,
                expected,
                abs_tol=ROTATION_TOLERANCE,
                rel_tol=0.0,
            ):
                return False

    determinant = (
        rotation[0][0]
        * (
            rotation[1][1] * rotation[2][2]
            - rotation[1][2] * rotation[2][1]
        )
        - rotation[0][1]
        * (
            rotation[1][0] * rotation[2][2]
            - rotation[1][2] * rotation[2][0]
        )
        + rotation[0][2]
        * (
            rotation[1][0] * rotation[2][1]
            - rotation[1][1] * rotation[2][0]
        )
    )

    return isclose(
        determinant,
        1.0,
        abs_tol=ROTATION_TOLERANCE,
        rel_tol=0.0,
    )


@dataclass(frozen=True)
class RigidTransform:
    transform_id: str
    source_frame_id: str
    destination_frame_id: str
    rotation: tuple[
        tuple[float, float, float],
        tuple[float, float, float],
        tuple[float, float, float],
    ]
    translation: tuple[float, float, float]
    translation_unit: str
    transformation_validity: bool
    configuration_ref: str


@dataclass(frozen=True)
class ArmBasePositionResult:
    scene_id: str
    frame_id: str
    detection_id: str
    position_camera: tuple[float, float, float] | None
    position_arm_base: tuple[float, float, float] | None
    arm_base_frame_id: str
    position_unit: str
    transform_id: str | None
    source_frame_id: str | None
    destination_frame_id: str | None
    configuration_ref: str | None
    transformation_validity: bool
    transformation_status: str


def transform_camera_to_arm_base(
    *,
    scene_id,
    frame_id,
    detection_id,
    position_camera,
    camera_spatial_validity,
    position_unit,
    camera_frame_id,
    arm_base_frame_id,
    transform,
):
    if transform is None:
        return ArmBasePositionResult(
            scene_id=scene_id,
            frame_id=frame_id,
            detection_id=detection_id,
            position_camera=position_camera,
            position_arm_base=None,
            arm_base_frame_id=arm_base_frame_id,
            position_unit=position_unit,
            transform_id=None,
            source_frame_id=None,
            destination_frame_id=None,
            configuration_ref=None,
            transformation_validity=False,
            transformation_status="invalid",
        )

    if (
        not scene_id
        or not frame_id
        or not detection_id
        or not camera_spatial_validity
        or not _is_valid_vector3(position_camera)
        or not transform.transform_id
        or not transform.configuration_ref
        or not transform.transformation_validity
        or not camera_frame_id
        or not transform.source_frame_id
        or transform.source_frame_id != camera_frame_id
        or not arm_base_frame_id
        or not transform.destination_frame_id
        or transform.destination_frame_id != arm_base_frame_id
        or position_unit != "m"
        or transform.translation_unit != "m"
        or transform.translation_unit != position_unit
        or not _is_valid_rotation(transform.rotation)
        or not _is_valid_vector3(transform.translation)
    ):
        return ArmBasePositionResult(
            scene_id=scene_id,
            frame_id=frame_id,
            detection_id=detection_id,
            position_camera=position_camera,
            position_arm_base=None,
            arm_base_frame_id=arm_base_frame_id,
            position_unit=position_unit,
            transform_id=transform.transform_id,
            source_frame_id=transform.source_frame_id,
            destination_frame_id=transform.destination_frame_id,
            configuration_ref=transform.configuration_ref,
            transformation_validity=False,
            transformation_status="invalid",
        )

    x_c, y_c, z_c = position_camera

    rotation = transform.rotation
    translation = transform.translation

    position_arm_base = (
        rotation[0][0] * x_c
        + rotation[0][1] * y_c
        + rotation[0][2] * z_c
        + translation[0],
        rotation[1][0] * x_c
        + rotation[1][1] * y_c
        + rotation[1][2] * z_c
        + translation[1],
        rotation[2][0] * x_c
        + rotation[2][1] * y_c
        + rotation[2][2] * z_c
        + translation[2],
    )

    return ArmBasePositionResult(
        scene_id=scene_id,
        frame_id=frame_id,
        detection_id=detection_id,
        position_camera=position_camera,
        position_arm_base=position_arm_base,
        arm_base_frame_id=arm_base_frame_id,
        position_unit=position_unit,
        transform_id=transform.transform_id,
        source_frame_id=transform.source_frame_id,
        destination_frame_id=transform.destination_frame_id,
        configuration_ref=transform.configuration_ref,
        transformation_validity=True,
        transformation_status="valid",
    )
