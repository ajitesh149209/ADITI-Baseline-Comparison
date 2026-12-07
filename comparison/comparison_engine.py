from baseline.benchmark_exporter import (
    BaselineBenchmarkExporter
)

from comparison.aditi_adapter import (
    AditiResultsAdapter
)


class ComparisonEngine:

    def __init__(self):

        self.baseline_exporter = (
            BaselineBenchmarkExporter()
        )

        self.aditi_adapter = (
            AditiResultsAdapter()
        )


    # -----------------------------------------------------
    # Load Baseline Results
    # -----------------------------------------------------

    def get_baseline_results(self) -> list:

        benchmark = (
            self.baseline_exporter.build_benchmark()
        )

        return benchmark.get(
            "results",
            []
        )


    # -----------------------------------------------------
    # Load ADITI Results
    # -----------------------------------------------------

    def get_aditi_results(self) -> list:

        return (
            self.aditi_adapter
            .get_normalized_results()
        )


    # -----------------------------------------------------
    # Find Common Scenarios
    # -----------------------------------------------------

    def get_common_scenarios(self) -> list:

        baseline_results = (
            self.get_baseline_results()
        )

        aditi_results = (
            self.get_aditi_results()
        )

        baseline_scenarios = {
            result.get("scenario")
            for result in baseline_results
        }

        aditi_scenarios = {
            result.get("scenario")
            for result in aditi_results
        }

        common_scenarios = (
            baseline_scenarios
            & aditi_scenarios
        )

        return sorted(
            common_scenarios
        )


    # -----------------------------------------------------
    # Find One Scenario Result
    # -----------------------------------------------------

    def find_result_by_scenario(
        self,
        results: list,
        scenario_name: str
    ) -> dict | None:

        for result in results:

            if (
                result.get("scenario")
                == scenario_name
            ):

                return result

        return None


    # -----------------------------------------------------
    # Build Matched Scenario Pairs
    # -----------------------------------------------------

    def build_scenario_pairs(self) -> list:

        baseline_results = (
            self.get_baseline_results()
        )

        aditi_results = (
            self.get_aditi_results()
        )

        common_scenarios = (
            self.get_common_scenarios()
        )

        pairs = []

        for scenario_name in common_scenarios:

            baseline_result = (
                self.find_result_by_scenario(
                    baseline_results,
                    scenario_name
                )
            )

            aditi_result = (
                self.find_result_by_scenario(
                    aditi_results,
                    scenario_name
                )
            )

            if (
                baseline_result is not None
                and aditi_result is not None
            ):

                pairs.append({
                    "scenario":
                        scenario_name,

                    "baseline":
                        baseline_result,

                    "aditi":
                        aditi_result
                })

        return pairs


    # -----------------------------------------------------
    # Compare One Scenario
    # -----------------------------------------------------

    def compare_scenario(
        self,
        pair: dict
    ) -> dict:

        scenario_name = pair.get(
            "scenario"
        )

        baseline = pair.get(
            "baseline",
            {}
        )

        aditi = pair.get(
            "aditi",
            {}
        )

        baseline_models = baseline.get(
            "models_executed",
            0
        )

        aditi_models = aditi.get(
            "models_executed",
            0
        )

        baseline_cpu = baseline.get(
            "estimated_cpu_units",
            0
        )

        aditi_cpu = aditi.get(
            "estimated_cpu_units",
            0
        )

        baseline_memory = baseline.get(
            "estimated_memory_mb",
            0
        )

        aditi_memory = aditi.get(
            "estimated_memory_mb",
            0
        )

        baseline_latency = baseline.get(
            "estimated_latency_ms",
            0
        )

        aditi_latency = aditi.get(
            "estimated_latency_ms",
            0
        )

        baseline_power = baseline.get(
            "estimated_power_units",
            0
        )

        aditi_power = aditi.get(
            "estimated_power_units",
            0
        )

        baseline_outputs = baseline.get(
            "output_count",
            0
        )

        aditi_outputs = aditi.get(
            "output_count",
            0
        )

        return {
            "scenario":
                scenario_name,

            "baseline": {
                "models_executed":
                    baseline_models,

                "estimated_cpu_units":
                    baseline_cpu,

                "estimated_memory_mb":
                    baseline_memory,

                "estimated_latency_ms":
                    baseline_latency,

                "estimated_power_units":
                    baseline_power,

                "output_count":
                    baseline_outputs
            },

            "aditi": {
                "models_executed":
                    aditi_models,

                "estimated_cpu_units":
                    aditi_cpu,

                "estimated_memory_mb":
                    aditi_memory,

                "estimated_latency_ms":
                    aditi_latency,

                "estimated_power_units":
                    aditi_power,

                "output_count":
                    aditi_outputs
            },

            "difference": {
                "models_executed":
                    baseline_models
                    - aditi_models,

                "cpu_units":
                    baseline_cpu
                    - aditi_cpu,

                "memory_mb":
                    baseline_memory
                    - aditi_memory,

                "latency_ms":
                    baseline_latency
                    - aditi_latency,

                "power_units":
                    baseline_power
                    - aditi_power,

                "output_count":
                    baseline_outputs
                    - aditi_outputs
            }
        }


    # -----------------------------------------------------
    # Compare All Common Scenarios
    # -----------------------------------------------------

    def compare_all(self) -> dict:

        pairs = (
            self.build_scenario_pairs()
        )

        comparisons = []

        for pair in pairs:

            comparison = (
                self.compare_scenario(
                    pair
                )
            )

            comparisons.append(
                comparison
            )

        return {
            "comparison":
                "baseline_vs_aditi",

            "baseline_system":
                "Fixed-Pipeline Late-Fusion Baseline",

            "aditi_system":
                "ADITI",

            "scenario_count":
                len(comparisons),

            "results":
                comparisons
        }


    # -----------------------------------------------------
    # Percentage Reduction Helper
    # -----------------------------------------------------

    def reduction_percentage(
        self,
        baseline_value,
        aditi_value
    ) -> float:

        if baseline_value == 0:
            return 0.0

        reduction = (
            (
                baseline_value
                - aditi_value
            )
            / baseline_value
        ) * 100

        return round(
            reduction,
            2
        )


    # -----------------------------------------------------
    # Build Overall Comparison Summary
    # -----------------------------------------------------

    def build_summary(self) -> dict:

        comparison = (
            self.compare_all()
        )

        results = comparison.get(
            "results",
            []
        )

        scenario_count = len(
            results
        )

        if scenario_count == 0:

            return {
                "summary_available": False,
                "scenario_count": 0
            }

        baseline_models = 0
        aditi_models = 0

        baseline_cpu = 0
        aditi_cpu = 0

        baseline_memory = 0
        aditi_memory = 0

        baseline_latency = 0
        aditi_latency = 0

        baseline_power = 0
        aditi_power = 0

        baseline_outputs = 0
        aditi_outputs = 0

        for item in results:

            baseline = item.get(
                "baseline",
                {}
            )

            aditi = item.get(
                "aditi",
                {}
            )

            baseline_models += baseline.get(
                "models_executed",
                0
            )

            aditi_models += aditi.get(
                "models_executed",
                0
            )

            baseline_cpu += baseline.get(
                "estimated_cpu_units",
                0
            )

            aditi_cpu += aditi.get(
                "estimated_cpu_units",
                0
            )

            baseline_memory += baseline.get(
                "estimated_memory_mb",
                0
            )

            aditi_memory += aditi.get(
                "estimated_memory_mb",
                0
            )

            baseline_latency += baseline.get(
                "estimated_latency_ms",
                0
            )

            aditi_latency += aditi.get(
                "estimated_latency_ms",
                0
            )

            baseline_power += baseline.get(
                "estimated_power_units",
                0
            )

            aditi_power += aditi.get(
                "estimated_power_units",
                0
            )

            baseline_outputs += baseline.get(
                "output_count",
                0
            )

            aditi_outputs += aditi.get(
                "output_count",
                0
            )

        average_baseline_models = (
            baseline_models
            / scenario_count
        )

        average_aditi_models = (
            aditi_models
            / scenario_count
        )

        average_baseline_cpu = (
            baseline_cpu
            / scenario_count
        )

        average_aditi_cpu = (
            aditi_cpu
            / scenario_count
        )

        average_baseline_memory = (
            baseline_memory
            / scenario_count
        )

        average_aditi_memory = (
            aditi_memory
            / scenario_count
        )

        average_baseline_latency = (
            baseline_latency
            / scenario_count
        )

        average_aditi_latency = (
            aditi_latency
            / scenario_count
        )

        average_baseline_power = (
            baseline_power
            / scenario_count
        )

        average_aditi_power = (
            aditi_power
            / scenario_count
        )

        average_baseline_outputs = (
            baseline_outputs
            / scenario_count
        )

        average_aditi_outputs = (
            aditi_outputs
            / scenario_count
        )

        return {
            "summary_available":
                True,

            "comparison":
                "baseline_vs_aditi",

            "scenario_count":
                scenario_count,

            "average": {
                "models_executed": {
                    "baseline":
                        round(
                            average_baseline_models,
                            2
                        ),

                    "aditi":
                        round(
                            average_aditi_models,
                            2
                        )
                },

                "cpu_units": {
                    "baseline":
                        round(
                            average_baseline_cpu,
                            2
                        ),

                    "aditi":
                        round(
                            average_aditi_cpu,
                            2
                        )
                },

                "memory_mb": {
                    "baseline":
                        round(
                            average_baseline_memory,
                            2
                        ),

                    "aditi":
                        round(
                            average_aditi_memory,
                            2
                        )
                },

                "latency_ms": {
                    "baseline":
                        round(
                            average_baseline_latency,
                            2
                        ),

                    "aditi":
                        round(
                            average_aditi_latency,
                            2
                        )
                },

                "power_units": {
                    "baseline":
                        round(
                            average_baseline_power,
                            2
                        ),

                    "aditi":
                        round(
                            average_aditi_power,
                            2
                        )
                },

                "output_count": {
                    "baseline":
                        round(
                            average_baseline_outputs,
                            2
                        ),

                    "aditi":
                        round(
                            average_aditi_outputs,
                            2
                        )
                }
            },

            "reduction_percent": {
                "models_executed":
                    self.reduction_percentage(
                        average_baseline_models,
                        average_aditi_models
                    ),

                "cpu_units":
                    self.reduction_percentage(
                        average_baseline_cpu,
                        average_aditi_cpu
                    ),

                "memory_mb":
                    self.reduction_percentage(
                        average_baseline_memory,
                        average_aditi_memory
                    ),

                "latency_ms":
                    self.reduction_percentage(
                        average_baseline_latency,
                        average_aditi_latency
                    ),

                "power_units":
                    self.reduction_percentage(
                        average_baseline_power,
                        average_aditi_power
                    ),

                "output_count":
                    self.reduction_percentage(
                        average_baseline_outputs,
                        average_aditi_outputs
                    )
            },

            "note": (
                "Resource values are model-estimated "
                "benchmark values, not physical hardware "
                "measurements."
            )
        }