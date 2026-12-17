# Dataset Card — NSL-KDD

## Summary

This project currently uses the NSL-KDD benchmark files KDDTrain+ and KDDTest+. Each row represents a pre-extracted network connection record with 41 input features, an attack/normal label and a difficulty field. The difficulty field is removed before modelling.

## Intended use

- Educational and research prototyping.
- Reproducible comparison of classical supervised and anomaly-detection methods.
- API and dashboard demonstrations using benchmark records.

## Out-of-scope use

- Production network blocking or autonomous incident response.
- Claims of comprehensive detection of current malware, lateral movement, cloud attacks or encrypted application-layer threats.
- Security decisions about real people, organisations or network sessions without independent validation.

## Target construction

The original label is converted to a binary target: normal becomes 0; every other label becomes 1. This simplifies evaluation but obscures differences among attack families.

## Known limitations

- NSL-KDD is a legacy benchmark and does not represent the diversity or volume of contemporary network telemetry.
- Features are already engineered; the project does not capture packets or derive features from a live interface.
- Benchmark results do not establish performance on a user's own network.
- Dataset distribution and attack-family prevalence differ from real operational environments.

## Data provenance

The training script retrieves the canonical files from the public NSL-KDD dataset mirror linked in train_pipeline.py. Formal publications should independently verify source integrity, licensing/terms and SHA-256 hashes, and archive the exact dataset version used.

## Privacy and safety

The benchmark is used as tabular research data. Do not upload sensitive production packet captures or personal network logs to this repository. If future datasets contain identifiable or sensitive telemetry, document consent, minimisation, retention and access controls before use.
