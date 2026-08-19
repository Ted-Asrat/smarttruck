from dataclasses import dataclass
from math import isfinite
from numbers import Real
from statistics import median


@dataclass(frozen=True)
class DepthAssociationResult:
    representative_range: float | None
    representative_pixel: tuple[int, int] | None
    range_validity: bool
    depth_unit: str
    depth_coverage: float
    measurement_semantics: str


def associate_depth(
    *,
    range_image_m,
    instance_mask,
    min_range_m=None,
    max_range_m=None,
    measurement_semantics,
):
    if measurement_semantics != "euclidean_range":
        return DepthAssociationResult(
            representative_range=None,
            representative_pixel=None,
            range_validity=False,
            depth_unit="m",
            depth_coverage=0.0,
            measurement_semantics=measurement_semantics,
        )

    candidates = []
    mask_sample_count = 0

    for v, row in enumerate(range_image_m):
        for u, range_value in enumerate(row):
            if not instance_mask[v][u]:
                continue

            mask_sample_count += 1

            if (
                isinstance(range_value, bool)
                or not isinstance(range_value, Real)
                or not isfinite(range_value)
                or range_value <= 0
            ):
                continue

            if min_range_m is not None and range_value < min_range_m:
                continue

            if max_range_m is not None and range_value > max_range_m:
                continue

            candidates.append((range_value, u, v))

    depth_coverage = (
        len(candidates) / mask_sample_count
        if mask_sample_count > 0
        else 0.0
    )

    if not candidates:
        return DepthAssociationResult(
            representative_range=None,
            representative_pixel=None,
            range_validity=False,
            depth_unit="m",
            depth_coverage=depth_coverage,
            measurement_semantics=measurement_semantics,
        )

    median_range = median(range_value for range_value, _, _ in candidates)

    selected_range, selected_u, selected_v = min(
        candidates,
        key=lambda candidate: (
            abs(candidate[0] - median_range),
            candidate[0],
            candidate[2],
            candidate[1],
        ),
    )

    return DepthAssociationResult(
        representative_range=selected_range,
        representative_pixel=(selected_u, selected_v),
        range_validity=True,
        depth_unit="m",
        depth_coverage=depth_coverage,
        measurement_semantics=measurement_semantics,
    )
