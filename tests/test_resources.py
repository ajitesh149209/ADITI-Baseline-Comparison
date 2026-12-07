from baseline.dataset_loader import (
    load_scenario
)

from baseline.baseline_pipeline import (
    BaselinePipeline
)

from baseline.resource_instrumentation import (
    ResourceInstrumentation
)


def test_baseline_resource_totals():

    scenario = load_scenario(
        "obstacle"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    resources = result["resources"]

    assert (
        resources["measurement_type"]
        == "modeled_estimate"
    )

    assert (
        resources["models_measured"]
        == 6
    )

    assert (
        resources["estimated_cpu_units"]
        == 140
    )

    assert (
        resources["estimated_memory_mb"]
        == 1400
    )

    assert (
        resources["estimated_latency_ms"]
        == 800
    )

    assert (
        resources["estimated_power_units"]
        == 15
    )


def test_resource_breakdown_contains_six_models():

    scenario = load_scenario(
        "text_reading"
    )

    result = (
        BaselinePipeline().run(
            scenario
        )
    )

    breakdown = (
        result["resources"]
        ["model_breakdown"]
    )

    assert len(
        breakdown
    ) == 6


def test_resource_totals_are_calculated():

    instrumentation = (
        ResourceInstrumentation()
    )

    model_execution = {
        "executions": [
            {
                "model":
                    "object_detection",
                "status":
                    "executed"
            },
            {
                "model":
                    "ocr",
                "status":
                    "executed"
            }
        ]
    }

    result = (
        instrumentation.calculate(
            model_execution
        )
    )

    assert (
        result["models_measured"]
        == 2
    )

    assert (
        result["estimated_cpu_units"]
        == 55
    )

    assert (
        result["estimated_memory_mb"]
        == 550
    )

    assert (
        result["estimated_latency_ms"]
        == 300
    )

    assert (
        result["estimated_power_units"]
        == 6
    )