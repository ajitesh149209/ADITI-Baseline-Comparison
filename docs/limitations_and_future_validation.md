# ADITI Limitations, Threats to Validity and Future Validation

## 1. Introduction

The current ADITI project provides a software-based
simulation and evaluation framework for an objective-aware
multimodal processing architecture.

The implemented system demonstrates concepts including:

- multimodal information fusion
- relevance evaluation
- reliability and trust evaluation
- risk evaluation
- information suppression
- selective model execution
- feedback selection
- resource-aware processing
- baseline comparison

However, the current project remains primarily a software
prototype.

The limitations described in this document are important
when interpreting the experimental results.


# 2. Simulated Resource Measurements

One of the most important limitations is that the current
resource values are model-estimated benchmark values.

The comparison uses values for:

- CPU units
- memory usage
- processing latency
- power units

These values are useful for evaluating the behaviour of
the software architecture under a controlled model.

They are not measurements collected directly from physical
hardware.


## 2.1 CPU

The CPU values do not represent measured processor
utilization from a Raspberry Pi, microcontroller, laptop
or other physical computing device.


## 2.2 Memory

The memory values represent the benchmark resource model.

They are not direct measurements of RAM consumption during
real AI-model inference.


## 2.3 Latency

The latency values are modeled values.

They do not currently represent end-to-end timing measured
from physical sensor input to real user feedback.


## 2.4 Power

Power units are relative modeled values.

They are not electrical measurements in watts, milliwatts,
current draw or battery consumption.


# 3. Hardware Validation Has Not Yet Been Performed

The current comparison does not use a complete physical
smart-glasses implementation.

Therefore, the project has not yet measured factors such
as:

- camera processing performance
- microphone processing performance
- IMU processing
- GPS processing
- physical sensor synchronization
- Raspberry Pi utilization
- battery consumption
- device temperature
- hardware communication delays
- real-time inference performance


These areas can be evaluated during the hardware phase of
the ADITI project.


# 4. Limited Direct Comparison Scenarios

The current direct Baseline-vs-ADITI benchmark contains
five shared scenarios:

1. General Assistance
2. Navigation
3. Object Identification
4. Obstacle
5. Text Reading


Five scenarios are sufficient for demonstrating the
comparison framework, but they do not represent every
situation an assistive multimodal system could encounter.

Future evaluation should contain a larger and more diverse
scenario set.


# 5. Irrelevant-Noise Scenario

The baseline benchmark also contains an irrelevant-noise
scenario.

The current standardized ADITI comparison dataset does not
contain a corresponding result entry used by the direct
comparison engine.

For this reason, irrelevant noise is excluded from the
five-scenario direct comparison.

This prevents averages from being calculated using
different scenario sets.

A future benchmark version can include a standardized
ADITI irrelevant-noise result so that suppression
behaviour can also be compared directly.


# 6. Baseline Scope

The baseline is a project-defined Fixed-Pipeline
Late-Fusion reference architecture.

It should not be interpreted as representing every
traditional or modern multimodal AI architecture.

Real multimodal systems may include:

- dynamic routing
- early fusion
- intermediate fusion
- late fusion
- model gating
- adaptive inference
- conditional computation
- edge-cloud processing
- specialized accelerators
- other optimization techniques


The purpose of the baseline is to provide a controlled
reference against which ADITI's implemented selective
processing behaviour can be evaluated.


# 7. Resource Model Assumptions

The comparison depends on predefined resource reference
values.

The current baseline reference includes:

    Models = 6

    CPU Units = 140

    Memory = 1400 MB

    Latency = 800 ms

    Power Units = 15


ADITI usage values are derived from the modeled savings
recorded by the experiment system.

Therefore, the resulting reductions depend on the
assumptions of the current resource model.

Changing those assumptions may change the numerical
comparison.


# 8. Repeated Trials

The current benchmark primarily represents defined
scenario executions.

A stronger experimental design would execute each
scenario repeatedly.

For example:

    Scenario
        |
        v
    Trial 1
    Trial 2
    Trial 3
    ...
    Trial N
        |
        v
    Statistical Analysis


Repeated trials would make it possible to calculate
metrics such as:

- mean
- minimum
- maximum
- variance
- standard deviation
- confidence intervals

This would provide stronger experimental evidence than
individual modeled scenario results.


# 9. Real Environmental Variation

The simulator cannot fully reproduce the complexity of a
real environment.

A physical assistive system may encounter:

- poor lighting
- bright sunlight
- darkness
- motion blur
- camera obstruction
- background noise
- overlapping speech
- sensor drift
- GPS inaccuracies
- moving obstacles
- crowded environments
- weather conditions
- network instability


These factors may affect the performance of a real ADITI
implementation.


# 10. AI Model Accuracy

The current comparison focuses mainly on architecture,
resource behaviour and feedback selection.

It does not establish the real-world accuracy of every
future AI model that may be connected to ADITI.

For example, a physical implementation may use models for:

- object detection
- optical character recognition
- speech recognition
- scene understanding
- obstacle detection


Each model would require its own accuracy evaluation.


# 11. Fewer Outputs Do Not Automatically Mean Better Results

The comparison shows that ADITI generates fewer outputs
than the fixed baseline.

However:

    fewer outputs != automatically better performance


A system could reduce output count simply by failing to
provide useful information.

Therefore, output reduction should be interpreted together
with task behaviour and required-feedback preservation.

The intended ADITI principle is:

    Suppress unnecessary feedback while preserving
    feedback required for the current objective.


Future evaluation should explicitly measure whether
required feedback is preserved.


