# PayLeaf — Cybersecurity Learning Workspace

A fictional payment workspace for Kalvium's cybersecurity course. Includes a responsive browser-only readiness demo and a separate **local-only** Flask starter for later labs.

## Live readiness demo

**https://kalvium-program.github.io/payleaf-readiness/**

No installation or account registration required. JavaScript and browser site storage must be available.

### Fictional demo sign-in

Use the hosted-preview credentials supplied in the course lesson. Passwords are not displayed in the website's interface. This is still browser-only simulation code: removing a visible password does not create secure authentication or make client-side credentials secret. Never enter real passwords, personal information or payment details.

### Try the interface

1. Open the live site and select **Enter workspace** after entering the hosted-preview credentials from the lesson.
2. Use the fixed fictional recipient, Campus Demo Store.
3. Enter 1–100 whole demo credits and select **Record practice payment**.
4. Confirm the amount and reference in Payment activity. Summary cards update automatically.
5. Refresh and sign in again to confirm records persist in the same browser profile.
6. Sign out when finished. Signing out does not clear records.
7. Use **Reset demo records** only when ready to permanently delete this demo's saved records in that browser. Confirmation is required.

## Interface features

- Responsive green-and-cream sign-in and dashboard layout.
- Payment count and total simulated credits sent; neither is a real balance.
- Newest-first activity table, references and a first-use empty state.
- Browser-storage failure messages; failed saves are not reported as successful.
- Explicit labels, keyboard focus styles, live status messages and mobile layouts.
- Focused payment interface without course labels, visible password hints or request-flow teaching sections. Architecture explanations and account guidance are in the course lesson.
- No external fonts, scripts, analytics or UI framework dependencies.

Existing readiness records remain compatible: the storage key is still `payleaf-readiness-v1`.

## Two distinct applications

| | Readiness website | Full course starter |
|---|---|---|
| Location | Root `index.html` | `payleaf_starter/` |
| Runtime | Browser JavaScript | Local Python / Flask |
| Storage | Browser localStorage | Local SQLite database |
| Hosting | GitHub Pages | Localhost only |
| Fictional Alice password | `practice-only` | `AliceDemo!23` |
| Purpose | Tool and navigation readiness | Backend-focused course labs |

The full application's conceptual flow is **Browser → Application → Database**, with results returning through the application. The static website instead runs its logic in the browser and has **no backend database, real authentication or real payment processing**. It does not verify the later backend environment.

Records are separate for each browser profile and site origin. They are not shared across students or sent to instructors. Switching between a local file, localhost and the hosted site does not transfer records. Clearing browser site data can remove records.

## Repository structure

```text
.
├── index.html                 # Complete static readiness UI, styles and logic
├── README.md
├── .gitignore                 # Excludes local databases, environments and builds
└── payleaf_starter/           # Local-only Flask/SQLite source
    ├── app.py
    ├── launcher.py
    ├── requirements.txt
    ├── README.md
    ├── README_WINDOWS_EXE.md
    ├── build_windows.bat
    ├── PayLeaf.spec
    ├── static/
    ├── templates/
    └── tests/README.md        # Lab guidance, not an automated test suite
```

The lesson and separate 10-mark formative assessment remain in the course materials; this site is not an assessment submission system.

## Preview the website locally

Open `index.html` directly. If your browser blocks storage for local files, run from the repository root with Python already installed:

```bash
python -m http.server 8000 --bind 127.0.0.1
```

Open **http://127.0.0.1:8000/**. Stop the preview server with `Ctrl+C`. This serves static files; it does not start Flask. Do not expose this development server to the internet.

## Run the full starter locally

See [starter README](payleaf_starter/README.md) for Windows and Ubuntu instructions and its distinct fictional accounts. See [Windows executable instructions](payleaf_starter/README_WINDOWS_EXE.md) for local builds.

Virtual environments, executable/build output and database records are not committed. Running the starter with `python app.py` creates its synthetic SQLite database.

**Safety:** The Flask starter is deliberately incomplete teaching software with public training credentials and a development secret key. It lacks several production controls. Keep it bound to `127.0.0.1`; do not publicly deploy it. GitHub Pages cannot run Flask or Python. Publishing source does not deploy the backend.

## GitHub Pages deployment

Pages uses **main → / (root)**. After an authorised push:

1. Check the repository's Pages deployment under **Actions** or **Settings → Pages**.
2. Wait for deployment to succeed.
3. Open the live URL and hard-refresh with `Ctrl+F5` if an older layout appears.
4. Verify login, a payment, counters, reload persistence, sign-out and reset. Check a narrow/mobile viewport and keyboard navigation.

`main` has an active owner-only-update ruleset with an administrator bypass. Currently Kalvium-Program is the sole administrator. Granting additional administrator access also grants bypass capability. Commit author text alone does not enforce repository access.

## Troubleshooting

- **404:** Confirm Pages publishes the main branch's root and that the build succeeded.
- **GitHub shows HTML source:** Open the live `github.io` URL, not the repository file view.
- **Cannot save:** Check the on-page error and permitted site storage; use an approved normal browser profile. Do not disable institutional security controls.
- **Payments missing on another device:** Expected; records are local to each browser/site origin.
- **Wrong password:** Static and Flask editions use different fictional credentials; see the table above.
- **Reset:** Permanently clears only this readiness demo's local records after confirmation, not lesson files or the Flask database.

## Validation scope

JavaScript syntax and scripted DOM/storage behaviour can be checked without a browser. These checks do not replace visual, keyboard, mobile and real-browser testing. The local Flask starter's `tests/README.md` contains guidance, not executable test coverage. A successful Pages build does not prove backend security or functionality.
