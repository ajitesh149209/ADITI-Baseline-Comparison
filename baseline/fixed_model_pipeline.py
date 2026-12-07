from baseline.model_registry import (
    get_registered_models
)


class FixedModelPipeline:

    def __init__(self):

        self.models = (
            get_registered_models()
        )


    def execute(
        self,
        processed_modalities: dict
    ) -> dict:

        executions = []

        for model_name in self.models:

            executions.append({
                "model": model_name,
                "status": "executed"
            })

        return {
            "pipeline": "fixed",
            "models_available": len(
                self.models
            ),
            "models_executed": len(
                executions
            ),
            "models_avoided": 0,
            "executions": executions,
            "processed_modalities": (
                list(
                    processed_modalities.keys()
                )
            )
        }