# 12. User Evaluation

The current benchmark does not represent a formal
large-scale evaluation involving real assistive-system
users.

For an assistive technology project, eventual user testing
would be valuable for understanding:

- usefulness of feedback
- clarity of audio instructions
- usefulness of haptic alerts
- information overload
- response timing
- comfort
- usability
- accessibility


Any future user study should be performed with appropriate
supervision, consent, accessibility considerations and
safety procedures.


# 13. Physical Form Factor

The software simulator does not currently evaluate the
physical characteristics of smart glasses.

A real prototype must consider:

- total weight
- weight distribution
- comfort
- battery placement
- heat generation
- camera position
- cable management
- durability
- sensor mounting
- user controls


These engineering factors can affect whether the system is
practical to wear.


# 14. Battery Performance

The benchmark contains modeled power units, but this does
not directly predict battery runtime.

Actual battery runtime depends on factors including:

- processor load
- camera usage
- wireless communication
- AI inference
- display usage
- speaker or earphone usage
- GPS activity
- sensor activity
- battery capacity
- voltage conversion efficiency


Therefore:

    60% modeled power reduction

should not be presented as:

    60% longer battery life


Battery runtime must be measured separately on the
physical prototype.


# 15. Safety Limitations

The current project is a prototype and research-oriented
student system.

It should not be treated as a certified navigation or
safety device.

Obstacle or navigation assistance can be affected by:

- missed detections
- incorrect classifications
- sensor failure
- processing delays
- environmental conditions
- software errors


A real assistive product would require substantially more
testing, reliability engineering and safety validation.


# 16. Future Hardware Validation

The later hardware implementation can be used to replace
some modeled values with measurements.

A future experimental pipeline could be:

    Physical Sensors
          |
          v
    ADITI Processing
          |
          v
    Real AI Models
          |
          v
    Resource Monitoring
          |
          v
    Physical Outputs
          |
          v
    Experimental Logs
          |
          v
    Statistical Evaluation


# 17. CPU Validation

Real CPU utilization can be monitored while running:

- the fixed baseline
- ADITI

under equivalent scenarios.

Measurements can then be compared directly rather than
using modeled CPU units.


# 18. Memory Validation

Actual process memory can be measured during model
execution.

Measurements should be recorded repeatedly for both
architectures under equivalent workloads.


# 19. Latency Validation

Real latency can be measured from:

    Input Received

to:

    Feedback Generated


For example:

    Camera Frame
        |
        v
    Detection
        |
        v
    ADITI Decision
        |
        v
    Audio / Haptic Feedback


Timing this complete path would provide end-to-end latency
measurements.


# 20. Power Validation

Future hardware experiments can measure actual electrical
power consumption.

The baseline and ADITI processing strategies can then be
tested under equivalent workloads.

This would provide evidence about whether selective
processing translates into real electrical power savings.


# 21. Battery Runtime Validation

A practical experiment could compare:

    Fixed Processing Runtime

with:

    ADITI Selective Processing Runtime


using the same:

- computing platform
- battery
- camera
- sensors
- AI models
- test workload


This would provide a much stronger basis for discussing
battery efficiency.


# 22. Real Sensor Integration

Future validation can integrate:

- camera
- microphone
- IMU
- GPS
- optional depth information


This would allow the current simulated multimodal
architecture to receive real-world sensor data.


# 23. Larger Dataset

The benchmark can be strengthened by expanding the
scenario dataset.

Future scenarios could test combinations such as:

- moving obstacles
- multiple detected objects
- text with nearby obstacles
- navigation while receiving audio
- low-confidence detections
- conflicting sensor information
- irrelevant background information
- changing user objectives


This would provide a more demanding test of ADITI's
relevance and suppression mechanisms.


# 24. Robustness Evaluation

Future testing should intentionally introduce degraded
inputs.

Examples include:

- missing modality data
- noisy data
- low-confidence detections
- delayed sensor data
- contradictory information
- unavailable processing modules


The experiment can then evaluate whether ADITI continues
to generate appropriate decisions.


# 25. Comparison With Additional Architectures

The current fixed baseline is a useful first reference.

Future work could compare ADITI with additional
architectural approaches.

This would provide broader evidence about where ADITI's
selective-processing strategy is useful and where other
approaches may perform differently.


# 26. From Minor Project to Major Project

The current minor project establishes the software
architecture and evaluation framework.

The major-project hardware phase can extend this work as:

    Minor Project
    -------------------------
    Software Simulation
    Architecture
    Scenario Engine
    Relevance
    Suppression
    Decision System
    Resource Model
    Baseline
    Comparison Framework

              |
              v

    Major Project
    -------------------------
    Camera
    Microphone
    IMU
    GPS
    Raspberry Pi / Edge Computer
    Real AI Models
    TTS
    Haptic Feedback
    Physical Resource Measurement
    Real-World Testing


This allows the hardware project to build directly on the
software architecture rather than starting again from
zero.


# 27. Conclusion

The current ADITI project demonstrates a functioning
software architecture, evaluation framework and controlled
baseline comparison.

Its strongest current evidence concerns the behaviour of
the implemented software under the defined benchmark.

The most important limitations are:

- modeled rather than measured resources
- limited shared scenario count
- project-defined baseline
- lack of physical sensor integration
- lack of hardware power measurements
- lack of large-scale repeated trials
- lack of formal real-user evaluation


These limitations do not prevent the simulator from being
useful.

Instead, they define the boundary between what the current
minor project demonstrates and what future hardware and
experimental work still needs to validate.