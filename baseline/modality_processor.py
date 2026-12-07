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


class ModalityProcessor:

    def __init__(self):

        self.vision_processor = (
            VisionProcessor()
        )

        self.imu_processor = (
            IMUProcessor()
        )

        self.gps_processor = (
            GPSProcessor()
        )

        self.audio_processor = (
            AudioProcessor()
        )


    def process(self, inputs: dict) -> dict:

        camera_result = (
            self.vision_processor.process(
                inputs.get(
                    "camera",
                    {}
                )
            )
        )

        imu_result = (
            self.imu_processor.process(
                inputs.get(
                    "imu",
                    {}
                )
            )
        )

        gps_result = (
            self.gps_processor.process(
                inputs.get(
                    "gps",
                    {}
                )
            )
        )

        audio_result = (
            self.audio_processor.process(
                inputs.get(
                    "audio",
                    {}
                )
            )
        )

        return {
            "camera": camera_result,
            "imu": imu_result,
            "gps": gps_result,
            "audio": audio_result
        }