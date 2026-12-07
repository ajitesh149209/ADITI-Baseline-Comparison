class VisionProcessor:

    def process(self, camera_data: dict) -> dict:

        objects = camera_data.get(
            "objects",
            []
        )

        processed_objects = []

        for item in objects:

            processed_objects.append({
                "object": item.get(
                    "object"
                ),
                "confidence": item.get(
                    "confidence",
                    0.0
                ),
                "distance": item.get(
                    "distance"
                ),
                "direction": item.get(
                    "direction"
                ),
                "text": item.get(
                    "text"
                )
            })

        return {
            "modality": "camera",
            "processor": "vision",
            "available": True,
            "object_count": len(
                processed_objects
            ),
            "objects": processed_objects
        }