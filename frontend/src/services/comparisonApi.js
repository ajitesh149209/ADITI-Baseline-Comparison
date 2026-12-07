const API_BASE_URL = (
    import.meta.env.VITE_API_BASE_URL ||
    "http://127.0.0.1:8000"
).replace(/\/$/, "");


export async function getComparisonResults() {

    const response = await fetch(
        `${API_BASE_URL}/comparison/results`
    );

    if (!response.ok) {
        throw new Error(
            "Failed to load comparison results."
        );
    }

    return response.json();
}


export async function getComparisonSummary() {

    const response = await fetch(
        `${API_BASE_URL}/comparison/summary`
    );

    if (!response.ok) {
        throw new Error(
            "Failed to load comparison summary."
        );
    }

    return response.json();
}


export async function exportComparison() {

    const response = await fetch(
        `${API_BASE_URL}/comparison/export`,
        {
            method: "POST"
        }
    );

    if (!response.ok) {
        throw new Error(
            "Failed to export comparison."
        );
    }

    return response.json();
}