from baseline.dataset_loader import (
    load_scenario
)

from baseline.baseline_pipeline import (
    BaselinePipeline
)

from baseline.evaluation_engine import (
    BaselineEvaluationEngine
)

from baseline.experiment_runner import (
    BaselineExperimentRunner
)

from baseline.evaluation_metrics import (
    BaselineEvaluationMetrics
)


def test_obstacle_evaluation_success():

    scenario = load_scenario(
        "obstacle"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    evaluation = (
        BaselineEvaluationEngine().evaluate(
            scenario,
            result
        )
    )

    assert (
        evaluation["feedback_match"]
        is True
    )

    assert (
        evaluation[
            "relevant_information_retained"
        ]
        is True
    )

    assert (
        evaluation["task_success"]
        is True
    )


def test_irrelevant_noise_is_unnecessary_feedback():

    scenario = load_scenario(
        "irrelevant_noise"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    evaluation = (
        BaselineEvaluationEngine().evaluate(
            scenario,
            result
        )
    )

    assert (
        evaluation[
            "feedback_required"
        ]
        is False
    )

    assert (
        evaluation[
            "feedback_generated"
        ]
        is True
    )

    assert (
        evaluation[
            "unnecessary_feedback"
        ]
        is True
    )

    assert (
        evaluation["task_success"]
        is False
    )


def test_text_reading_retains_expected_text():

    scenario = load_scenario(
        "text_reading"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    evaluation = (
        BaselineEvaluationEngine().evaluate(
            scenario,
            result
        )
    )

    assert (
        evaluation[
            "expected_text_retained"
        ]
        is True
    )


def test_run_all_scenarios():

    result = (
        BaselineExperimentRunner().run_all()
    )

    assert (
        result["scenario_count"]
        == 6
    )

    assert (
        len(result["results"])
        == 6
    )


def test_aggregate_metrics():

    experiments = (
        BaselineExperimentRunner().run_all()
    )

    metrics = (
        BaselineEvaluationMetrics().calculate(
            experiments
        )
    )

    assert (
        metrics["total_scenarios"]
        == 6
    )

    assert (
        metrics["average_models_executed"]
        == 6.0
    )

    assert (
        metrics[
            "unnecessary_feedback_cases"
        ]
        >= 1
    )

    assert (
        metrics[
            "average_estimated_cpu_units"
        ]
        == 140.0
    )