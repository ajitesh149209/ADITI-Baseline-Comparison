# ADITI Experimental Results

## 1. Introduction

This document presents the results obtained from the
software benchmark comparing the Fixed-Pipeline
Late-Fusion Baseline with the ADITI objective-aware
processing architecture.

The direct comparison contains five scenarios that are
available in both systems.

The results evaluate:

- models executed
- modeled CPU usage
- modeled memory usage
- modeled latency
- modeled power usage
- generated feedback outputs

The resource values presented in this document are
model-estimated benchmark values and should not be
interpreted as measurements from physical hardware.


## 2. Systems Compared

The experiment compares:

### Baseline

Fixed-Pipeline Late-Fusion Baseline

### Proposed Architecture

ADITI

Artificially Driven Data, Information and Tech Integration


## 3. Number of Scenarios

The direct comparison contains:

    Total Shared Scenarios = 5


The scenarios are:

1. General Assistance
2. Navigation
3. Object Identification
4. Obstacle
5. Text Reading


## 4. Overall Benchmark Results

The average results across the five shared scenarios are:

| Metric | Baseline | ADITI | Reduction |
|---|---:|---:|---:|
| Models Executed | 6.0 | 2.0 | 66.67% |
| CPU Units | 140.0 | 55.0 | 60.71% |
| Memory | 1400 MB | 550 MB | 60.71% |
| Latency | 800 ms | 270 ms | 66.25% |
| Power Units | 15.0 | 6.0 | 60.00% |
| Average Outputs | 4.0 | 1.6 | 60.00% |


## 5. Models Executed

### Baseline

The baseline executes:

    6 models


### ADITI

ADITI executes:

    2 models


### Difference

    6 - 2 = 4 models


### Percentage Reduction

    ((6 - 2) / 6) × 100

    = 66.67%


Within the benchmark model, ADITI therefore executes
approximately 66.67% fewer models than the fixed
baseline.


## 6. CPU Resource Comparison

### Baseline

    140 CPU units


### ADITI

    55 CPU units


### Difference

    140 - 55

    = 85 CPU units


### Percentage Reduction

    (85 / 140) × 100

    = 60.71%


The benchmark therefore represents a 60.71% reduction
in modeled CPU resource usage.


## 7. Memory Comparison

### Baseline

    1400 MB


### ADITI

    550 MB


### Difference

    1400 - 550

    = 850 MB


### Percentage Reduction

    (850 / 1400) × 100

    = 60.71%


The benchmark represents a 60.71% reduction in modeled
memory usage.


## 8. Latency Comparison

### Baseline

    800 ms


### ADITI

    270 ms


### Difference

    800 - 270

    = 530 ms


### Percentage Reduction

    (530 / 800) × 100

    = 66.25%


The benchmark represents a 66.25% reduction in modeled
processing latency.


## 9. Power Comparison

### Baseline

    15 power units


### ADITI

    6 power units


### Difference

    15 - 6

    = 9 power units


### Percentage Reduction

    (9 / 15) × 100

    = 60.00%


The benchmark represents a 60% reduction in modeled
power usage.


## 10. Feedback Output Comparison

The baseline produces an average of:

    4.0 outputs per shared scenario


ADITI produces an average of:

    1.6 outputs per shared scenario


### Difference

    4.0 - 1.6

    = 2.4 outputs


### Percentage Reduction

    (2.4 / 4.0) × 100

    = 60.00%


Within the benchmark, ADITI therefore generates fewer
feedback outputs than the fixed-processing baseline.


# 11. Scenario-by-Scenario Results


## 11.1 General Assistance

### Baseline

    Models Executed: 6

    CPU Units: 140

    Memory: 1400 MB

    Latency: 800 ms

    Power Units: 15

    Outputs: 5


### ADITI

    Models Executed: 2

    CPU Units: 55

    Memory: 550 MB

    Latency: 270 ms

    Power Units: 6

    Outputs: 1


### Difference

    Models: 4

    CPU: 85 units

    Memory: 850 MB

    Latency: 530 ms

    Power: 9 units

    Outputs: 4


The largest output-count difference in this scenario is
caused by the baseline producing five outputs while ADITI
produces one output under the benchmark configuration.


## 11.2 Navigation

### Baseline

    Models Executed: 6

    CPU Units: 140

    Memory: 1400 MB

    Latency: 800 ms

    Power Units: 15

    Outputs: 3


### ADITI

    Models Executed: 2

    CPU Units: 55

    Memory: 550 MB

    Latency: 270 ms

    Power Units: 6

    Outputs: 2


### Difference

    Models: 4

    CPU: 85 units

    Memory: 850 MB

    Latency: 530 ms

    Power: 9 units

    Outputs: 1


In the navigation scenario, ADITI generates two outputs
compared with three outputs from the baseline.


## 11.3 Object Identification

### Baseline

    Models Executed: 6

    CPU Units: 140

    Memory: 1400 MB

    Latency: 800 ms

    Power Units: 15

    Outputs: 4


### ADITI

    Models Executed: 2

    CPU Units: 55

    Memory: 550 MB

    Latency: 270 ms

    Power Units: 6

    Outputs: 2


