# PayLeaf Starter Environment

PayLeaf is a **fictional, local-only payment-service simulation** for the Cybersecurity Fundamentals course. It is not a real payment product.

## Included features
- Demo login/logout
- Three roles: admin, customer and auditor
- Simulated payment records (no money moves)
- Transaction history
- Activity logs
- SQLite database created automatically
- Password hashing and parameterised SQL queries in this starter baseline

## Requirements
- Python 3.10+
- Terminal / Command Prompt
- Web browser

## Windows setup
1. Extract the ZIP.
2. Open PowerShell or Command Prompt inside `payleaf_starter`.
3. Run:
   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   python -m pip install -r requirements.txt
   python app.py
   ```
4. Visit `http://127.0.0.1:5000`.

## Ubuntu / WSL setup
1. Open a terminal in `payleaf_starter`.
2. Run:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   python app.py
   ```
3. Visit `http://127.0.0.1:5000`.
If virtual-environment support is missing, install the Ubuntu package `python3-venv`.

## Demo accounts
| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `AdminDemo!23` |
| Customer | `alice` | `AliceDemo!23` |
| Customer | `bob` | `BobDemo!23` |
| Auditor | `auditor` | `AuditDemo!23` |

These are public training credentials. Never use them for a real service.

## First walkthrough
1. Log in as `alice`.
2. Record a simulated payment to `Bob`.
3. Confirm it appears in the dashboard.
4. Log out and sign in as `auditor`.
5. Open Activity logs and confirm the events appear.
6. Sign in as `admin` and inspect the demo users.

## Reset
Stop the server with Ctrl+C, delete `payleaf.db`, then run `python app.py` again. The database and demo accounts will be recreated.

## Safety and limitations
- The server binds to `127.0.0.1` and is intended for use on the same computer.
- Payment actions create demonstration records only.
- Use fictional data only. Do not enter real banking or personal information.
- Do not expose this development server to the internet.
- This is a teaching starter, not production-ready software. It does not yet implement all course controls, including CSRF protection, MFA/TOTP, login rate limiting, production HTTPS, key management or centralised logging.
- The built-in secret key is for local demonstration only. For any shared deployment, configure a unique `PAYLEAF_SECRET_KEY` and review the deployment security settings.

## Course extension plan
Use this baseline for later labs: threat modelling; Linux and network hardening; controlled vulnerable code examples and fixes; MFA and cryptography exercises; sample logs, detection rules and incident response.


## No-Python Windows version for students

The course team can create a standalone `PayLeaf.exe` using the included `build_windows.bat` on a Windows build computer. Students then only download and run that executable; they do not need Python or VS Code. See `README_WINDOWS_EXE.md` for the build and student instructions.
