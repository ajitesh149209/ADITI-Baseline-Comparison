# ADITI — Baseline Comparison Framework

## Artificially Driven Data, Information and Tech Integration

ADITI is an objective-aware multimodal processing
architecture designed to evaluate incoming information,
determine what is relevant to the current objective,
suppress unnecessary processing and select appropriate
feedback.

This repository contains the experimental comparison
framework used to compare ADITI with a defined
Fixed-Pipeline Late-Fusion Baseline.


---

## 1. Project Objective

The purpose of this project is to investigate whether an
objective-aware selective-processing architecture can
reduce unnecessary processing and feedback compared with
a fixed-processing reference system.

The comparison evaluates:

- models executed
- modeled CPU usage
- modeled memory usage
- modeled latency
- modeled power usage
- generated feedback outputs


---

## 2. Systems Compared

### Fixed-Pipeline Late-Fusion Baseline

The baseline represents a fixed-processing reference
architecture.

Its simplified pipeline is:

    Input
      |
      v
    Modality Processing
      |
      v
    Fixed Model Pipeline
      |
      v
    Late Fusion
      |
      v
    Decision Layer
      |
      v
    Output Layer


The benchmark baseline executes all six available models.


### ADITI

ADITI uses an objective-aware selective-processing
approach.

Its simplified architecture is:

    Multimodal Input
          |
          v
    Context / Objective
          |
          v
    Relevance Evaluation
          |
          v
    Selective Processing
          |
          v
    Fusion
          |
          v
    Decision / Suppression
          |
          v
    Output Selection
          |
          v
    Feedback


---

## 3. Shared Evaluation Scenarios

The direct Baseline-vs-ADITI comparison contains five
shared scenarios:

1. General Assistance
2. Navigation
3. Object Identification
4. Obstacle
5. Text Reading

Only scenarios available in both comparison datasets are
included in the direct comparison.


---

## 4. Current Benchmark Summary

| Metric | Baseline | ADITI | Reduction |
|---|---:|---:|---:|
| Models Executed | 6.0 | 2.0 | 66.67% |
| CPU Units | 140.0 | 55.0 | 60.71% |
| Memory | 1400 MB | 550 MB | 60.71% |
| Latency | 800 ms | 270 ms | 66.25% |
| Power Units | 15.0 | 6.0 | 60.00% |
| Average Outputs | 4.0 | 1.6 | 60.00% |

These are results from the defined software benchmark.

CPU, memory, latency and power values are model-estimated
benchmark values and are not physical hardware
measurements.


---

## 5. Technology Stack

### Backend

- Python
- FastAPI
- Uvicorn
- pytest

### Frontend

- React
- Vite
- JavaScript
- CSS

### Data

- JSON

### Communication

- REST-style HTTP API


---

## 6. Project Structure

```text
ADITI - Baseline Comparison/
│
├── backend/
│   └── FastAPI application
│
├── baseline/
│   ├── fixed processing pipeline
│   ├── modality processing
│   ├── late fusion
│   ├── decision layer
│   ├── output layer
│   ├── resource instrumentation
│   └── evaluation
│
├── comparison/
│   ├── ADITI result adapter
│   ├── comparison engine
│   └── comparison exporter
│
├── data/
│   ├── baseline benchmark
│   ├── ADITI experiment results
│   └── exported comparison data
│
├── datasets/
│
├── docs/
│   ├── comparison methodology
│   ├── baseline architecture
│   ├── experimental design
│   ├── experimental results
│   ├── limitations and future validation
│   ├── technical summary
│   └── evidence/
│
├── frontend/
│   └── React comparison dashboard
│
├── tests/
│   └── automated tests
│
├── requirements.txt
└── README.md
```


---

## 7. Data Flow

The comparison framework follows this general flow:

```text
Baseline Benchmark
        |
        |
        v
  Comparison Engine
        ^
        |
        |
Normalized ADITI Results
        ^
        |
   ADITI Adapter
        ^
        |
ADITI Experiment Results

        |
        v

   FastAPI Backend

        |
        v

      REST API

        |
        v

 React Comparison Dashboard
```


---

## 8. Running the Backend

Open a terminal in the project root.

Activate the virtual environment if required.

Then run:

```bash
uvicorn backend.main:app --reload
```

