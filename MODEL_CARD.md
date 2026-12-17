# Model Card — Network Intrusion Detection Benchmark

## Model family

A comparative suite of supervised binary classifiers and normal-only anomaly detectors trained on NSL-KDD. The suite includes linear baselines, tree ensembles, boosting methods, a multilayer perceptron, Isolation Forest, One-Class SVM, Local Outlier Factor and a reconstruction-error model.

## Intended use

- Compare model behaviour on the NSL-KDD benchmark.
- Demonstrate offline inference through the FastAPI service.
- Support research into detection/false-alarm trade-offs and model evaluation.

## Not intended for

- Production intrusion prevention or automated blocking.
- Treating risk scores as proof of malicious intent.
- Deployment without validation on representative local traffic.
- Claims of zero-day detection based only on this benchmark.

## Selection and evaluation

The supervised candidate is selected using PR-AUC on a stratified validation split from the canonical training partition. The canonical test partition is reserved for final evaluation. All model families are compared on that held-out test partition after fitting on the full training partition.

The default decision threshold is 0.5 and is a baseline only. It is not an operationally calibrated threshold.

## Output interpretation

- Supervised model scores are model outputs; calibration is not currently established for every estimator.
- Anomaly model outputs are bounded ranking scores derived from training-score quantiles or reconstruction-error quantiles. They are not calibrated probabilities.
- An alert is a thresholded model decision, not a confirmed incident.

## Performance reporting

The pipeline reports precision, recall, specificity, F1, FPR, FNR, balanced accuracy, MCC, PR-AUC and average precision. Results are benchmark-specific and should be read alongside class prevalence, confusion matrices and the limitations in RESEARCH_PROTOCOL.md.

## Limitations and risks

- Legacy benchmark data may not reflect modern traffic.
- Binary labels hide attack-family performance differences.
- Unknown categorical values are currently mapped to a known fallback category.
- No live packet ingestion, analyst feedback loop, drift monitor or automated retraining is implemented.
- No probability calibration or uncertainty estimation is claimed.

## Human oversight

A qualified analyst must independently investigate alerts before taking action. This prototype must not autonomously block traffic or be treated as a production SOC control.
