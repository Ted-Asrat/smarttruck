from dataclasses import dataclass
from math import isfinite, sqrt
from numbers import Real


def _is_finite_real(value):
    return isinstance(value, Real) and not isinstance(value, bool) and isfinite(value)


def _is_positive_int(value):
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


@dataclass(frozen=True)
class CameraPositionResult:
    scene_id: str | None
    frame_id: str | None
    detection_id: str | None
    representative_range: float | None
    position_camera: tuple[float, float, float] | None
    camera_frame_id: str
    position_unit: str
    spatial_validity: bool
    reconstruction_status: str
    camera_intrinsics_ref: str


def reconstruct_camera_position(
    *,
    scene_id,
    frame_id,
    detection_id,
    representative_pixel,
    representative_range,
    range_validity,
    range_unit,
    measurement_semantics,
    fx,
    fy,
    cx,
    cy,
    image_width,
    image_height,
    camera_frame_id,
    camera_intrinsics_ref,
):
    if (
        not range_validity
        or measurement_semantics != "euclidean_range"
        or not _is_finite_real(fx)
        or not _is_finite_real(fy)
        or not _is_finite_real(cx)
        or not _is_finite_real(cy)
        or not scene_id
        or not frame_id
        or not detection_id
        or not camera_frame_id
        or not camera_intrinsics_ref
        or representative_pixel is None
        or not _is_positive_int(image_width)
        or not _is_positive_int(image_height)
        or range_unit != "m"
        or not _is_finite_real(representative_range)
        or representative_range <= 0
        or fx <= 0
        or fy <= 0
    ):
        return CameraPositionResult(
            scene_id=scene_id,
            frame_id=frame_id,
            detection_id=detection_id,
            representative_range=representative_range,
            position_camera=None,
            camera_frame_id=camera_frame_id,
            position_unit=range_unit,
            spatial_validity=False,
            reconstruction_status="invalid",
            camera_intrinsics_ref=camera_intrinsics_ref,
        )

    if (
        not isinstance(representative_pixel, (tuple, list))
        or len(representative_pixel) != 2
        or not _is_finite_real(representative_pixel[0])
        or not _is_finite_real(representative_pixel[1])
    ):
        return CameraPositionResult(
            scene_id=scene_id,
            frame_id=frame_id,
            detection_id=detection_id,
            representative_range=representative_range,
            position_camera=None,
            camera_frame_id=camera_frame_id,
            position_unit=range_unit,
            spatial_validity=False,
            reconstruction_status="invalid",
            camera_intrinsics_ref=camera_intrinsics_ref,
        )

    u, v = representative_pixel

    if (
        image_width is not None
        and image_height is not None
        and not (0 <= u < image_width and 0 <= v < image_height)
    ):
        return CameraPositionResult(
            scene_id=scene_id,
            frame_id=frame_id,
            detection_id=detection_id,
            representative_range=representative_range,
            position_camera=None,
            camera_frame_id=camera_frame_id,
            position_unit=range_unit,
            spatial_validity=False,
            reconstruction_status="invalid",
            camera_intrinsics_ref=camera_intrinsics_ref,
        )

    ray_x = (u - cx) / fx
    ray_y = (v - cy) / fy
    ray_z = 1.0

    ray_norm = sqrt(
        ray_x * ray_x
        + ray_y * ray_y
        + ray_z * ray_z
    )

    position_camera = (
        representative_range * ray_x / ray_norm,
        representative_range * ray_y / ray_norm,
        representative_range * ray_z / ray_norm,
    )

    return CameraPositionResult(
        scene_id=scene_id,
        frame_id=frame_id,
        detection_id=detection_id,
        representative_range=representative_range,
        position_camera=position_camera,
        camera_frame_id=camera_frame_id,
        position_unit=range_unit,
        spatial_validity=True,
        reconstruction_status="valid",
        camera_intrinsics_ref=camera_intrinsics_ref,
    )