The backend development server normally becomes available
at:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```


---

## 9. Running the Frontend

Open another terminal.

Move into the frontend directory:

```bash
cd frontend
```

Install dependencies if they have not already been
installed:

```bash
npm install
```

Start the Vite development server:

```bash
npm run dev
```

Open the local address displayed by Vite.

Depending on available ports, this may be similar to:

```text
http://localhost:5173
```

or:

```text
http://localhost:5174
```


---

## 10. Running Automated Tests

From the project root, run:

```bash
pytest
```

The test suite verifies major backend, baseline,
comparison and API behaviour.

The exact passing-test count should be taken from the
latest test execution rather than hard-coded into project
claims.


---

## 11. Production Frontend Build

To verify that the React application can build
successfully, run:

```bash
cd frontend
npm run build
```

Vite generates the production frontend files inside:

```text
frontend/dist/
```


---

## 12. Comparison API

The primary comparison endpoints are:

### Scenario Results

```text
GET /comparison/results
```

Returns scenario-by-scenario Baseline-vs-ADITI results.


### Overall Summary

```text
GET /comparison/summary
```

Returns average metrics and percentage reductions.


### Export

```text
POST /comparison/export
```

Exports comparison results for later inspection and
documentation.


---

## 13. Comparison Dashboard

The React dashboard provides:

- overall comparison cards
- Baseline-vs-ADITI values
- visual comparison bars
- percentage reductions
- benchmark summary table
- scenario-by-scenario comparison
- expandable scenario details
- comparison export control


The dashboard obtains its comparison data from the
FastAPI backend rather than manually duplicating the
results in the frontend.


---

## 14. Main Comparison Logic

The comparison engine performs the following process:

```text
Load Baseline Results
        +
Load ADITI Results
        |
        v
Normalize ADITI Data
        |
        v
Match Shared Scenarios
        |
        v
Compare Metrics
        |
        v
Calculate Differences
        |
        v
Calculate Averages
        |
        v
Calculate Percentage Reductions
```


---

## 15. Resource Model

The current baseline reference uses:

```text
Models Executed = 6

CPU Units = 140

Memory = 1400 MB

Latency = 800 ms

Power Units = 15
```

ADITI's comparable modeled resource values are derived
from the resource savings recorded by its experiment
results.

For example:

```text
ADITI CPU Usage
    =
Baseline CPU Reference
    -
ADITI CPU Saving
```

The same principle is applied to memory, latency and
power.


---

## 16. Important Experimental Limitation

The current resource comparison is a software benchmark.

The values for:

- CPU
- memory
- latency
- power

are model-estimated values.

They should not be described as measurements obtained
from physical smart-glasses hardware.

The current project demonstrates software architecture
and benchmark behaviour.

Physical validation remains future work.


---

## 17. Documentation

Detailed project documentation is available in:

```text
docs/
```

Important documents include:

```text
comparison_methodology.md
baseline_architecture.md
experimental_design.md
experimental_results.md
limitations_and_future_validation.md
technical_summary.md
```


---

## 18. Evidence

Implementation evidence is stored in:

```text
docs/evidence/
```

The evidence package can include:

- automated test results
- FastAPI Swagger endpoints
- comparison API response
- overall comparison dashboard
- benchmark summary
- scenario comparison
- expanded scenario details
- successful comparison export


---

## 19. Current Interpretation

Within the defined five-scenario software benchmark,
ADITI demonstrates:

- fewer model executions
- lower modeled CPU requirements
- lower modeled memory requirements
- lower modeled latency
- lower modeled power requirements
- fewer generated feedback outputs

These results demonstrate the intended selective-processing
behaviour of the implemented ADITI architecture under the
current benchmark assumptions.

They do not establish equivalent reductions on physical
hardware.


---

## 20. Future Development

The software project provides a foundation for a future
physical ADITI assistive-glasses prototype.

Future development can integrate:

- camera
- microphone
- IMU
- GPS
- optional depth sensing
- real object detection
- OCR
- text-to-speech
- haptic feedback
- Raspberry Pi or another edge-computing platform
- real resource monitoring
- battery measurements
- real-world testing


This would allow modeled benchmark values to be compared
with measurements from actual hardware.


---

## 21. Project Progression

```text
ADITI Software Architecture
            |
            v
      Minor Simulator
            |
            v
       Evaluation
            |
            v
    Fixed Baseline
            |
            v
 Baseline-vs-ADITI Comparison
            |
            v
      Evidence Package
            |
            v
     Hardware Prototype
            |
            v
     Physical Validation
```


---

## 22. Conclusion

The ADITI Baseline Comparison Framework provides a
structured environment for evaluating ADITI's
objective-aware selective-processing approach against a
defined Fixed-Pipeline Late-Fusion reference.

The project combines:

- baseline simulation
- ADITI experiment data
- normalization
- comparison logic
- resource modeling
- automated testing
- FastAPI
- React visualization
- result export
- technical documentation

The current results provide software-level evidence of
ADITI's intended selective-processing behaviour.

Further hardware experimentation is required to determine
how the modeled resource reductions translate to a
physical assistive-glasses implementation.