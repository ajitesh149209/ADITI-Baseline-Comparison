import { useEffect, useState } from "react";

import {
    getComparisonResults,
    getComparisonSummary,
    exportComparison
} from "../services/comparisonApi";


function ComparisonDashboard() {

    const [summary, setSummary] = useState(null);

    const [
        comparisonResults,
        setComparisonResults
    ] = useState(null);

    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [exporting, setExporting] = useState(false);
    const [exportMessage, setExportMessage] = useState("");


    useEffect(() => {

        async function loadComparison() {

            try {

                setLoading(true);
                setError(null);

                const [
                    summaryData,
                    resultsData
                ] = await Promise.all([
                    getComparisonSummary(),
                    getComparisonResults()
                ]);

                setSummary(summaryData);
                setComparisonResults(resultsData);

            } catch (err) {

                console.error(
                    "Comparison loading error:",
                    err
                );

                setError(
                    "Unable to load comparison data."
                );

            } finally {

                setLoading(false);
            }
        }

        loadComparison();

    }, []);


async function handleExport() {

    try {

        setExporting(true);
        setExportMessage("");

        const result =
            await exportComparison();

        setExportMessage(
            "Comparison exported successfully."
        );

    } catch (err) {

        console.error(
            "Comparison export error:",
            err
        );

        setExportMessage(
            "Unable to export comparison."
        );

    } finally {

        setExporting(false);
    }
}


    // -----------------------------------------------------
    // Loading state
    // -----------------------------------------------------

    if (loading) {

        return (

            <div className="comparison-state">

                <h2>
                    Baseline vs ADITI
                </h2>

                <p>
                    Loading comparison data...
                </p>

            </div>
        );
    }


    // -----------------------------------------------------
    // Error state
    // -----------------------------------------------------

    if (error) {

        return (

            <div className="comparison-state">

                <h2>
                    Baseline vs ADITI
                </h2>

                <p>
                    {error}
                </p>

            </div>
        );
    }


    // -----------------------------------------------------
    // Missing summary
    // -----------------------------------------------------

    if (!summary?.summary_available) {

        return (

            <div className="comparison-state">

                <h2>
                    Baseline vs ADITI
                </h2>

                <p>
                    Comparison summary is not available.
                </p>

            </div>
        );
    }


    const average = summary.average;
    const reduction = summary.reduction_percent;

    const scenarios =
        comparisonResults?.results ?? [];


    return (

        <main className="comparison-dashboard">

            {/* =============================================
                HEADER
            ============================================== */}

            <header className="comparison-header">

                <div className="comparison-header-badge">
                    ADITI BENCHMARK
                </div>

                <h1>
                    Baseline vs ADITI
                </h1>

                <p>
                    Fixed-Pipeline Late-Fusion Baseline
                    compared with the ADITI
                    objective-aware architecture.
                </p>

                <div className="scenario-count">

                    Scenarios compared:{" "}

                    <strong>
                        {summary.scenario_count}
                    </strong>

                </div>

                <div className="comparison-actions">

    <button
        className="export-button"
        type="button"
        onClick={handleExport}
        disabled={exporting}
    >

        <span className="export-icon">
            ↗
        </span>

        {exporting
            ? "Exporting..."
            : "Export Comparison"}

    </button>

</div>


{exportMessage && (

    <div className="export-message">
        {exportMessage}
    </div>

)}

            </header>


            {/* =============================================
                OVERALL SUMMARY
            ============================================== */}

            <section className="overall-comparison-section">

                <div className="section-heading">

                    <h2>
                        Overall Comparison
                    </h2>

                    <p>
                        Average benchmark values across
                        all shared evaluation scenarios.
                    </p>

                </div>


                <div className="comparison-cards">

                    <SummaryCard
                        title="Models Executed"
                        baseline={
                            average.models_executed.baseline
                        }
                        aditi={
                            average.models_executed.aditi
                        }
                        reduction={
                            reduction.models_executed
                        }
                    />

                    <SummaryCard
                        title="CPU Units"
                        baseline={
                            average.cpu_units.baseline
                        }
                        aditi={
                            average.cpu_units.aditi
                        }
                        reduction={
                            reduction.cpu_units
                        }
                    />

                    <SummaryCard
                        title="Memory"
                        baseline={
                            `${average.memory_mb.baseline} MB`
                        }
                        aditi={
                            `${average.memory_mb.aditi} MB`
                        }
                        reduction={
                            reduction.memory_mb
                        }
                    />

                    <SummaryCard
                        title="Latency"
                        baseline={
                            `${average.latency_ms.baseline} ms`
                        }
                        aditi={
                            `${average.latency_ms.aditi} ms`
                        }
                        reduction={
                            reduction.latency_ms
                        }
                    />

                    <SummaryCard
                        title="Power Units"
                        baseline={
                            average.power_units.baseline
                        }
                        aditi={
                            average.power_units.aditi
                        }
                        reduction={
                            reduction.power_units
                        }
                    />

                    <SummaryCard
                        title="Average Outputs"
                        baseline={
                            average.output_count.baseline
                        }
                        aditi={
                            average.output_count.aditi
                        }
                        reduction={
                            reduction.output_count
                        }
                    />

                </div>

            </section>


            {/* =============================================
                OVERALL TABLE
            ============================================== */}

            <section className="comparison-table-section">

                <div className="section-heading">

                    <h2>
                        Benchmark Summary
                    </h2>

                    <p>
                        Numerical overview of the average
                        comparison between both systems.
                    </p>

                </div>


                <div className="comparison-table-wrapper">

                    <table className="comparison-table">

                        <thead>

                            <tr>
                                <th>Metric</th>
                                <th>Baseline</th>
                                <th>ADITI</th>
                                <th>Reduction</th>
                            </tr>

                        </thead>


                        <tbody>

                            <ComparisonRow
                                label="Models Executed"
                                baseline={
                                    average
                                        .models_executed
                                        .baseline
                                }
                                aditi={
                                    average
                                        .models_executed
                                        .aditi
                                }
                                reduction={
                                    reduction.models_executed
                                }
                            />

                            <ComparisonRow
                                label="CPU Units"
                                baseline={
                                    average.cpu_units.baseline
                                }
                                aditi={
                                    average.cpu_units.aditi
                                }
                                reduction={
                                    reduction.cpu_units
                                }
                            />

                            <ComparisonRow
                                label="Memory (MB)"
                                baseline={
                                    average.memory_mb.baseline
                                }
                                aditi={
                                    average.memory_mb.aditi
                                }
                                reduction={
                                    reduction.memory_mb
                                }
                            />

                            <ComparisonRow
                                label="Latency (ms)"
                                baseline={
                                    average.latency_ms.baseline
                                }
                                aditi={
                                    average.latency_ms.aditi
                                }
                                reduction={
                                    reduction.latency_ms
                                }
                            />

                            <ComparisonRow
                                label="Power Units"
                                baseline={
                                    average.power_units.baseline
                                }
                                aditi={
                                    average.power_units.aditi
                                }
                                reduction={
                                    reduction.power_units
                                }
                            />

                            <ComparisonRow
                                label="Average Outputs"
                                baseline={
                                    average.output_count.baseline
                                }
                                aditi={
                                    average.output_count.aditi
                                }
                                reduction={
                                    reduction.output_count
                                }
                            />

                        </tbody>

                    </table>

                </div>

            </section>


            {/* =============================================
                SCENARIO COMPARISON
            ============================================== */}

            <section className="scenario-comparison-section">

                <div className="section-heading">

                    <h2>
                        Scenario-by-Scenario Comparison
                    </h2>

                    <p>
                        Detailed resource and output
                        comparison across scenarios shared
                        by both systems.
                    </p>

                </div>


                {scenarios.length > 0 ? (

                    <div className="scenario-grid">

                        {scenarios.map(
                            (item) => (

                                <ScenarioCard
                                    key={item.scenario}
                                    item={item}
                                />

                            )
                        )}

                    </div>

                ) : (

                    <div className="no-scenarios">

                        No scenario comparison data
                        is available.

                    </div>
                )}

            </section>


            {/* =============================================
                BENCHMARK NOTE
            ============================================== */}

            <footer className="comparison-note">

                <strong>
                    Benchmark note:
                </strong>{" "}

                Resource values are model-estimated
                benchmark values and are not physical
                hardware measurements.

            </footer>

        </main>
    );
}


