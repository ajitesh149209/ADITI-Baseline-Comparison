from baseline.experiment_runner import (
    BaselineExperimentRunner
)


NORMAL_SCENARIOS = [
    "obstacle",
    "navigation",
    "object_identification",
    "text_reading",
    "general_assistance"
]


class BaselineValidationRunner:

    def __init__(self):

        self.runner = (
            BaselineExperimentRunner()
        )


    def validate_normal_scenarios(
        self
    ) -> dict:

        results = []

        passed = 0
        failed = 0

        for scenario_name in NORMAL_SCENARIOS:

            experiment = (
                self.runner.run_scenario(
                    scenario_name
                )
            )

            evaluation = experiment.get(
                "evaluation",
                {}
            )

            success = evaluation.get(
                "task_success",
                False
            )

            if success:
                passed += 1
            else:
                failed += 1

            results.append({
                "scenario":
                    scenario_name,

                "status":
                    (
                        "passed"
                        if success
                        else "failed"
                    ),

                "feedback_required":
                    evaluation.get(
                        "feedback_required"
                    ),

                "feedback_generated":
                    evaluation.get(
                        "feedback_generated"
                    ),

                "relevant_information_retained":
                    evaluation.get(
                        "relevant_information_retained"
                    ),

                "expected_text_retained":
                    evaluation.get(
                        "expected_text_retained"
                    ),

                "output_count":
                    evaluation.get(
                        "output_count",
                        0
                    ),

                "models_executed":
                    evaluation.get(
                        "models_executed",
                        0
                    )
            })

        return {
            "validation":
                "normal_scenarios",

            "total_scenarios":
                len(NORMAL_SCENARIOS),

            "passed":
                passed,

            "failed":
                failed,

            "all_passed":
                failed == 0,

            "results":
                results
        }