# Security Policy

## Scope

This repository is a research/demo intrusion-detection prototype. It is not a production security appliance and must not be placed inline as an enforcement control.

## Reporting a vulnerability

Please do not publish credentials, private traffic captures, personal data or exploit details in a public issue. Report suspected vulnerabilities privately through GitHub's repository security reporting feature when available. Include the affected component, impact, reproduction conditions and a proposed mitigation.

## Deployment guidance

- Do not commit API keys, tokens, credentials, private datasets or production traffic captures.
- Configure ALLOWED_ORIGINS to an explicit frontend-origin allowlist outside local development.
- Put the API behind HTTPS and an authenticated gateway before exposing it beyond a trusted demo environment.
- Add rate limiting, request-size limits, structured audit logging and operational monitoring before public deployment.
- Keep dependencies patched and review container base-image updates.
- Treat model outputs as advisory signals; require human review before any response action.
- Do not expose sensitive inference records or raw telemetry in logs.

## Supported security claims

The API validates input schemas, rejects non-finite numeric values, bounds batch sizes and avoids echoing submitted feature values in validation errors. These controls do not constitute a complete production security review.
