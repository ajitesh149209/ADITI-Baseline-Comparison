from baseline.dataset_loader import (
    load_scenario
)

from baseline.baseline_pipeline import (
    BaselinePipeline
)

from baseline.evaluation_engine import (
    BaselineEvaluationEngine
)


STANDARD_SCENARIOS = [
    "obstacle",
    "navigation",
    "object_identification",
    "text_reading",
    "general_assistance",
    "irrelevant_noise"
]


class BaselineExperimentRunner:

    def __init__(self):

        self.pipeline = (
            BaselinePipeline()
        )

        self.evaluator = (
            BaselineEvaluationEngine()
        )


    def run_scenario(
        self,
        scenario_name: str
    ) -> dict:

        scenario = load_scenario(
            scenario_name
        )

        baseline_result = (
            self.pipeline.run(
                scenario
            )
        )

        evaluation = (
            self.evaluator.evaluate(
                scenario,
                baseline_result
            )
        )

        return {
            "scenario":
                scenario_name,

            "baseline_result":
                baseline_result,

            "evaluation":
                evaluation
        }


    def run_all(self) -> dict:

        results = []

        for scenario_name in STANDARD_SCENARIOS:

            result = self.run_scenario(
                scenario_name
            )

            results.append(
                result
            )

        return {
            "system":
                "Fixed-Pipeline Late-Fusion Baseline",

            "scenario_count":
                len(results),

            "results":
                results
        }