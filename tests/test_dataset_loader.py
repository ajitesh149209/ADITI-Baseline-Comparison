from baseline.dataset_loader import (
    load_scenario,
    get_available_scenarios
)


EXPECTED_SCENARIOS = {
    "obstacle",
    "navigation",
    "object_identification",
    "text_reading",
    "general_assistance",
    "irrelevant_noise",
    "missing_gps",
    "conflict"
}


def test_available_scenarios():

    scenarios = set(
        get_available_scenarios()
    )

    assert scenarios == EXPECTED_SCENARIOS


def test_load_obstacle():

    scenario = load_scenario(
        "obstacle"
    )

    assert scenario["benchmark_id"] == "BENCH-001"
    assert scenario["scenario"] == "obstacle"
    assert scenario["objective"] == "obstacle_awareness"

    assert "camera" in scenario["inputs"]
    assert "imu" in scenario["inputs"]
    assert "gps" in scenario["inputs"]
    assert "audio" in scenario["inputs"]


def test_irrelevant_noise_ground_truth():

    scenario = load_scenario(
        "irrelevant_noise"
    )

    assert (
        scenario["expected"]["feedback_required"]
        is False
    )

    assert (
        scenario["expected"]["relevant_object"]
        is None
    )