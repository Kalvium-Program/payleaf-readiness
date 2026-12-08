# PayLeaf Readiness

Browser-only fictional payment simulation for Kalvium cybersecurity prerequisite LU 0.1.

## Open

Open `index.html` in a browser, or enable GitHub Pages under **Settings → Pages → Deploy from a branch → main → / (root)**.

After deployment, use the exact website URL shown in Pages settings. Expected default: https://kalvium-program.github.io/payleaf-readiness/

## Fictional account

- Username: `alice`
- Password: `practice-only`

These intentionally public values demonstrate navigation, not secure authentication. Never enter real passwords or personal/payment information.

## Scope

No real payments, backend server, database or shared records. Application logic runs in the browser; synthetic payment records persist in that browser's localStorage. Separate browser profiles have separate records. Reset deletes only this simulation's saved records after confirmation.

Conceptual Browser → Application → Database flow describes the full course application, not this static implementation. This demo does not verify the later backend labs.

## Local-only full course starter

The `payleaf_starter/` folder contains the Flask/SQLite starter source, templates, static files and Windows build instructions. See [starter setup instructions](payleaf_starter/README.md).

This source is provided for downloading and running locally on `127.0.0.1:5000` only. GitHub Pages cannot run Python or Flask. Publishing this repository does not deploy the backend; the Pages homepage remains the browser-only simulation above.

The full starter uses different fictional credentials: see its own README. Do not use real credentials or data. Its built-in development key and incomplete security controls are intentional local-lab limitations, not production settings.

Virtual environments, build output, executables and database records are excluded. The starter creates a new synthetic SQLite database when run using `python app.py`. Windows executable builds can be generated locally using the included instructions.

Do not publicly host the vulnerable backend service. Source distribution is not permission to expose a running lab application to the internet.
