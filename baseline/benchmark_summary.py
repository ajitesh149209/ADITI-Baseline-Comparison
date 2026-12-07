from baseline.benchmark_exporter import (
    BaselineBenchmarkExporter
)


class BaselineBenchmarkSummary:

    def __init__(self):

        self.exporter = (
            BaselineBenchmarkExporter()
        )


    def build_summary(self) -> dict:

        benchmark = (
            self.exporter.build_benchmark()
        )

        results = benchmark.get(
            "results",
            []
        )

        total_scenarios = len(results)

        if total_scenarios == 0:

            return {
                "system":
                    "Fixed-Pipeline Late-Fusion Baseline",

                "scenario_count":
                    0,

                "summary_available":
                    False
            }


        total_models_executed = 0
        total_models_avoided = 0

        total_cpu = 0
        total_memory = 0
        total_latency = 0
        total_power = 0

        total_outputs = 0

        successful_tasks = 0
        unnecessary_feedback_cases = 0
        missed_feedback_cases = 0


        for item in results:

            total_models_executed += (
                item.get(
                    "models_executed",
                    0
                )
            )

            total_models_avoided += (
                item.get(
                    "models_avoided",
                    0
                )
            )

            total_cpu += (
                item.get(
                    "estimated_cpu_units",
                    0
                )
            )

            total_memory += (
                item.get(
                    "estimated_memory_mb",
                    0
                )
            )

            total_latency += (
                item.get(
                    "estimated_latency_ms",
                    0
                )
            )

            total_power += (
                item.get(
                    "estimated_power_units",
                    0
                )
            )

            total_outputs += (
                item.get(
                    "output_count",
                    0
                )
            )


            evaluation = item.get(
                "evaluation",
                {}
            )

            if evaluation.get(
                "task_success",
                False
            ):
                successful_tasks += 1

            if evaluation.get(
                "unnecessary_feedback",
                False
            ):
                unnecessary_feedback_cases += 1

            if evaluation.get(
                "missed_feedback",
                False
            ):
                missed_feedback_cases += 1


        return {
            "system":
                "Fixed-Pipeline Late-Fusion Baseline",

            "scenario_count":
                total_scenarios,

            "summary_available":
                True,

            "average_models_executed":
                round(
                    total_models_executed
                    / total_scenarios,
                    2
                ),

            "average_models_avoided":
                round(
                    total_models_avoided
                    / total_scenarios,
                    2
                ),

            "average_cpu_units":
                round(
                    total_cpu
                    / total_scenarios,
                    2
                ),

            "average_memory_mb":
                round(
                    total_memory
                    / total_scenarios,
                    2
                ),

            "average_latency_ms":
                round(
                    total_latency
                    / total_scenarios,
                    2
                ),

            "average_power_units":
                round(
                    total_power
                    / total_scenarios,
                    2
                ),

            "average_output_count":
                round(
                    total_outputs
                    / total_scenarios,
                    2
                ),

            "task_success_rate":
                round(
                    (
                        successful_tasks
                        / total_scenarios
                    ) * 100,
                    2
                ),

            "unnecessary_feedback_rate":
                round(
                    (
                        unnecessary_feedback_cases
                        / total_scenarios
                    ) * 100,
                    2
                ),

            "missed_feedback_rate":
                round(
                    (
                        missed_feedback_cases
                        / total_scenarios
                    ) * 100,
                    2
                )
        }