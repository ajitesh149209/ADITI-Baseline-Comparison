# Fixed-Pipeline Late-Fusion Multimodal Baseline

## Purpose

This project implements an independent fixed-pipeline late-fusion
multimodal baseline for comparison with the ADITI architecture.

The baseline is implemented independently from ADITI.

## Input Modalities

The baseline supports:

- Camera
- IMU
- GPS
- Audio

## Processing Architecture

Each modality is processed independently before its resulting
information is combined using late fusion.

Processing flow:

Camera -> Vision Processing
IMU -> Motion Processing
GPS -> Location Processing
Audio -> Audio Processing

Results -> Late Fusion -> Decision -> Output

## Baseline Characteristics

The baseline uses:

- Fixed processing rules
- Modality-specific processing
- Late multimodal fusion
- Basic decision generation
- Basic output generation

The baseline does not implement ADITI-specific mechanisms such as:

- Objective-aware relevance filtering
- Relevance Engine
- Reliability Engine
- Suppression Engine
- Dynamic Model Orchestration
- ADITI Resource Manager
- Objective-aware feedback selection

## Comparison Principle

ADITI and the baseline must be evaluated using equivalent input data,
identical metric definitions, and identical model-resource cost
assumptions where applicable.

The baseline must not be intentionally weakened to favor ADITI.

## Evaluation Areas

The comparison will evaluate:

### Task Behaviour

- Expected decision
- Produced decision
- Task success

### Information Handling

- Information received
- Information processed
- Information retained
- Information suppressed
- Unnecessary outputs

### Model Behaviour

- Models activated
- Models avoided

### Estimated Resources

- CPU cost
- Memory cost
- Latency cost
- Power cost

### Robustness

- Irrelevant information
- Missing modalities
- Low-confidence information
- Conflicting information

## Resource Measurement Limitation

Resource values used during the software simulation are modeled
estimates and must not be presented as physical hardware measurements.