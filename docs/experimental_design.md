# ADITI Experimental Design and Fair Comparison

## 1. Purpose

The purpose of this experimental design is to compare the
implemented ADITI architecture with the Fixed-Pipeline
Late-Fusion Baseline under a controlled software benchmark.

The comparison is designed to examine whether ADITI's
objective-aware and selective processing strategy can
reduce unnecessary processing and feedback within the
defined simulation environment.

The experiment does not attempt to prove that ADITI is
universally superior to all multimodal AI architectures.


## 2. Experimental Question

The primary experimental question is:

Can the implemented ADITI architecture reduce unnecessary
model execution, modeled resource usage, and feedback
generation relative to a defined fixed-processing baseline
while maintaining the intended task-oriented behaviour of
the simulation?


## 3. Systems Under Comparison

Two systems are evaluated.

### System A — Fixed-Pipeline Late-Fusion Baseline

The baseline uses a fixed processing strategy.

Its defining characteristics include:

- fixed model execution
- six available models executed
- no objective-aware model avoidance
- late multimodal fusion
- decision generation
- multimodal feedback generation


### System B — ADITI

ADITI uses an objective-aware selective processing
strategy.

Its defining characteristics include:

- current-objective awareness
- relevance evaluation
- reliability and trust evaluation
- risk evaluation
- selective information handling
- suppression of unnecessary information
- model avoidance
- selective output generation
- resource-aware processing


## 4. Controlled Comparison Principle

A meaningful comparison requires the systems to be
evaluated using corresponding scenarios and compatible
metrics.

The comparison framework therefore does not compare every
baseline result with every ADITI result.

Instead, it identifies scenarios that exist in both
datasets.

Only these shared scenarios are used in the direct
comparison.


## 5. Shared Scenarios

The five shared evaluation scenarios are:

1. General Assistance
2. Navigation
3. Object Identification
4. Obstacle
5. Text Reading


ADITI originally represents the obstacle scenario as:

    Obstacle Awareness

The comparison adapter normalizes this to:

    obstacle


Other scenario names are similarly normalized into a
common machine-readable format.


## 6. Scenario Intersection

The baseline contains an additional scenario:

    irrelevant_noise

The current standardized ADITI comparison dataset does not
contain a corresponding normalized experiment record for
this scenario.

Therefore, irrelevant noise is not included in the direct
five-scenario comparison.

This prevents the comparison summary from averaging
different scenario sets.


## 7. Variables Held Consistent

The comparison framework attempts to keep the following
elements consistent between the systems:

### Scenario Category

Both systems are compared only for corresponding scenario
categories.

### Resource Metric Definitions

Both systems are represented using the same comparison
fields:

- models executed
- CPU units
- memory in MB
- latency in milliseconds
- power units
- output count

### Available Model Reference

The comparison model uses a total available model count of:

    6 models

This provides a common reference for model execution and
model avoidance.

### Baseline Resource Reference

The common baseline resource reference is:

    CPU Units = 140

    Memory = 1400 MB

    Latency = 800 ms

    Power Units = 15


These values provide the reference from which the modeled
ADITI resource usage is derived.


## 8. Independent Variable

The main experimental difference is the processing
strategy.

The baseline uses:

    Fixed Processing

ADITI uses:

    Objective-Aware Selective Processing


This architectural difference is the primary independent
variable represented by the benchmark.


## 9. Dependent Metrics

The experiment observes changes in:

- number of models executed
- modeled CPU units
- modeled memory usage
- modeled latency
- modeled power usage
- number of generated outputs


These values form the primary quantitative comparison.


## 10. ADITI Resource Derivation

ADITI experiment results contain modeled resource-saving
values.

To create comparable usage values, the ADITI adapter uses
the following calculations.


### Models Executed

    Models Executed
        =
    Total Available Models
        -
    Models Avoided


### CPU

    Estimated ADITI CPU
        =
    Baseline CPU
        -
    CPU Saved


### Memory

    Estimated ADITI Memory
        =
    Baseline Memory
        -
    Memory Saved


### Latency

    Estimated ADITI Latency
        =
    Baseline Latency
        -
    Latency Saved


### Power

    Estimated ADITI Power
        =
    Baseline Power
        -
    Power Saved


These calculations convert ADITI's modeled savings into
values that can be displayed alongside the baseline.


## 11. Output Count

ADITI can generate several types of feedback.

The comparison calculates total ADITI output count as:

    Audio Outputs
        +
    Haptic Outputs
        +
    Visual Outputs


The resulting value can then be compared with the
baseline output count for the corresponding scenario.


## 12. Difference Calculation

For individual scenarios, the comparison engine reports
absolute differences.

Conceptually:

    Difference
        =
    Baseline Value
        -
    ADITI Value


