class BaselineDecisionLayer:

    def decide(
        self,
        fused_result: dict
    ) -> dict:

        objects = fused_result.get(
            "objects",
            []
        )

        movement = fused_result.get(
            "movement"
        )

        heading = fused_result.get(
            "heading"
        )

        location = fused_result.get(
            "location",
            {}
        )

        speech = fused_result.get(
            "speech",
            {}
        )

        decisions = []

        # -------------------------------------------------
        # Visual information
        # -------------------------------------------------

        for item in objects:

            object_name = item.get(
                "object",
                "unknown"
            )

            distance = item.get(
                "distance"
            )

            direction = item.get(
                "direction"
            )

            text = item.get(
                "text"
            )

            decisions.append({
                "source": "vision",
                "type": "object_information",
                "object": object_name,
                "distance": distance,
                "direction": direction
            })

            if text:

                decisions.append({
                    "source": "vision",
                    "type": "text_information",
                    "text": text
                })

        # -------------------------------------------------
        # Motion information
        # -------------------------------------------------

        if movement is not None:

            decisions.append({
                "source": "imu",
                "type": "motion_information",
                "movement": movement,
                "heading": heading
            })

        # -------------------------------------------------
        # Location information
        # -------------------------------------------------

        latitude = location.get(
            "latitude"
        )

        longitude = location.get(
            "longitude"
        )

        if (
            latitude is not None
            and longitude is not None
        ):

            decisions.append({
                "source": "gps",
                "type": "location_information",
                "latitude": latitude,
                "longitude": longitude
            })

        # -------------------------------------------------
        # Speech information
        # -------------------------------------------------

        if speech.get(
            "has_speech",
            False
        ):

            decisions.append({
                "source": "audio",
                "type": "speech_information",
                "transcript": speech.get(
                    "transcript",
                    ""
                )
            })

        return {
            "decision_type": "fixed_rule",
            "decisions": decisions,
            "decision_count": len(
                decisions
            )
        }