import json
from pathlib import Path


DATASET_DIRECTORY = (
    Path(__file__).resolve().parent.parent
    / "datasets"
)


def load_scenario(scenario_name: str) -> dict:

    file_path = (
        DATASET_DIRECTORY
        / f"{scenario_name}.json"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Benchmark scenario not found: {scenario_name}"
        )

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def get_available_scenarios() -> list[str]:

    return sorted(
        file.stem
        for file in DATASET_DIRECTORY.glob("*.json")
    )