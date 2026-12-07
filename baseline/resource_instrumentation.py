import json
from pathlib import Path


COST_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "model_costs.json"
)


class ResourceInstrumentation:

    def __init__(self):

        self.costs = self._load_costs()


    def _load_costs(self) -> dict:

        with open(
            COST_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)


    def calculate(
        self,
        model_execution: dict
    ) -> dict:

        executions = model_execution.get(
            "executions",
            []
        )

        total_cpu = 0
        total_memory = 0
        total_latency = 0
        total_power = 0

        model_breakdown = []

        for execution in executions:

            if execution.get("status") != "executed":
                continue

            model_name = execution.get(
                "model"
            )

            cost = self.costs.get(
                model_name
            )

            if cost is None:
                raise ValueError(
                    f"No resource cost defined "
                    f"for model: {model_name}"
                )

            total_cpu += cost["cpu_units"]

            total_memory += (
                cost["memory_mb"]
            )

            total_latency += (
                cost["latency_ms"]
            )

            total_power += (
                cost["power_units"]
            )

            model_breakdown.append({
                "model": model_name,
                "cpu_units":
                    cost["cpu_units"],
                "memory_mb":
                    cost["memory_mb"],
                "latency_ms":
                    cost["latency_ms"],
                "power_units":
                    cost["power_units"]
            })

        return {
            "measurement_type":
                "modeled_estimate",

            "models_measured":
                len(model_breakdown),

            "estimated_cpu_units":
                total_cpu,

            "estimated_memory_mb":
                total_memory,

            "estimated_latency_ms":
                total_latency,

            "estimated_power_units":
                total_power,

            "model_breakdown":
                model_breakdown
        }