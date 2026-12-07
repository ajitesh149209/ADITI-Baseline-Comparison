from baseline.dataset_loader import (
    load_scenario
)

from baseline.modality_processor import (
    ModalityProcessor
)

from baseline.late_fusion import (
    LateFusionEngine
)

from baseline.baseline_pipeline import (
    BaselinePipeline
)


def test_late_fusion():

    scenario = load_scenario(
        "obstacle"
    )

    processed = (
        ModalityProcessor().process(
            scenario["inputs"]
        )
    )

    result = (
        LateFusionEngine().fuse(
            processed
        )
    )

    assert (
        result["fusion_type"]
        == "late_fusion"
    )

    assert (
        result["modality_count"]
        == 4
    )

    assert set(
        result["modalities_fused"]
    ) == {
        "camera",
        "imu",
        "gps",
        "audio"
    }


def test_fusion_preserves_object():

    scenario = load_scenario(
        "obstacle"
    )

    processed = (
        ModalityProcessor().process(
            scenario["inputs"]
        )
    )

    result = (
        LateFusionEngine().fuse(
            processed
        )
    )

    assert len(
        result["objects"]
    ) == 1

    assert (
        result["objects"][0]["object"]
        == "chair"
    )

    assert (
        result["objects"][0]["distance"]
        == 1.5
    )


def test_fusion_preserves_motion():

    scenario = load_scenario(
        "navigation"
    )

    processed = (
        ModalityProcessor().process(
            scenario["inputs"]
        )
    )

    result = (
        LateFusionEngine().fuse(
            processed
        )
    )

    assert (
        result["movement"]
        == "walking"
    )

    assert (
        result["heading"]
        == 90
    )


def test_fusion_preserves_speech():

    scenario = load_scenario(
        "text_reading"
    )

    processed = (
        ModalityProcessor().process(
            scenario["inputs"]
        )
    )

    result = (
        LateFusionEngine().fuse(
            processed
        )
    )

    assert (
        result["speech"]["has_speech"]
        is True
    )

    assert (
        result["speech"]["transcript"]
        == "Read the sign"
    )


def test_complete_baseline_pipeline():

    scenario = load_scenario(
        "general_assistance"
    )

    pipeline = BaselinePipeline()

    result = pipeline.run(
        scenario
    )

    assert (
        result["scenario"]
        == "general_assistance"
    )

    assert (
        result["fusion"]["fusion_type"]
        == "late_fusion"
    )

    assert (
        result["model_execution"]
        ["models_executed"]
        == 6
    )

    assert (
        result["fusion"]
        ["modality_count"]
        == 4
    )