// =========================================================
// SUMMARY CARD
// =========================================================

function SummaryCard({
    title,
    baseline,
    aditi,
    reduction
}) {

    const baselineNumber =
        parseFloat(baseline) || 0;

    const aditiNumber =
        parseFloat(aditi) || 0;

    const baselineWidth =
        baselineNumber > 0
            ? 100
            : 0;

    const aditiWidth =
        baselineNumber > 0
            ? Math.min(
                (
                    aditiNumber
                    / baselineNumber
                ) * 100,
                100
            )
            : 0;


    return (

        <div className="summary-card">

            <h3>
                {title}
            </h3>


            <div className="summary-values">

                <div className="summary-system">

                    <span className="summary-label">
                        Baseline
                    </span>

                    <strong>
                        {baseline}
                    </strong>

                </div>


                <div className="summary-system">

                    <span className="summary-label">
                        ADITI
                    </span>

                    <strong>
                        {aditi}
                    </strong>

                </div>

            </div>


            <div className="comparison-bars">

                <div className="bar-row">

                    <div className="bar-label">
                        Baseline
                    </div>

                    <div className="bar-track">

                        <div
                            className="bar-fill baseline-bar"
                            style={{
                                width:
                                    `${baselineWidth}%`
                            }}
                        />

                    </div>

                </div>


                <div className="bar-row">

                    <div className="bar-label">
                        ADITI
                    </div>

                    <div className="bar-track">

                        <div
                            className="bar-fill aditi-bar"
                            style={{
                                width:
                                    `${aditiWidth}%`
                            }}
                        />

                    </div>

                </div>

            </div>


            <div className="reduction-value">

                <span>
                    Reduction
                </span>

                <strong>
                    {formatNumber(reduction)}%
                </strong>

            </div>

        </div>
    );
}


