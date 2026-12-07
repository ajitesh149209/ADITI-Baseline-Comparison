
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from baseline.benchmark_exporter import (
    BaselineBenchmarkExporter
)

from baseline.benchmark_summary import (
    BaselineBenchmarkSummary
)

from comparison.comparison_engine import (
    ComparisonEngine
)

from comparison.comparison_exporter import (
    ComparisonExporter
)


# ---------------------------------------------------------
# FastAPI Application
# ---------------------------------------------------------

app = FastAPI(
    title="ADITI Baseline Comparison API",
    description=(
        "Standalone API for the Fixed-Pipeline Late-Fusion "
        "Baseline and ADITI comparison system."
    ),
    version="1.0.0"
)


# ---------------------------------------------------------
# Baseline Components
# ---------------------------------------------------------

benchmark_exporter = BaselineBenchmarkExporter()
benchmark_summary = BaselineBenchmarkSummary()
comparison_engine = (
    ComparisonEngine()
)
comparison_exporter = (
    ComparisonExporter()
)


# ---------------------------------------------------------
# CORS
# ---------------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
        "https://aditi-baseline-comparison.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------
# Root
# ---------------------------------------------------------

@app.get("/")
def root():

    return {
        "system": "ADITI Baseline Comparison",
        "status": "running",
        "version": "1.0.0"
    }


# ---------------------------------------------------------
# System Status
# ---------------------------------------------------------

@app.get("/system/status")
def system_status():

    return {
        "system": "ADITI Baseline Comparison",
        "status": "running",
        "components": {
            "api": "online",
            "baseline": "online",
            "late_fusion": "online",
            "comparison_engine": "not_initialized",
            "aditi_client": "not_initialized",
            "evaluation": "online"
        }
    }


# ---------------------------------------------------------
# Baseline Benchmark
# ---------------------------------------------------------

@app.get("/benchmark/baseline")
def get_baseline_benchmark():

    benchmark = (
        benchmark_exporter.build_benchmark()
    )

    return benchmark


# ---------------------------------------------------------
# Baseline Benchmark Summary
# ---------------------------------------------------------

@app.get("/benchmark/baseline/summary")
def get_baseline_benchmark_summary():

    summary = (
        benchmark_summary.build_summary()
    )

    return summary


# ---------------------------------------------------------
# Baseline vs ADITI Comparison
# ---------------------------------------------------------

@app.get("/comparison/results")
def get_comparison_results():

    comparison = (
        comparison_engine.compare_all()
    )

    return comparison


@app.get("/comparison/summary")
def get_comparison_summary():

    summary = (
        comparison_engine.build_summary()
    )

    return summary


# ---------------------------------------------------------
# Comparison Export
# ---------------------------------------------------------

@app.post("/comparison/export")
def export_comparison():

    result = (
        comparison_exporter.export()
    )

    return result
