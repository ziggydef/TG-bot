# NEXUS

NEXUS is an Android-first private messenger project.

> Current status: foundation/MVP scaffold. The repository is being built incrementally. Do not treat this build as an audited E2EE messenger or production-ready calling application.

## Modules
- `android/` — Kotlin + Jetpack Compose Android client.
- `backend/` — self-hostable Node.js API and opaque message relay.
- `.github/workflows/` — CI and APK artifact build.

## Build
GitHub Actions builds a debug APK and publishes it as a workflow artifact. See the latest Actions run in this repository.

## Security status
The backend is designed to relay opaque message envelopes and must not receive plaintext. The current Android foundation does not yet implement a complete audited Signal Protocol session establishment, media encryption, or WebRTC calling. Those features must not be considered available until implemented and tested across two independent devices.
