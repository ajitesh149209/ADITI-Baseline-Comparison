class BaselineEvaluationMetrics:

    def calculate(
        self,
        experiment_results: dict
    ) -> dict:

        results = experiment_results.get(
            "results",
            []
        )

        total = len(
            results
        )

        if total == 0:

            return {
                "total_scenarios": 0
            }

        successful = 0
        unnecessary_feedback = 0
        missed_feedback = 0

        total_outputs = 0
        total_models = 0

        total_cpu = 0
        total_memory = 0
        total_latency = 0
        total_power = 0

        for result in results:

            evaluation = result.get(
                "evaluation",
                {}
            )

            if evaluation.get(
                "task_success",
                False
            ):
                successful += 1

            if evaluation.get(
                "unnecessary_feedback",
                False
            ):
                unnecessary_feedback += 1

            if evaluation.get(
                "missed_feedback",
                False
            ):
                missed_feedback += 1

            total_outputs += (
                evaluation.get(
                    "output_count",
                    0
                )
            )

            total_models += (
                evaluation.get(
                    "models_executed",
                    0
                )
            )

            resources = evaluation.get(
                "resources",
                {}
            )

            total_cpu += resources.get(
                "estimated_cpu_units",
                0
            )

            total_memory += resources.get(
                "estimated_memory_mb",
                0
            )

            total_latency += resources.get(
                "estimated_latency_ms",
                0
            )

            total_power += resources.get(
                "estimated_power_units",
                0
            )

        return {
            "total_scenarios":
                total,

            "successful_scenarios":
                successful,

            "task_success_rate":
                round(
                    successful / total,
                    3
                ),

            "unnecessary_feedback_cases":
                unnecessary_feedback,

            "missed_feedback_cases":
                missed_feedback,

            "total_outputs":
                total_outputs,

            "average_outputs":
                round(
                    total_outputs / total,
                    2
                ),

            "average_models_executed":
                round(
                    total_models / total,
                    2
                ),

            "average_estimated_cpu_units":
                round(
                    total_cpu / total,
                    2
                ),

            "average_estimated_memory_mb":
                round(
                    total_memory / total,
                    2
                ),

            "average_estimated_latency_ms":
                round(
                    total_latency / total,
                    2
                ),

            "average_estimated_power_units":
                round(
                    total_power / total,
                    2
                )
        }