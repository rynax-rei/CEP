# Research and Evaluation Protocol

## Research question

How effectively can supervised classifiers and normal-only anomaly detectors distinguish benign from malicious connection records in the NSL-KDD benchmark, and how do their detection/false-alarm trade-offs compare under a consistent feature pipeline?

This is a benchmark study, not evidence that the system detects every real-world intrusion.

## Dataset and split discipline

- Dataset: NSL-KDD, using the canonical KDDTrain+ and KDDTest+ files.
- The canonical training partition is split into a stratified 80/20 fit/validation split with seed 42.
- The candidate-selection scaler and SMOTE resampling are fitted on the fit partition only. Current categorical imputation/encoding and correlation-based feature filtering are still prepared from the complete canonical training partition before the internal split. This is training-partition-only information (the official test set remains untouched), but it means the validation split is not yet a fully isolated preprocessing holdout. The next methodological refactor is to move every learned transform into a train-fitted pipeline.
- The validation partition selects the supervised candidate using PR-AUC.
- The canonical test partition is reserved for final comparison/reporting and is not used to choose the winning supervised model.
- The final model suite is refitted on the complete canonical training partition and evaluated against the canonical test partition.
- SMOTE is applied only to fit data in the validation-selection pass and only to training data in the final fit. It is never applied to validation or test rows.

The implementation records validation selection in artifacts/validation_model_selection.json and final held-out metrics in artifacts/model_comparison.csv.

## Target definition

Binary target: 0 = normal connection; 1 = any non-normal NSL-KDD label. This binary collapse hides attack-family differences. A future study should report per-family and macro-averaged results, especially for underrepresented families.

## Metrics

The primary candidate-selection metric is PR-AUC because attack detection is an imbalanced classification problem. Reports also include precision, recall/detection rate, specificity, F1, false-positive rate, false-negative rate, balanced accuracy, Matthews correlation coefficient (MCC), and average precision.

No single metric is sufficient for deployment decisions. Alert volume and missed-attack cost must be considered together. Risk scores from anomaly adapters are bounded ranking scores, not calibrated probabilities.

## Threshold policy

The current default threshold is 0.5 for comparability. It is not claimed to be optimal for an operational SOC. Threshold selection should be performed on validation data against an explicit operating objective (for example, a maximum false-positive rate or minimum recall), then frozen before test evaluation.

## Reproducibility

- Fixed random seed: 42 for split, resampling and model constructors where supported.
- Dataset URLs and feature schema are declared in train_pipeline.py.
- Model artifacts, comparison CSV, plots, deployment metadata and validation-selection metadata are generated under artifacts/.
- Run python train_pipeline.py in a clean environment to regenerate artifacts.
- The repository does not yet pin a complete lockfile or guarantee bit-for-bit reproducibility across hardware/library versions. Formal results should record package versions, dataset hashes and run timestamp.

## Known threats to validity

1. Benchmark age and representativeness: NSL-KDD is a legacy benchmark and is not representative of modern encrypted, cloud-native or high-speed enterprise traffic.
2. Synthetic-to-operational gap: rows are pre-extracted connection features, not raw packets or flow telemetry collected from a live network.
3. Binary-label information loss: different attack families are collapsed into one positive class.
4. Categorical unknown handling: unseen protocol/service/flag values currently fall back to a known training category. This avoids crashes but can hide distribution shift; production work should surface an explicit unknown-category signal.
5. Feature preprocessing: feature filtering and categorical encoding are dataset-specific. A future release should move the full transform into a versioned sklearn Pipeline and test train/serve parity.
6. Threshold calibration: 0.5 is a baseline, not an operationally validated point.
7. Model uncertainty: anomaly adapters map detector scores to bounded risk ranks; these values must not be interpreted as calibrated attack probabilities.

## Minimum bar for a publishable extension

- Add a second independently sourced dataset and out-of-distribution evaluation.
- Report per-attack-family recall and macro metrics.
- Add confidence intervals (bootstrap over independent test records) and paired model comparisons.
- Compare against a transparent baseline and report computational cost.
- Evaluate unknown-category and temporal/distribution-shift behaviour.
- Preserve a frozen test set and publish exact dataset hashes, package versions and run configuration.
- Document data licensing and ethical constraints for additional datasets.

## Reproduction

Install requirements, run python train_pipeline.py, then python -m pytest -q. Generated artifacts are local outputs and are excluded from version control.
