from smarttruck.depth.association import associate_depth


def test_selects_median_range_observed_pixel_from_instance_mask():
    range_image_m = [
        [1.0, 4.0, 9.0],
        [2.0, 3.0, 8.0],
    ]
    instance_mask = [
        [False, True, False],
        [True, True, False],
    ]

    result = associate_depth(
        range_image_m=range_image_m,
        instance_mask=instance_mask,
        measurement_semantics="euclidean_range",
    )

    assert result.representative_range == 3.0
    assert result.representative_pixel == (1, 1)


def test_rejects_invalid_mask_associated_range_samples():
    range_image_m = [
        [0.0, 2.0, float("inf")],
        [float("nan"), 4.0, -1.0],
        [6.0, 9.0, 8.0],
    ]
    instance_mask = [
        [True, True, True],
        [True, True, True],
        [True, False, False],
    ]

    result = associate_depth(
        range_image_m=range_image_m,
        instance_mask=instance_mask,
        measurement_semantics="euclidean_range",
    )

    assert result.representative_range == 4.0
    assert result.representative_pixel == (1, 1)


def test_rejects_range_samples_outside_configured_limits():
    range_image_m = [
        [0.5, 2.0, 7.0],
        [3.0, 4.0, 8.0],
    ]
    instance_mask = [
        [True, True, True],
        [True, True, False],
    ]

    result = associate_depth(
        range_image_m=range_image_m,
        instance_mask=instance_mask,
        measurement_semantics="euclidean_range",
        min_range_m=1.0,
        max_range_m=5.0,
    )

    assert result.representative_range == 3.0
    assert result.representative_pixel == (0, 1)


def test_reports_invalid_range_when_no_valid_samples_remain():
    range_image_m = [
        [0.0, float("nan")],
        [float("inf"), -1.0],
    ]
    instance_mask = [
        [True, True],
        [True, True],
    ]

    result = associate_depth(
        range_image_m=range_image_m,
        instance_mask=instance_mask,
        measurement_semantics="euclidean_range",
    )

    assert result.range_validity is False
    assert result.representative_range is None
    assert result.representative_pixel is None


def test_reports_normalized_range_unit():
    range_image_m = [
        [2.0, 3.0],
        [4.0, 5.0],
    ]
    instance_mask = [
        [True, True],
        [True, False],
    ]

    result = associate_depth(
        range_image_m=range_image_m,
        instance_mask=instance_mask,
        measurement_semantics="euclidean_range",
    )

    assert result.depth_unit == "m"


def test_reports_valid_depth_coverage_proportion():
    range_image_m = [
        [2.0, 0.0, 4.0],
        [float("nan"), 6.0, 8.0],
    ]
    instance_mask = [
        [True, True, False],
        [True, True, False],
    ]

    result = associate_depth(
        range_image_m=range_image_m,
        instance_mask=instance_mask,
        measurement_semantics="euclidean_range",
    )

    assert result.depth_coverage == 0.5


def test_reports_normalized_euclidean_range_semantics():
    range_image_m = [
        [2.0, 3.0],
        [4.0, 5.0],
    ]
    instance_mask = [
        [True, True],
        [False, False],
    ]

    result = associate_depth(
        range_image_m=range_image_m,
        instance_mask=instance_mask,
        measurement_semantics="euclidean_range",
    )

    assert result.measurement_semantics == "euclidean_range"


def test_rejects_unsupported_measurement_semantics():
    range_image_m = [
        [2.0, 3.0],
        [4.0, 5.0],
    ]
    instance_mask = [
        [True, True],
        [False, False],
    ]

    result = associate_depth(
        range_image_m=range_image_m,
        instance_mask=instance_mask,
        measurement_semantics="axial_depth",
    )

    assert result.range_validity is False
    assert result.representative_range is None
    assert result.representative_pixel is None


def test_requires_explicit_measurement_semantics():
    try:
        associate_depth(
            range_image_m=[[2.0]],
            instance_mask=[[True]],
        )
    except TypeError:
        return

    raise AssertionError("measurement_semantics must be supplied explicitly")


def test_breaks_median_distance_tie_by_smaller_range():
    range_image_m = [
        [2.0, 4.0],
    ]
    instance_mask = [
        [True, True],
    ]

    result = associate_depth(
        range_image_m=range_image_m,
        instance_mask=instance_mask,
        measurement_semantics="euclidean_range",
    )

    assert result.representative_range == 2.0
    assert result.representative_pixel == (0, 0)


def test_breaks_equal_range_tie_by_smaller_row_coordinate():
    range_image_m = [
        [3.0, 9.0],
        [3.0, 9.0],
    ]
    instance_mask = [
        [True, False],
        [True, False],
    ]

    result = associate_depth(
        range_image_m=range_image_m,
        instance_mask=instance_mask,
        measurement_semantics="euclidean_range",
    )

    assert result.representative_range == 3.0
    assert result.representative_pixel == (0, 0)


def test_breaks_equal_range_and_row_tie_by_smaller_column_coordinate():
    range_image_m = [
        [3.0, 3.0],
    ]
    instance_mask = [
        [True, True],
    ]

    result = associate_depth(
        range_image_m=range_image_m,
        instance_mask=instance_mask,
        measurement_semantics="euclidean_range",
    )

    assert result.representative_range == 3.0
    assert result.representative_pixel == (0, 0)
