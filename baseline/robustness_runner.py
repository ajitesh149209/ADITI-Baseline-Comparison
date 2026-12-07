from baseline.dataset_loader import (
    load_scenario
)

from baseline.baseline_pipeline import (
    BaselinePipeline
)

from baseline.robustness_evaluator import (
    BaselineRobustnessEvaluator
)


ROBUSTNESS_SCENARIOS = [
    "missing_gps",
    "conflict",
    "irrelevant_noise"
]


class BaselineRobustnessRunner:

    def __init__(self):

        self.pipeline = (
            BaselinePipeline()
        )

        self.evaluator = (
            BaselineRobustnessEvaluator()
        )


    def run_scenario(
        self,
        scenario_name: str
    ) -> dict:

        scenario = load_scenario(
            scenario_name
        )

        result = self.pipeline.run(
            scenario
        )

        robustness_evaluation = (
            self.evaluator.evaluate(
                scenario_name,
                result
            )
        )

        return {
            "scenario":
                scenario_name,

            "result":
                result,

            "robustness_evaluation":
                robustness_evaluation
        }


    def run_all(self) -> dict:

        results = []

        for scenario_name in (
            ROBUSTNESS_SCENARIOS
        ):

            result = self.run_scenario(
                scenario_name
            )

            results.append(
                result
            )

        return {
            "system":
                "Fixed-Pipeline Late-Fusion Baseline",

            "benchmark":
                "robustness",

            "scenario_count":
                len(results),

            "scenarios":
                ROBUSTNESS_SCENARIOS,

            "results":
                results
        }