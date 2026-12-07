class IMUProcessor:

    def process(self, imu_data: dict) -> dict:

        movement = imu_data.get(
            "movement"
        )

        heading = imu_data.get(
            "heading"
        )

        orientation = imu_data.get(
            "orientation"
        )

        return {
            "modality": "imu",
            "processor": "motion",
            "available": True,
            "movement": movement,
            "heading": heading,
            "orientation": orientation
        }