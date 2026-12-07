class BaselineOutputLayer:

    def generate(
        self,
        decision_result: dict
    ) -> dict:

        decisions = decision_result.get(
            "decisions",
            []
        )

        outputs = []

        audio = []
        haptic = []
        visual = []

        for decision in decisions:

            decision_type = decision.get(
                "type"
            )

            # ---------------------------------------------
            # Object information
            # ---------------------------------------------

            if decision_type == "object_information":

                object_name = decision.get(
                    "object",
                    "unknown"
                )

                distance = decision.get(
                    "distance"
                )

                direction = decision.get(
                    "direction"
                )

                message = (
                    f"{object_name} detected"
                )

                if direction:

                    message += (
                        f" {direction}"
                    )

                if distance is not None:

                    message += (
                        f" at {distance} meters"
                    )

                output = {
                    "source": "vision",
                    "output_type": "audio",
                    "message": message
                }

                outputs.append(output)
                audio.append(output)

            # ---------------------------------------------
            # Text information
            # ---------------------------------------------

            elif decision_type == "text_information":

                text = decision.get(
                    "text",
                    ""
                )

                output = {
                    "source": "vision",
                    "output_type": "audio",
                    "message": (
                        f"Text detected: {text}"
                    )
                }

                outputs.append(output)
                audio.append(output)

            # ---------------------------------------------
            # Motion information
            # ---------------------------------------------

            elif decision_type == "motion_information":

                movement = decision.get(
                    "movement"
                )

                heading = decision.get(
                    "heading"
                )

                output = {
                    "source": "imu",
                    "output_type": "visual",
                    "message": (
                        f"Movement: {movement}, "
                        f"heading: {heading}"
                    )
                }

                outputs.append(output)
                visual.append(output)

            # ---------------------------------------------
            # Location information
            # ---------------------------------------------

            elif decision_type == "location_information":

                latitude = decision.get(
                    "latitude"
                )

                longitude = decision.get(
                    "longitude"
                )

                output = {
                    "source": "gps",
                    "output_type": "visual",
                    "message": (
                        f"Location: "
                        f"{latitude}, {longitude}"
                    )
                }

                outputs.append(output)
                visual.append(output)

            # ---------------------------------------------
            # Speech information
            # ---------------------------------------------

            elif decision_type == "speech_information":

                transcript = decision.get(
                    "transcript",
                    ""
                )

                output = {
                    "source": "audio",
                    "output_type": "visual",
                    "message": (
                        f"Speech: {transcript}"
                    )
                }

                outputs.append(output)
                visual.append(output)

        return {
            "output_strategy": "fixed_rule",

            "outputs": outputs,

            "audio": audio,
            "haptic": haptic,
            "visual": visual,

            "output_count": len(
                outputs
            ),

            "audio_count": len(
                audio
            ),

            "haptic_count": len(
                haptic
            ),

            "visual_count": len(
                visual
            )
        }