// =========================================================
// INDIVIDUAL SCENARIO METRIC
// =========================================================

function ScenarioMetric({ metric }) {

    return (

        <div className="scenario-metric">

            <h4>
                {metric.label}
            </h4>


            <div className="metric-comparison">

                <div>

                    <span>
                        Baseline
                    </span>

                    <strong>
                        {metric.baseline}
                        {metric.suffix}
                    </strong>

                </div>


                <div>

                    <span>
                        ADITI
                    </span>

                    <strong>
                        {metric.aditi}
                        {metric.suffix}
                    </strong>

                </div>

            </div>


            <div className="metric-reduction">

                Difference:{" "}

                {metric.difference}
                {metric.suffix}

            </div>

        </div>
    );
}

function ScenarioCard({ item }) {

    const [expanded, setExpanded] =
        useState(false);

    const scenarioName =
        formatScenarioName(item.scenario);


    const metrics = [
        {
            label: "Models Executed",
            baseline:
                item.baseline.models_executed,
            aditi:
                item.aditi.models_executed,
            difference:
                item.difference.models_executed,
            suffix: ""
        },
        {
            label: "CPU Units",
            baseline:
                item.baseline.estimated_cpu_units,
            aditi:
                item.aditi.estimated_cpu_units,
            difference:
                item.difference.cpu_units,
            suffix: ""
        },
        {
            label: "Memory",
            baseline:
                item.baseline.estimated_memory_mb,
            aditi:
                item.aditi.estimated_memory_mb,
            difference:
                item.difference.memory_mb,
            suffix: " MB"
        },
        {
            label: "Latency",
            baseline:
                item.baseline.estimated_latency_ms,
            aditi:
                item.aditi.estimated_latency_ms,
            difference:
                item.difference.latency_ms,
            suffix: " ms"
        },
        {
            label: "Power Units",
            baseline:
                item.baseline.estimated_power_units,
            aditi:
                item.aditi.estimated_power_units,
            difference:
                item.difference.power_units,
            suffix: ""
        },
        {
            label: "Outputs Generated",
            baseline:
                item.baseline.output_count,
            aditi:
                item.aditi.output_count,
            difference:
                item.difference.output_count,
            suffix: ""
        }
    ];


    return (

        <article
            className={
                expanded
                    ? "scenario-card scenario-card-expanded"
                    : "scenario-card"
            }
        >

            <div className="scenario-card-header">

                <div>

                    <span className="scenario-card-label">
                        SCENARIO
                    </span>

                    <h3>
                        {scenarioName}
                    </h3>

                </div>

                <span className="scenario-status">
                    Compared
                </span>

            </div>


            {/* Quick overview */}

            <div className="scenario-quick-stats">

                <QuickStat
                    label="Models"
                    baseline={
                        item.baseline.models_executed
                    }
                    aditi={
                        item.aditi.models_executed
                    }
                />

                <QuickStat
                    label="Latency"
                    baseline={
                        `${item.baseline
                            .estimated_latency_ms} ms`
                    }
                    aditi={
                        `${item.aditi
                            .estimated_latency_ms} ms`
                    }
                />

                <QuickStat
                    label="Outputs"
                    baseline={
                        item.baseline.output_count
                    }
                    aditi={
                        item.aditi.output_count
                    }
                />

            </div>


            <button
                className="scenario-toggle"
                type="button"
                onClick={() =>
                    setExpanded(
                        (current) => !current
                    )
                }
            >

                {expanded
                    ? "Hide Details"
                    : "View Details"}

                <span>
                    {expanded ? "▲" : "▼"}
                </span>

            </button>


            {expanded && (

                <div className="scenario-details">

                    <div className="scenario-metrics">

                        {metrics.map(
                            (metric) => (

                                <ScenarioMetric
                                    key={metric.label}
                                    metric={metric}
                                />

                            )
                        )}

                    </div>

                </div>

            )}

        </article>
    );
}

