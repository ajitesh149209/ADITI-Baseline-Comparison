from baseline.dataset_loader import (
    load_scenario
)

from baseline.baseline_pipeline import (
    BaselinePipeline
)


def test_obstacle_decision():

    scenario = load_scenario(
        "obstacle"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    decisions = (
        result["decision"]["decisions"]
    )

    object_decisions = [
        item
        for item in decisions
        if item["type"]
        == "object_information"
    ]

    assert len(
        object_decisions
    ) == 1

    assert (
        object_decisions[0]["object"]
        == "chair"
    )


def test_text_information():

    scenario = load_scenario(
        "text_reading"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    decisions = (
        result["decision"]["decisions"]
    )

    text_decisions = [
        item
        for item in decisions
        if item["type"]
        == "text_information"
    ]

    assert len(
        text_decisions
    ) == 1

    assert (
        text_decisions[0]["text"]
        == "EXIT"
    )


def test_speech_information():

    scenario = load_scenario(
        "general_assistance"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    decisions = (
        result["decision"]["decisions"]
    )

    speech_decisions = [
        item
        for item in decisions
        if item["type"]
        == "speech_information"
    ]

    assert len(
        speech_decisions
    ) == 1

    assert (
        speech_decisions[0]["transcript"]
        == "Describe my surroundings"
    )


def test_irrelevant_information_is_not_suppressed():

    scenario = load_scenario(
        "irrelevant_noise"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    decisions = (
        result["decision"]["decisions"]
    )

    object_names = [
        item.get("object")
        for item in decisions
        if item["type"]
        == "object_information"
    ]

    assert (
        "distant_poster"
        in object_names
    )


def test_fixed_model_execution_preserved():

    scenario = load_scenario(
        "navigation"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    assert (
        result["model_execution"]
        ["models_executed"]
        == 6
    )

    assert (
        result["model_execution"]
        ["models_avoided"]
        == 0
    )