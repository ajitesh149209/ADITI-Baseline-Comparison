MODEL_REGISTRY = {
    "object_detection": {
        "category": "vision",
        "description": "Detects objects in visual input"
    },

    "ocr": {
        "category": "vision",
        "description": "Extracts text from visual input"
    },

    "speech_recognition": {
        "category": "audio",
        "description": "Processes spoken input"
    },

    "text_to_speech": {
        "category": "output",
        "description": "Converts generated feedback to speech"
    },

    "navigation": {
        "category": "navigation",
        "description": "Processes movement and location information"
    },

    "scene_description": {
        "category": "vision",
        "description": "Produces general environmental information"
    }
}


def get_registered_models() -> list[str]:

    return list(
        MODEL_REGISTRY.keys()
    )