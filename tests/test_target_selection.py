from smarttruck.selection.target import (
    TargetSelectionInput,
    select_target,
)


def test_selects_single_perception_valid_candidate():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id == "det_001"
    assert result.selection_status == "TARGET_SELECTED"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_below_minimum_confidence():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.75,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_with_invalid_detection_state():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=False,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_when_visibility_is_insufficient():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=False,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_with_invalid_representative_range():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=False,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_with_invalid_camera_spatial_data():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=False,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_with_invalid_arm_spatial_data():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=False,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_with_invalid_arm_distance():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=False,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_when_arm_distance_is_missing():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=None,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_with_noncanonical_distance_unit():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="cm",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_with_missing_detection_identifier():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_with_missing_scene_identifier():
    candidate = TargetSelectionInput(
        scene_id="",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_with_missing_frame_identifier():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_with_nonfinite_detection_confidence():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=float("nan"),
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_reports_no_valid_target_when_candidate_list_is_empty():
    result = select_target(
        candidates=[],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_selects_nearest_valid_candidate_by_arm_distance():
    farther = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_far",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=2.00,
        arm_distance_validity=True,
        distance_unit="m",
    )
    nearer = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_near",
        detection_validity=True,
        detection_confidence=0.90,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.00,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[farther, nearer],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id == "det_near"
    assert result.selection_status == "TARGET_SELECTED"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_breaks_equal_arm_distance_tie_by_higher_confidence():
    lower_confidence = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_low",
        detection_validity=True,
        detection_confidence=0.90,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.00,
        arm_distance_validity=True,
        distance_unit="m",
    )
    higher_confidence = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_high",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.00,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[lower_confidence, higher_confidence],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id == "det_high"
    assert result.selection_status == "TARGET_SELECTED"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_breaks_full_tie_by_lexicographically_smaller_detection_id():
    later_id = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_020",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.00,
        arm_distance_validity=True,
        distance_unit="m",
    )
    earlier_id = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_010",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.00,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[later_id, earlier_id],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id == "det_010"
    assert result.selection_status == "TARGET_SELECTED"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_selection_is_independent_of_candidate_input_order():
    candidate_a = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_020",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.00,
        arm_distance_validity=True,
        distance_unit="m",
    )
    candidate_b = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_010",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.00,
        arm_distance_validity=True,
        distance_unit="m",
    )

    forward_result = select_target(
        candidates=[candidate_a, candidate_b],
        minimum_confidence=0.80,
    )
    reversed_result = select_target(
        candidates=[candidate_b, candidate_a],
        minimum_confidence=0.80,
    )

    assert forward_result.selected_detection_id == "det_010"
    assert reversed_result.selected_detection_id == "det_010"


def test_excludes_invalid_nearer_candidate_before_ranking():
    invalid_nearer = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_invalid_near",
        detection_validity=False,
        detection_confidence=0.99,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=0.50,
        arm_distance_validity=True,
        distance_unit="m",
    )
    valid_farther = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_valid_far",
        detection_validity=True,
        detection_confidence=0.90,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.50,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[invalid_nearer, valid_farther],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id == "det_valid_far"
    assert result.selection_status == "TARGET_SELECTED"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_accepts_candidate_at_exact_minimum_confidence():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.80,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id == "det_001"
    assert result.selection_status == "TARGET_SELECTED"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_rejects_candidate_with_negative_arm_distance():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=-0.50,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=0.80,
    )

    assert result.selected_detection_id is None
    assert result.selection_status == "NO_VALID_TARGET"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_reports_perception_valid_candidate_detection_ids():
    valid_nearer = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_valid_near",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.00,
        arm_distance_validity=True,
        distance_unit="m",
    )
    valid_farther = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_valid_far",
        detection_validity=True,
        detection_confidence=0.90,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.50,
        arm_distance_validity=True,
        distance_unit="m",
    )
    invalid = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_invalid",
        detection_validity=False,
        detection_confidence=0.99,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=0.50,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[valid_farther, invalid, valid_nearer],
        minimum_confidence=0.80,
    )

    assert result.candidate_detection_ids == (
        "det_valid_near",
        "det_valid_far",
    )


def test_reports_selection_invalid_for_nonfinite_minimum_confidence():
    candidate = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_001",
        detection_validity=True,
        detection_confidence=0.95,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.25,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[candidate],
        minimum_confidence=float("nan"),
    )

    assert result.candidate_detection_ids == ()
    assert result.selected_detection_id is None
    assert result.selection_status == "SELECTION_INVALID"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"


def test_excludes_malformed_detection_id_without_invalidating_other_candidates():
    malformed = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id=123,
        detection_validity=True,
        detection_confidence=0.99,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=0.50,
        arm_distance_validity=True,
        distance_unit="m",
    )
    valid = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_valid",
        detection_validity=True,
        detection_confidence=0.90,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.50,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[malformed, valid],
        minimum_confidence=0.80,
    )

    assert result.candidate_detection_ids == ("det_valid",)
    assert result.selected_detection_id == "det_valid"
    assert result.selection_status == "TARGET_SELECTED"


def test_excludes_malformed_candidate_record_without_invalidating_other_candidates():
    malformed = object()

    valid = TargetSelectionInput(
        scene_id="scene_001",
        frame_id="frame_001",
        detection_id="det_valid",
        detection_validity=True,
        detection_confidence=0.90,
        visibility_sufficient=True,
        representative_range_validity=True,
        camera_spatial_validity=True,
        arm_spatial_validity=True,
        arm_distance=1.50,
        arm_distance_validity=True,
        distance_unit="m",
    )

    result = select_target(
        candidates=[malformed, valid],
        minimum_confidence=0.80,
    )

    assert result.candidate_detection_ids == ("det_valid",)
    assert result.selected_detection_id == "det_valid"
    assert result.selection_status == "TARGET_SELECTED"


def test_reports_selection_invalid_for_malformed_candidate_collection():
    result = select_target(
        candidates=None,
        minimum_confidence=0.80,
    )

    assert result.candidate_detection_ids == ()
    assert result.selected_detection_id is None
    assert result.selection_status == "SELECTION_INVALID"
    assert result.selection_rule_ref == "nearest_arm_distance_v1"
