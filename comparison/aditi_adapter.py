import json
from pathlib import Path


class AditiResultsAdapter:

    def __init__(self):

        self.input_file = Path(
            "data/aditi_experiment_result.json"
        )

        # Reference resource configuration used by the
        # original ADITI simulated resource comparison.
        self.baseline_cpu_units = 140
        self.baseline_memory_mb = 1400
        self.baseline_latency_ms = 800
        self.baseline_power_units = 15

        self.total_available_models = 6


    def load_results(self) -> list:
        """
        Load the original ADITI experiment records.
        """

        if not self.input_file.exists():

            raise FileNotFoundError(
                f"ADITI result file not found: "
                f"{self.input_file}"
            )

        with self.input_file.open(
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        if not isinstance(data, list):

            raise ValueError(
                "ADITI experiment result must "
                "contain a JSON list."
            )

        return data


    def normalize_scenario_name(
        self,
        scenario_name: str
    ) -> str:
        """
        Convert ADITI display names into the scenario
        keys used by the comparison system.
        """

        mapping = {
            "Obstacle Awareness": "obstacle",
            "Navigation": "navigation",
            "Object Identification": "object_identification",
            "Text Reading": "text_reading",
            "General Assistance": "general_assistance"
        }

        if not isinstance(scenario_name, str):

            return ""

        return mapping.get(
            scenario_name,
            scenario_name
                .strip()
                .lower()
                .replace(" ", "_")
        )


    def normalize_result(
        self,
        result: dict
    ) -> dict:
        """
        Convert one ADITI experiment record into the
        common comparison format.
        """

        models_avoided = result.get(
            "models_avoided",
            0
        )

        models_executed = max(
            self.total_available_models
            - models_avoided,
            0
        )

        cpu_saved = result.get(
            "cpu_saved",
            0
        )

        memory_saved_mb = result.get(
            "memory_saved_mb",
            0
        )

        latency_saved_ms = result.get(
            "latency_saved_ms",
            0
        )

        power_units_saved = result.get(
            "power_units_saved",
            0
        )

        estimated_cpu_units = max(
            self.baseline_cpu_units
            - cpu_saved,
            0
        )

        estimated_memory_mb = max(
            self.baseline_memory_mb
            - memory_saved_mb,
            0
        )

        estimated_latency_ms = max(
            self.baseline_latency_ms
            - latency_saved_ms,
            0
        )

        estimated_power_units = max(
            self.baseline_power_units
            - power_units_saved,
            0
        )

        audio_outputs = result.get(
            "audio_outputs",
            0
        )

        haptic_outputs = result.get(
            "haptic_outputs",
            0
        )

        visual_outputs = result.get(
            "visual_outputs",
            0
        )

        output_count = (
            audio_outputs
            + haptic_outputs
            + visual_outputs
        )

        return {
            "timestamp": result.get(
                "timestamp"
            ),

            "scenario": self.normalize_scenario_name(
                result.get(
                    "scenario",
                    ""
                )
            ),

            "original_scenario": result.get(
                "scenario"
            ),

            "objective": result.get(
                "objective"
            ),

            "detections": result.get(
                "detections",
                0
            ),

            "kept": result.get(
                "kept",
                0
            ),

            "delayed": result.get(
                "delayed",
                0
            ),

            "suppressed": result.get(
                "suppressed",
                0
            ),

            "decision_count": result.get(
                "decisions_generated",
                0
            ),

            "output_count": output_count,

            "audio_outputs": audio_outputs,

            "haptic_outputs": haptic_outputs,

            "visual_outputs": visual_outputs,

            "models_executed": models_executed,

            "models_avoided": models_avoided,

            "estimated_cpu_units": (
                estimated_cpu_units
            ),

            "estimated_memory_mb": (
                estimated_memory_mb
            ),

            "estimated_latency_ms": (
                estimated_latency_ms
            ),

            "estimated_power_units": (
                estimated_power_units
            ),

            "resource_savings": {
                "cpu_saved": cpu_saved,
                "memory_saved_mb": memory_saved_mb,
                "latency_saved_ms": latency_saved_ms,
                "power_units_saved": power_units_saved
            }
        }


    def get_normalized_results(self) -> list:
        """
        Return all ADITI records in comparison format.
        """

        raw_results = self.load_results()

        return [
            self.normalize_result(result)
            for result in raw_results
        ]


    def build_dataset(self) -> dict:
        """
        Build the complete normalized ADITI dataset.
        """

        results = (
            self.get_normalized_results()
        )

        return {
            "system": "ADITI",

            "source": str(
                self.input_file
            ),

            "scenario_count": len(
                results
            ),

            "results": results
        }