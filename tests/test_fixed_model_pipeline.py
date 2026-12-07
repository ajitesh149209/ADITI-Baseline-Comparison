from baseline.dataset_loader import (
    load_scenario
)

from baseline.modality_processor import (
    ModalityProcessor
)

from baseline.fixed_model_pipeline import (
    FixedModelPipeline
)

from baseline.model_registry import (
    get_registered_models
)


def test_model_registry():

    models = get_registered_models()

    assert len(models) == 6

    assert "object_detection" in models
    assert "ocr" in models
    assert "speech_recognition" in models
    assert "text_to_speech" in models
    assert "navigation" in models
    assert "scene_description" in models


def test_fixed_pipeline_executes_all_models():

    scenario = load_scenario(
        "text_reading"
    )

    modality_processor = (
        ModalityProcessor()
    )

    processed = (
        modality_processor.process(
            scenario["inputs"]
        )
    )

    pipeline = FixedModelPipeline()

    result = pipeline.execute(
        processed
    )

    assert result["pipeline"] == "fixed"

    assert (
        result["models_available"]
        == 6
    )

    assert (
        result["models_executed"]
        == 6
    )

    assert (
        result["models_avoided"]
        == 0
    )


def test_pipeline_contains_all_modalities():

    scenario = load_scenario(
        "general_assistance"
    )

    modality_processor = (
        ModalityProcessor()
    )

    processed = (
        modality_processor.process(
            scenario["inputs"]
        )
    )

    pipeline = FixedModelPipeline()

    result = pipeline.execute(
        processed
    )

    modalities = set(
        result["processed_modalities"]
    )

    assert modalities == {
        "camera",
        "imu",
        "gps",
        "audio"
    }


def test_execution_records():

    scenario = load_scenario(
        "obstacle"
    )

    processed = (
        ModalityProcessor().process(
            scenario["inputs"]
        )
    )

    result = (
        FixedModelPipeline().execute(
            processed
        )
    )

    assert (
        len(result["executions"])
        == 6
    )

    for execution in result["executions"]:

        assert (
            execution["status"]
            == "executed"
        )