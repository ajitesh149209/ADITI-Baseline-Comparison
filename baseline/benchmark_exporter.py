import json
from pathlib import Path
from datetime import datetime, timezone

from baseline.experiment_runner import (
    BaselineExperimentRunner
)


class BaselineBenchmarkExporter:

    def __init__(self):

        self.runner = (
            BaselineExperimentRunner()
        )

        self.output_directory = Path(
            "data"
        )

        self.output_file = (
            self.output_directory
            / "baseline_benchmark.json"
        )


    def build_benchmark(self) -> dict:

        experiment = (
            self.runner.run_all()
        )

        results = experiment.get(
            "results",
            []
        )

        benchmark_results = []

        for item in results:

            scenario_name = item.get(
                "scenario"
            )

            baseline_result = item.get(
                "baseline_result",
                {}
            )

            evaluation = item.get(
                "evaluation",
                {}
            )

            model_execution = (
                baseline_result.get(
                    "model_execution",
                    {}
                )
            )

            resources = (
                baseline_result.get(
                    "resources",
                    {}
                )
            )

            decision = (
                baseline_result.get(
                    "decision",
                    {}
                )
            )

            output = (
                baseline_result.get(
                    "output",
                    {}
                )
            )

            benchmark_results.append({
                "scenario":
                    scenario_name,

                "models_executed":
                    model_execution.get(
                        "models_executed",
                        0
                    ),

                "models_avoided":
                    model_execution.get(
                        "models_avoided",
                        0
                    ),

                "decision_count":
                    decision.get(
                        "decision_count",
                        0
                    ),

                "output_count":
                    output.get(
                        "output_count",
                        0
                    ),

               "estimated_cpu_units":
    resources.get(
        "estimated_cpu_units",
        0
    ),

                "estimated_memory_mb":
                    resources.get(
                        "estimated_memory_mb",
                        0
                    ),

                "estimated_latency_ms":
                    resources.get(
                        "estimated_latency_ms",
                        0
                    ),

                "estimated_power_units":
                    resources.get(
                        "estimated_power_units",
                        0
                    ),

                "evaluation":
                    evaluation
            })

        return {
            "benchmark":
                "aditi_baseline_comparison",

            "system":
                "Fixed-Pipeline Late-Fusion Baseline",

            "generated_at":
                datetime.now(
                    timezone.utc
                ).isoformat(),

            "scenario_count":
                len(benchmark_results),

            "results":
                benchmark_results
        }


    def export(self) -> dict:

        benchmark = (
            self.build_benchmark()
        )

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        with self.output_file.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                benchmark,
                file,
                indent=4
            )

        return benchmark