class BaselineEvaluationEngine:

    def evaluate(
        self,
        scenario: dict,
        baseline_result: dict
    ) -> dict:

        expected = scenario.get(
            "expected",
            {}
        )

        output_data = baseline_result.get(
            "output",
            {}
        )

        decision_data = baseline_result.get(
            "decision",
            {}
        )

        model_data = baseline_result.get(
            "model_execution",
            {}
        )

        resource_data = baseline_result.get(
            "resources",
            {}
        )

        # ---------------------------------------------
        # Feedback evaluation
        # ---------------------------------------------

        feedback_required = expected.get(
            "feedback_required",
            False
        )

        output_count = output_data.get(
            "output_count",
            0
        )

        feedback_generated = (
            output_count > 0
        )

        feedback_match = (
            feedback_required
            == feedback_generated
        )

        unnecessary_feedback = (
            not feedback_required
            and feedback_generated
        )

        missed_feedback = (
            feedback_required
            and not feedback_generated
        )

        # ---------------------------------------------
        # Expected object evaluation
        # ---------------------------------------------

        expected_objects = []

        single_object = expected.get(
            "relevant_object"
        )

        if single_object is not None:
            expected_objects.append(
                single_object
            )

        multiple_objects = expected.get(
            "relevant_objects",
            []
        )

        expected_objects.extend(
            multiple_objects
        )

        produced_objects = [
            item.get("object")
            for item
            in decision_data.get(
                "decisions",
                []
            )
            if item.get("type")
            == "object_information"
        ]

        retained_expected_objects = [
            object_name
            for object_name
            in expected_objects
            if object_name in produced_objects
        ]

        if expected_objects:

            relevant_information_retained = (
                len(retained_expected_objects)
                == len(expected_objects)
            )

        else:

            relevant_information_retained = True

        # ---------------------------------------------
        # Text evaluation
        # ---------------------------------------------

        expected_text = expected.get(
            "expected_text"
        )

        produced_text = [
            item.get("text")
            for item
            in decision_data.get(
                "decisions",
                []
            )
            if item.get("type")
            == "text_information"
        ]

        if expected_text is not None:

            expected_text_retained = (
                expected_text
                in produced_text
            )

        else:

            expected_text_retained = None

        # ---------------------------------------------
        # Overall task success
        # ---------------------------------------------

        task_success = (
            feedback_match
            and relevant_information_retained
            and (
                expected_text_retained
                is not False
            )
        )

        # ---------------------------------------------
        # Final evaluation result
        # ---------------------------------------------

        return {
            "benchmark_id":
                scenario.get(
                    "benchmark_id"
                ),

            "scenario":
                scenario.get(
                    "scenario"
                ),

            "feedback_required":
                feedback_required,

            "feedback_generated":
                feedback_generated,

            "feedback_match":
                feedback_match,

            "unnecessary_feedback":
                unnecessary_feedback,

            "missed_feedback":
                missed_feedback,

            "expected_objects":
                expected_objects,

            "produced_objects":
                produced_objects,

            "retained_expected_objects":
                retained_expected_objects,

            "relevant_information_retained":
                relevant_information_retained,

            "expected_text":
                expected_text,

            "expected_text_retained":
                expected_text_retained,

            "task_success":
                task_success,

            "output_count":
                output_count,

            "models_executed":
                model_data.get(
                    "models_executed",
                    0
                ),

            "models_avoided":
                model_data.get(
                    "models_avoided",
                    0
                ),

            "resources": {
                "estimated_cpu_units":
                    resource_data.get(
                        "estimated_cpu_units",
                        0
                    ),

                "estimated_memory_mb":
                    resource_data.get(
                        "estimated_memory_mb",
                        0
                    ),

                "estimated_latency_ms":
                    resource_data.get(
                        "estimated_latency_ms",
                        0
                    ),

                "estimated_power_units":
                    resource_data.get(
                        "estimated_power_units",
                        0
                    )
            }
        }