function QuickStat({
    label,
    baseline,
    aditi
}) {

    return (

        <div className="quick-stat">

            <span className="quick-stat-title">
                {label}
            </span>

            <div className="quick-stat-values">

                <div>

                    <small>
                        Baseline
                    </small>

                    <strong>
                        {baseline}
                    </strong>

                </div>

                <span className="quick-stat-arrow">
                    →
                </span>

                <div>

                    <small>
                        ADITI
                    </small>

                    <strong>
                        {aditi}
                    </strong>

                </div>

            </div>

        </div>
    );
}


// =========================================================
// SUMMARY TABLE ROW
// =========================================================

function ComparisonRow({
    label,
    baseline,
    aditi,
    reduction
}) {

    return (

        <tr>

            <td>
                {label}
            </td>

            <td>
                {baseline}
            </td>

            <td>
                {aditi}
            </td>

            <td>
                {formatNumber(reduction)}%
            </td>

        </tr>
    );
}


// =========================================================
// HELPERS
// =========================================================

function formatScenarioName(scenario) {

    if (!scenario) {
        return "Unknown Scenario";
    }

    return scenario
        .split("_")
        .map(
            (word) =>
                word.charAt(0).toUpperCase()
                + word.slice(1)
        )
        .join(" ");
}


function formatNumber(value) {

    if (
        value === null
        || value === undefined
        || Number.isNaN(Number(value))
    ) {
        return 0;
    }

    return Number(
        Number(value).toFixed(2)
    );
}


export default ComparisonDashboard;