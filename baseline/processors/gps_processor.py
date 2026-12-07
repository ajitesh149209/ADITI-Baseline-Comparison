class GPSProcessor:

    def process(
        self,
        gps_data: dict
    ) -> dict:

        latitude = gps_data.get(
            "latitude"
        )

        longitude = gps_data.get(
            "longitude"
        )

        accuracy = gps_data.get(
            "accuracy_meters"
        )

        available = (
            latitude is not None
            and longitude is not None
        )

        return {
            "modality": "gps",
            "processor": "location",
            "available": available,
            "latitude": latitude,
            "longitude": longitude,
            "accuracy_meters": accuracy
        }