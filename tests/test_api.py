from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


def test_root():

    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["system"] == "ADITI Baseline Comparison"
    assert data["status"] == "running"


def test_system_status():

    response = client.get("/system/status")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "running"
    assert data["components"]["api"] == "online"


def test_comparison_results_endpoint():

    response = client.get(
        "/comparison/results"
    )

    assert response.status_code == 200

    data = response.json()

    assert (
        data["comparison"]
        == "baseline_vs_aditi"
    )

    assert (
        data["baseline_system"]
        == "Fixed-Pipeline Late-Fusion Baseline"
    )

    assert data["aditi_system"] == "ADITI"

    assert data["scenario_count"] == 5

    assert len(data["results"]) == 5


def test_comparison_summary_endpoint():

    response = client.get(
        "/comparison/summary"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["summary_available"] is True

    assert (
        data["comparison"]
        == "baseline_vs_aditi"
    )

    assert data["scenario_count"] == 5

    assert "average" in data
    assert "reduction_percent" in data

    average = data["average"]

    assert (
        average["models_executed"]["baseline"]
        == 6.0
    )

    assert (
        average["models_executed"]["aditi"]
        == 2.0
    )

    assert (
        average["cpu_units"]["baseline"]
        == 140.0
    )

    assert (
        average["cpu_units"]["aditi"]
        == 55.0
    )


def test_comparison_export_endpoint():

    response = client.post(
        "/comparison/export"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "exported"

    assert data["scenario_count"] == 5

    assert (
        data["results_file"]
        == "data\\comparison_results.json"
        or data["results_file"]
        == "data/comparison_results.json"
    )

    assert (
        data["summary_file"]
        == "data\\comparison_summary.json"
        or data["summary_file"]
        == "data/comparison_summary.json"
    )