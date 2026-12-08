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

Do not upload or publicly deploy the separate vulnerable PayLeaf backend here.
