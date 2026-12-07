from baseline.validation_runner import (
    BaselineValidationRunner,
    NORMAL_SCENARIOS
)


def test_normal_scenario_count():

    assert len(
        NORMAL_SCENARIOS
    ) == 5


def test_normal_validation_runs():

    result = (
        BaselineValidationRunner()
        .validate_normal_scenarios()
    )

    assert (
        result["total_scenarios"]
        == 5
    )

    assert (
        len(result["results"])
        == 5
    )


def test_normal_scenarios_generate_feedback():

    result = (
        BaselineValidationRunner()
        .validate_normal_scenarios()
    )

    for scenario in result["results"]:

        assert (
            scenario[
                "feedback_required"
            ]
            is True
        )

        assert (
            scenario[
                "feedback_generated"
            ]
            is True
        )


def test_normal_scenarios_execute_fixed_models():

    result = (
        BaselineValidationRunner()
        .validate_normal_scenarios()
    )

    for scenario in result["results"]:

        assert (
            scenario[
                "models_executed"
            ]
            == 6
        )