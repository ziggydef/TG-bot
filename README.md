# NEXUS

NEXUS is an Android-first private messenger foundation.

## Repository layout
The source generator `bootstrap.py` materializes the complete project tree:
- `app/` — Kotlin and Jetpack Compose Android client.
- `backend/` — self-hostable Node.js API and opaque message relay.
- `docs/` — API and deployment notes.
- `.github/workflows/build.yml` — GitHub Actions build and test workflow.

## Build artifacts
The GitHub Actions workflow publishes:
- `NEXUS-debug-APK` — debug Android APK.
- `NEXUS-source` — generated full source project ZIP.

## Current implementation status
The Android foundation includes profile registration, NEXUS ID display, contact requests, and one-time invitation creation. The backend includes registration, one-use invitation tokens, pending/accepted contacts, and an opaque message queue.

**This is not yet a production messenger.** The current Android app does not implement a complete audited Signal Protocol session, encryption/decryption, fingerprint verification, media encryption, or WebRTC calls. Messaging remains disabled in the UI so that plaintext is not transmitted as if it were E2EE. No independent security audit has been performed.

## Local build
Run `python3 bootstrap.py`, then build with Gradle 8.13 and JDK 17:
`gradle wrapper --gradle-version 8.13 && ./gradlew assembleDebug`

## Backend
Copy `.env.example` to `.env`, set `PUBLIC_BASE_URL` to an HTTPS origin, then run `docker compose up -d --build`.
See `docs/DEPLOYMENT.md` and `docs/API.md`.
