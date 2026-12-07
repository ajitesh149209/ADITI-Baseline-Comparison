import json
from pathlib import Path
from datetime import datetime, timezone

from comparison.comparison_engine import (
    ComparisonEngine
)


class ComparisonExporter:

    def __init__(self):

        self.engine = ComparisonEngine()

        self.output_directory = Path(
            "data"
        )

        self.results_file = (
            self.output_directory
            / "comparison_results.json"
        )

        self.summary_file = (
            self.output_directory
            / "comparison_summary.json"
        )


    def export(self) -> dict:

        comparison = (
            self.engine.compare_all()
        )

        summary = (
            self.engine.build_summary()
        )

        generated_at = (
            datetime.now(
                timezone.utc
            ).isoformat()
        )

        comparison_export = {
            "generated_at": generated_at,
            **comparison
        }

        summary_export = {
            "generated_at": generated_at,
            **summary
        }

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        with self.results_file.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                comparison_export,
                file,
                indent=4
            )

        with self.summary_file.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                summary_export,
                file,
                indent=4
            )

        return {
            "status": "exported",

            "results_file":
                str(self.results_file),

            "summary_file":
                str(self.summary_file),

            "scenario_count":
                comparison.get(
                    "scenario_count",
                    0
                )
        }