### Difference

    Models: 4

    CPU: 85 units

    Memory: 850 MB

    Latency: 530 ms

    Power: 9 units

    Outputs: 2


The object-identification scenario therefore shows a
reduction from four generated outputs to two outputs.


## 11.4 Obstacle

### Baseline

    Models Executed: 6

    CPU Units: 140

    Memory: 1400 MB

    Latency: 800 ms

    Power Units: 15

    Outputs: 3


### ADITI

    Models Executed: 2

    CPU Units: 55

    Memory: 550 MB

    Latency: 270 ms

    Power Units: 6

    Outputs: 2


### Difference

    Models: 4

    CPU: 85 units

    Memory: 850 MB

    Latency: 530 ms

    Power: 9 units

    Outputs: 1


The obstacle scenario retains two ADITI outputs while the
baseline produces three outputs.


## 11.5 Text Reading

### Baseline

    Models Executed: 6

    CPU Units: 140

    Memory: 1400 MB

    Latency: 800 ms

    Power Units: 15

    Outputs: 5


### ADITI

    Models Executed: 2

    CPU Units: 55

    Memory: 550 MB

    Latency: 270 ms

    Power Units: 6

    Outputs: 1


### Difference

    Models: 4

    CPU: 85 units

    Memory: 850 MB

    Latency: 530 ms

    Power: 9 units

    Outputs: 4


The text-reading scenario shows one of the largest
feedback-output differences in the comparison.

The baseline produces five outputs while ADITI produces
one output.


# 12. Scenario Output Summary

The scenario output comparison can be summarized as:

| Scenario | Baseline Outputs | ADITI Outputs | Difference |
|---|---:|---:|---:|
| General Assistance | 5 | 1 | 4 |
| Navigation | 3 | 2 | 1 |
| Object Identification | 4 | 2 | 2 |
| Obstacle | 3 | 2 | 1 |
| Text Reading | 5 | 1 | 4 |


The total number of outputs across the five shared
scenarios is therefore:

### Baseline

    5 + 3 + 4 + 3 + 5

    = 20 outputs


### ADITI

    1 + 2 + 2 + 2 + 1

    = 8 outputs


Therefore:

    20 - 8

    = 12 fewer outputs


This corresponds to the average output values:

    Baseline = 4.0

    ADITI = 1.6


and the modeled reduction:

    60%


# 13. Resource Summary

The resource comparison can be summarized as:

| Resource | Baseline | ADITI | Absolute Difference |
|---|---:|---:|---:|
| Models | 6 | 2 | 4 |
| CPU | 140 | 55 | 85 |
| Memory | 1400 MB | 550 MB | 850 MB |
| Latency | 800 ms | 270 ms | 530 ms |
| Power | 15 | 6 | 9 |


Under the current benchmark configuration, these modeled
resource values are consistent across the five directly
compared scenarios.


# 14. Main Observation

The benchmark demonstrates the intended selective
behaviour of the implemented ADITI architecture.

Compared with the fixed-processing reference, ADITI:

- executes fewer modeled processing models
- uses fewer modeled CPU units
- uses less modeled memory
- represents lower modeled processing latency
- represents lower modeled power usage
- generates fewer feedback outputs


The strongest interpretation supported by the current
experiment is that ADITI demonstrates its intended
selective-processing behaviour within the implemented
simulation and resource model.


# 15. What the Results Do Not Prove

The numerical reductions should not be interpreted as
physical hardware measurements.

For example:

    60% modeled power reduction

does not automatically mean:

    60% longer battery life


Similarly:

    66.25% modeled latency reduction

does not establish that a future Raspberry Pi or other
physical implementation will execute every task exactly
66.25% faster.


Actual hardware performance would need to be measured
using physical instrumentation and real model inference.


# 16. Relationship to ADITI's Objective

The main objective of ADITI is not simply to reduce
numbers.

Its intended design principle is:

    Process what is relevant to the current objective,
    suppress unnecessary information, and generate only
    the feedback that is required.


The benchmark results provide software-level evidence
that the implemented architecture behaves according to
this principle under the current test configuration.


# 17. Future Experimental Validation

Future evaluation can strengthen these results by adding:

- physical hardware measurements
- real CPU utilization
- actual RAM consumption
- measured inference latency
- electrical power measurements
- battery runtime tests
- real camera input
- real microphone input
- IMU and GPS sensor input
- larger scenario datasets
- repeated experimental trials
- environmental noise testing
- real-world assistive-user evaluation


These experiments would allow the software benchmark to
be compared with actual physical performance.


# 18. Conclusion

The five-scenario benchmark provides a structured
comparison between the Fixed-Pipeline Late-Fusion
Baseline and ADITI.

Within the defined model, the comparison reports:

    66.67% fewer models executed

    60.71% lower modeled CPU usage

    60.71% lower modeled memory usage

    66.25% lower modeled latency

    60.00% lower modeled power usage

    60.00% fewer feedback outputs


These results support the intended behaviour of the
software prototype under its benchmark assumptions.

They should be presented as simulated/model-estimated
benchmark results rather than direct physical hardware
performance measurements.