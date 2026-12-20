# Project SKY — Hybrid Cross-Platform Starter

This is the initial integration scaffold for an original, hybrid SKY assistant targeting Android and Windows.

## Architecture

- **Cloud/backend:** shared FastAPI service for authenticated device pairing, task requests, and model routing. Heavy training and larger inference belong on separately approved cloud compute.
- **Windows client:** Python desktop agent. It starts in a safe preview-only mode; it does not click, type, read files, or control applications yet.
- **Android client:** Kotlin/Android starter module. It is a UI/client placeholder; Android permissions and accessibility-based features must be explicitly enabled by the user.
- **Local intelligence:** small local models can handle lightweight/offline tasks when device capability allows.
- **SKY-FM:** independently trained model remains a separate component. This scaffold does not pretend a tiny prototype is a capable foundation model.

## Safety and privacy defaults

- No hidden monitoring or silent device control.
- No arbitrary shell execution from cloud requests.
- Consequential actions require user confirmation.
- Pairing/authentication must be added before exposing the backend to a network.
- Do not put API keys, passwords, or private documents in source code.

## Run the backend (Windows or other Python 3.11+ environment)

```powershell
cd backend
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/health` on the same computer. This binds only to localhost by default.

## Run the desktop preview

In another terminal:

```powershell
cd desktop
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python sky_desktop.py
```

## Android

Open the `android` folder in Android Studio on a computer to build the starter app. This is not yet an installable APK.

## Next milestones

1. Add secure device pairing and end-to-end transport.
2. Build a functional Android UI and Windows tray/desktop UI.
3. Integrate the SKY-FM training/evaluation pipeline.
4. Add opt-in voice, camera, screen understanding, and confirmed automation.
5. Add cloud training only after selecting a provider, budget, and adult-approved account.

## Installable web preview (Android + Windows)

The `web` folder is an installable Progressive Web App (PWA) preview with the original SKY-inspired blue emblem, responsive interface, voice-input button (where browser speech recognition is supported), and offline caching. It is not yet connected to the live SKY model or backend.

To install it, the web folder must be served from an HTTPS website (or localhost for development). On Android, open the site in Chrome and choose **Install app** or **Add to Home screen**. On Windows, open it in Edge or Chrome and use the install icon in the address bar or the browser menu's **Install this site as an app** option. Opening `index.html` directly from a ZIP/file manager will not enable PWA installation because service workers require HTTPS or localhost.

For a native Android APK, open the `android` folder in Android Studio on a computer and build the APK. The PWA is the easiest shared install route for Android and Windows at this stage.
