from baseline.dataset_loader import (
    load_scenario
)

from baseline.processors.vision_processor import (
    VisionProcessor
)

from baseline.processors.imu_processor import (
    IMUProcessor
)

from baseline.processors.gps_processor import (
    GPSProcessor
)

from baseline.processors.audio_processor import (
    AudioProcessor
)

from baseline.modality_processor import (
    ModalityProcessor
)


def test_vision_processor():

    scenario = load_scenario(
        "obstacle"
    )

    camera = scenario["inputs"]["camera"]

    processor = VisionProcessor()

    result = processor.process(
        camera
    )

    assert result["modality"] == "camera"
    assert result["available"] is True
    assert result["object_count"] == 1

    assert (
        result["objects"][0]["object"]
        == "chair"
    )


def test_imu_processor():

    scenario = load_scenario(
        "navigation"
    )

    imu = scenario["inputs"]["imu"]

    processor = IMUProcessor()

    result = processor.process(
        imu
    )

    assert result["modality"] == "imu"
    assert result["movement"] == "walking"
    assert result["heading"] == 90


def test_gps_processor():

    scenario = load_scenario(
        "navigation"
    )

    gps = scenario["inputs"]["gps"]

    processor = GPSProcessor()

    result = processor.process(
        gps
    )

    assert result["modality"] == "gps"

    assert result["latitude"] is not None
    assert result["longitude"] is not None

    assert (
        result["accuracy_meters"]
        == 4.0
    )


def test_audio_processor_with_speech():

    scenario = load_scenario(
        "text_reading"
    )

    audio = scenario["inputs"]["audio"]

    processor = AudioProcessor()

    result = processor.process(
        audio
    )

    assert result["modality"] == "audio"
    assert result["has_speech"] is True

    assert (
        result["transcript"]
        == "Read the sign"
    )


def test_audio_processor_without_speech():

    scenario = load_scenario(
        "obstacle"
    )

    audio = scenario["inputs"]["audio"]

    processor = AudioProcessor()

    result = processor.process(
        audio
    )

    assert result["has_speech"] is False


def test_all_modalities_processed():

    scenario = load_scenario(
        "general_assistance"
    )

    processor = ModalityProcessor()

    result = processor.process(
        scenario["inputs"]
    )

    assert "camera" in result
    assert "imu" in result
    assert "gps" in result
    assert "audio" in result

    assert (
        result["camera"]["available"]
        is True
    )

    assert (
        result["imu"]["available"]
        is True
    )

    assert (
        result["gps"]["available"]
        is True
    )

    assert (
        result["audio"]["available"]
        is True
    )