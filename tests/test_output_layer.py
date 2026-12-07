from baseline.dataset_loader import (
    load_scenario
)

from baseline.baseline_pipeline import (
    BaselinePipeline
)


def test_obstacle_generates_audio():

    scenario = load_scenario(
        "obstacle"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    output = result["output"]

    assert (
        output["audio_count"]
        >= 1
    )

    assert (
        output["output_count"]
        >= 1
    )


def test_text_reading_generates_audio():

    scenario = load_scenario(
        "text_reading"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    messages = [
        item["message"]
        for item
        in result["output"]["audio"]
    ]

    assert any(
        "EXIT" in message
        for message in messages
    )


def test_motion_generates_visual_output():

    scenario = load_scenario(
        "navigation"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    visual_outputs = (
        result["output"]["visual"]
    )

    assert any(
        item["source"] == "imu"
        for item in visual_outputs
    )


def test_location_generates_visual_output():

    scenario = load_scenario(
        "navigation"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    visual_outputs = (
        result["output"]["visual"]
    )

    assert any(
        item["source"] == "gps"
        for item in visual_outputs
    )


def test_irrelevant_noise_generates_output():

    scenario = load_scenario(
        "irrelevant_noise"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    messages = [
        item["message"]
        for item
        in result["output"]["audio"]
    ]

    assert any(
        "distant_poster" in message
        for message in messages
    )


def test_output_strategy_is_fixed():

    scenario = load_scenario(
        "general_assistance"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    assert (
        result["output"]
        ["output_strategy"]
        == "fixed_rule"
    )