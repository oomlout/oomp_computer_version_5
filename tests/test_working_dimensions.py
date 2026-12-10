from working_dimensions import dimension, housing_dimension, inches


def test_exact_decimals_and_common_fractions():
    assert inches(243.84) == "9.6"
    assert inches(25.4) == "1"
    assert inches(34.29) == "1.35"
    assert inches(1.5875) == "1/16"
    assert inches(28.575) == "1 1/8"


def test_metric_fan_and_rounded_board_drill_keep_their_nominal_size():
    assert dimension(25, " mm") == "25 mm"
    assert dimension(3.96, " mm") == "3.96 mm"


def test_published_inches_keep_source_precision_and_identify_rounding():
    envelope = {
        "width_mm": 101,
        "depth_mm": 25.4,
        "height_mm": 25,
        "source_inches": {
            "width": "4.0",
            "depth": "1.0",
        },
    }
    assert housing_dimension(envelope, "width") == "101 mm (≈4.0 in)"
    assert housing_dimension(envelope, "depth") == "25.4 mm (1.0 in)"
    assert housing_dimension(envelope, "height") == "25 mm"
