from dataclasses import dataclass
from math import isfinite
from numbers import Real


SELECTION_RULE_REF = "nearest_arm_distance_v1"


def _is_finite_real(value):
    return (
        isinstance(value, Real)
        and not isinstance(value, bool)
        and isfinite(value)
    )


@dataclass(frozen=True)
class TargetSelectionInput:
    scene_id: str
    frame_id: str
    detection_id: str
    detection_validity: bool
    detection_confidence: float
    visibility_sufficient: bool
    representative_range_validity: bool
    camera_spatial_validity: bool
    arm_spatial_validity: bool
    arm_distance: float | None
    arm_distance_validity: bool
    distance_unit: str


@dataclass(frozen=True)
class TargetSelectionResult:
    candidate_detection_ids: tuple[str, ...]
    selected_detection_id: str | None
    selection_status: str
    selection_rule_ref: str


def select_target(*, candidates, minimum_confidence):
    if not _is_finite_real(minimum_confidence):
        return TargetSelectionResult(
            candidate_detection_ids=(),
            selected_detection_id=None,
            selection_status="SELECTION_INVALID",
            selection_rule_ref=SELECTION_RULE_REF,
        )

    try:
        candidate_iterator = iter(candidates)
    except TypeError:
        return TargetSelectionResult(
            candidate_detection_ids=(),
            selected_detection_id=None,
            selection_status="SELECTION_INVALID",
            selection_rule_ref=SELECTION_RULE_REF,
        )

    eligible_candidates = []

    for candidate in candidate_iterator:
        if not isinstance(candidate, TargetSelectionInput):
            continue

        if (
            not isinstance(candidate.scene_id, str)
            or not candidate.scene_id
            or not isinstance(candidate.frame_id, str)
            or not candidate.frame_id
            or not isinstance(candidate.detection_id, str)
            or not candidate.detection_id
            or candidate.detection_validity is not True
            or candidate.visibility_sufficient is not True
            or candidate.representative_range_validity is not True
            or candidate.camera_spatial_validity is not True
            or candidate.arm_spatial_validity is not True
            or candidate.arm_distance_validity is not True
            or not _is_finite_real(candidate.arm_distance)
            or candidate.arm_distance < 0.0
            or candidate.distance_unit != "m"
            or not _is_finite_real(candidate.detection_confidence)
            or candidate.detection_confidence < minimum_confidence
        ):
            continue

        eligible_candidates.append(candidate)

    if not eligible_candidates:
        return TargetSelectionResult(
            candidate_detection_ids=(),
            selected_detection_id=None,
            selection_status="NO_VALID_TARGET",
            selection_rule_ref=SELECTION_RULE_REF,
        )

    ranked_candidates = sorted(
        eligible_candidates,
        key=lambda candidate: (
            candidate.arm_distance,
            -candidate.detection_confidence,
            candidate.detection_id,
        ),
    )
    selected = ranked_candidates[0]

    return TargetSelectionResult(
        candidate_detection_ids=tuple(
            candidate.detection_id for candidate in ranked_candidates
        ),
        selected_detection_id=selected.detection_id,
        selection_status="TARGET_SELECTED",
        selection_rule_ref=SELECTION_RULE_REF,
    )
