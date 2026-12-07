from baseline.modality_processor import (
    ModalityProcessor
)

from baseline.fixed_model_pipeline import (
    FixedModelPipeline
)

from baseline.late_fusion import (
    LateFusionEngine
)

from baseline.decision_layer import (
    BaselineDecisionLayer
)

from baseline.output_layer import (
    BaselineOutputLayer
)

from baseline.resource_instrumentation import (
    ResourceInstrumentation
)


class BaselinePipeline:

    def __init__(self):

        self.modality_processor = (
            ModalityProcessor()
        )

        self.model_pipeline = (
            FixedModelPipeline()
        )

        self.fusion_engine = (
            LateFusionEngine()
        )

        self.decision_layer = (
            BaselineDecisionLayer()
        )

        self.output_layer = (
            BaselineOutputLayer()
        )

        self.resource_instrumentation = (
            ResourceInstrumentation()
        )


    def run(
        self,
        scenario: dict
    ) -> dict:

        inputs = scenario.get(
            "inputs",
            {}
        )

        processed_modalities = (
            self.modality_processor.process(
                inputs
            )
        )

        model_execution = (
            self.model_pipeline.execute(
                processed_modalities
            )
        )

        fused_result = (
            self.fusion_engine.fuse(
                processed_modalities
            )
        )

        decision_result = (
            self.decision_layer.decide(
                fused_result
            )
        )

        output_result = (
            self.output_layer.generate(
                decision_result
            )
        )

        resource_result = (
            self.resource_instrumentation.calculate(
                model_execution
            )
        )

        return {
            "benchmark_id": scenario.get(
                "benchmark_id"
            ),

            "scenario": scenario.get(
                "scenario"
            ),

            "objective": scenario.get(
                "objective"
            ),

            "processed_modalities":
                processed_modalities,

            "model_execution":
                model_execution,

            "fusion":
                fused_result,

            "decision":
                decision_result,

            "output":
                output_result,

            "resources":
                resource_result
        }