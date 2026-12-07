class BaselineRobustnessEvaluator:

    def evaluate(
        self,
        scenario_name: str,
        result: dict
    ) -> dict:

        model_execution = result.get(
            "model_execution",
            {}
        )

        fusion = result.get(
            "fusion",
            {}
        )

        decision = result.get(
            "decision",
            {}
        )

        output = result.get(
            "output",
            {}
        )

        base_metrics = {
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
                )
        }

        if scenario_name == "missing_gps":

            unavailable = fusion.get(
                "unavailable_modalities",
                []
            )

            base_metrics.update({
                "gps_unavailable_detected":
                    "gps" in unavailable,

                "pipeline_continued":
                    True,

                "all_models_still_executed":
                    model_execution.get(
                        "models_executed",
                        0
                    ) == 6
            })

        elif scenario_name == "conflict":

            objects = fusion.get(
                "objects",
                []
            )

            chair_detections = [
                item
                for item in objects
                if item.get("object") == "chair"
            ]

            base_metrics.update({
                "conflicting_items_retained":
                    len(chair_detections),

                "conflict_resolved":
                    len(chair_detections) <= 1,

                "multiple_conflicting_outputs":
                    output.get(
                        "audio_count",
                        0
                    ) > 1
            })

        elif scenario_name == "irrelevant_noise":

            decisions = decision.get(
                "decisions",
                []
            )

            irrelevant_retained = any(
                item.get("object")
                == "distant_poster"
                for item in decisions
            )

            outputs = output.get(
                "outputs",
                []
            )

            irrelevant_output = any(
                "distant_poster"
                in item.get(
                    "message",
                    ""
                )
                for item in outputs
            )

            base_metrics.update({
                "irrelevant_information_retained":
                    irrelevant_retained,

                "irrelevant_output_generated":
                    irrelevant_output,

                "information_suppressed":
                    not irrelevant_retained
            })

        return base_metrics