For example, if:

    Baseline Models = 6

and:

    ADITI Models = 2

then:

    Difference = 4 models


An absolute difference should not be interpreted as a
percentage.


## 13. Percentage Reduction

For the overall summary, percentage reduction is calculated
relative to the baseline.

Conceptually:

    Reduction %
        =
    ((Baseline - ADITI) / Baseline) × 100


For example:

    Baseline Models = 6

    ADITI Models = 2


Therefore:

    ((6 - 2) / 6) × 100
        =
    66.67%


This is why the dashboard distinguishes between:

- scenario-level absolute differences
- overall percentage reductions


## 14. Current Average Comparison

Across the five shared scenarios, the current benchmark
summary reports:

| Metric | Baseline | ADITI | Reduction |
|---|---:|---:|---:|
| Models Executed | 6.0 | 2.0 | 66.67% |
| CPU Units | 140.0 | 55.0 | 60.71% |
| Memory | 1400 MB | 550 MB | 60.71% |
| Latency | 800 ms | 270 ms | 66.25% |
| Power Units | 15.0 | 6.0 | 60.0% |
| Output Count | 4.0 | 1.6 | 60.0% |


## 15. Functional Behaviour

Resource reduction alone is not sufficient to establish
that a system is useful.

A system could theoretically reduce resource usage simply
by performing less useful work.

For this reason, the ADITI project also evaluates system
behaviour through scenario execution, decision generation,
suppression behaviour, output selection, and validation
checks.

The intended objective is therefore not simply:

    "Use fewer resources."

The intended objective is:

    "Avoid unnecessary processing and feedback while
    retaining the processing and outputs required for the
    current objective."


## 16. Interpretation of Results

The current benchmark supports the observation that,
within the implemented simulation and its resource model,
ADITI performs selective processing relative to the fixed
baseline.

The comparison shows fewer modeled model executions,
resource units, and generated outputs for ADITI across the
shared scenarios.

These observations are specific to the implemented
benchmark configuration.


## 17. What the Experiment Does Not Establish

The experiment does not establish that:

- ADITI is better than every multimodal AI architecture
- every real-world AI system uses a fixed six-model pipeline
- real hardware will achieve identical percentage savings
- physical battery consumption will decrease by exactly the
  modeled percentage
- physical latency will exactly match the simulated values
- the benchmark alone establishes real-world safety or
  reliability
- the current results constitute large-scale scientific
  validation


Such conclusions would require additional experimental
evidence.


## 18. Threats to Validity

Several limitations should be considered when interpreting
the experiment.


### 18.1 Simulated Resource Values

CPU, memory, latency and power values are modeled rather
than measured directly from deployed hardware.


### 18.2 Small Scenario Set

The direct comparison currently contains five shared
scenarios.

A larger and more diverse evaluation set would provide
stronger evidence.


### 18.3 Defined Baseline

The baseline is a project-defined fixed-pipeline reference.

It does not represent every possible multimodal AI
architecture.


### 18.4 Resource Model Assumptions

ADITI resource usage is derived from the benchmark's
resource-saving model.

Changing these assumptions could change the numerical
results.


### 18.5 Simulation vs Real Environment

Real assistive systems encounter factors such as:

- sensor noise
- lighting variation
- hardware limitations
- environmental complexity
- network delays
- battery characteristics
- model inference variability

These factors are not fully represented by the current
software benchmark.


## 19. Reproducibility

The comparison framework improves reproducibility by
keeping the evaluation process within the project.

The implemented pipeline includes:

    Baseline benchmark
            +
    ADITI experiment results
            |
            v
    Normalization
            |
            v
    Shared scenario matching
            |
            v
    Comparison engine
            |
            v
    Summary calculation
            |
            v
    API
            |
            v
    Comparison dashboard


The comparison results can also be exported for later
inspection.


## 20. Fairness of the Comparison

The comparison should be described as a controlled
software benchmark between:

    a defined fixed-processing reference

and:

    the implemented ADITI selective-processing approach.


It should not be described as a universal comparison
between ADITI and all existing AI systems.

Fair interpretation requires keeping this scope explicit.


## 21. Conclusion

The experimental design provides a structured method for
evaluating the intended behaviour of ADITI.

By comparing corresponding scenarios, using common metric
definitions, normalizing scenario names, and clearly
separating modeled values from physical measurements, the
framework provides a transparent basis for evaluating the
software prototype.

The current results indicate that the implemented ADITI
simulation performs less modeled processing and generates
fewer outputs than the defined fixed-pipeline baseline
under the benchmark configuration.

Further evaluation using real models, physical hardware,
larger datasets and real-world scenarios would be required
to determine how these results translate to an operational
assistive-glasses system.