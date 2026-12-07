from baseline.robustness_runner import (
    BaselineRobustnessRunner
)


def test_robustness_runner_executes_all_scenarios():

    runner = BaselineRobustnessRunner()

    result = runner.run_all()

    assert result["benchmark"] == "robustness"

    assert result["scenario_count"] == 3

    assert len(result["results"]) == 3


def test_missing_gps_behavior():

    runner = BaselineRobustnessRunner()

    result = runner.run_scenario(
        "missing_gps"
    )

    evaluation = result[
        "robustness_evaluation"
    ]

    assert (
        evaluation[
            "gps_unavailable_detected"
        ]
        is True
    )

    assert (
        evaluation[
            "pipeline_continued"
        ]
        is True
    )

    assert (
        evaluation[
            "models_executed"
        ]
        == 6
    )

    assert (
        evaluation[
            "models_avoided"
        ]
        == 0
    )

    assert (
        evaluation[
            "all_models_still_executed"
        ]
        is True
    )


def test_conflicting_information_behavior():

    runner = BaselineRobustnessRunner()

    result = runner.run_scenario(
        "conflict"
    )

    evaluation = result[
        "robustness_evaluation"
    ]

    assert (
        evaluation[
            "models_executed"
        ]
        == 6
    )

    assert (
        evaluation[
            "models_avoided"
        ]
        == 0
    )

    assert (
        evaluation[
            "conflicting_items_retained"
        ]
        == 2
    )

    assert (
        evaluation[
            "conflict_resolved"
        ]
        is False
    )

    assert (
        evaluation[
            "multiple_conflicting_outputs"
        ]
        is True
    )


def test_irrelevant_noise_behavior():

    runner = BaselineRobustnessRunner()

    result = runner.run_scenario(
        "irrelevant_noise"
    )

    evaluation = result[
        "robustness_evaluation"
    ]

    assert (
        evaluation[
            "models_executed"
        ]
        == 6
    )

    assert (
        evaluation[
            "models_avoided"
        ]
        == 0
    )

    assert (
        evaluation[
            "irrelevant_information_retained"
        ]
        is True
    )

    assert (
        evaluation[
            "irrelevant_output_generated"
        ]
        is True
    )

    assert (
        evaluation[
            "information_suppressed"
        ]
        is False
    )