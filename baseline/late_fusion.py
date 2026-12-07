class LateFusionEngine:

    def fuse(
        self,
        processed_modalities: dict
    ) -> dict:

        camera = processed_modalities.get(
            "camera",
            {}
        )

        imu = processed_modalities.get(
            "imu",
            {}
        )

        gps = processed_modalities.get(
            "gps",
            {}
        )

        audio = processed_modalities.get(
            "audio",
            {}
        )

        objects = camera.get(
            "objects",
            []
        )

        movement = imu.get(
            "movement"
        )

        heading = imu.get(
            "heading"
        )

        location = {
            "latitude": gps.get(
                "latitude"
            ),
            "longitude": gps.get(
                "longitude"
            ),
            "accuracy_meters": gps.get(
                "accuracy_meters"
            )
        }

        transcript = audio.get(
            "transcript",
            ""
        )

        has_speech = audio.get(
            "has_speech",
            False
        )

        available_modalities = []
        unavailable_modalities = []

        for (
            modality_name,
            modality_data
        ) in processed_modalities.items():

            if modality_data.get(
                "available",
                False
            ):
                available_modalities.append(
                    modality_name
                )

            else:
                unavailable_modalities.append(
                    modality_name
                )

        return {
            "fusion_type": "late_fusion",

            "objects": objects,

            "movement": movement,

            "heading": heading,

            "location": location,

            "speech": {
                "transcript": transcript,
                "has_speech": has_speech
            },

            "modalities_fused": [
                "camera",
                "imu",
                "gps",
                "audio"
            ],

            "modality_count": 4,

            "available_modalities":
                available_modalities,

            "unavailable_modalities":
                unavailable_modalities
        }