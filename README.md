# SentinelBank

A secure-banking lab built around **SQL Server**: database design, SQL-injection defenses,
fraud scoring, protection against man-in-the-middle attacks, a monitoring dashboard (Dash and Plotly),
and a foundation for automation and an AI agent with guardrails.

Stack: SQL Server, Python, Jupyter notebooks in Visual Studio Code, PowerShell on Windows.

## Status

| Phase | Content | Status |
|---|---|---|
| 1 | Database: schemas, tables, constraints, indexes, views, triggers, encryption | Scripts and notebook ready |
| 2 | SQL injection: secure procedures, least-privilege roles, attack lab | Scripts and notebook ready |
| 3 | API (Flask) | Planned |
| 4 | Fraud scoring (PaySim dataset, LightGBM) | Analysis done outside this repository, integration planned |
| 5 | Man-in-the-middle hardening (TLS) | Planned |
| 6 | Dashboard (Dash and Plotly) | Planned |
| 7 | Automation and AI agent | Designed in the database, code planned |
| 8 | Deployment on Windows | Planned |

## Quick start (PowerShell)

```powershell
git clone https://github.com/<your-user>/sentinelbank.git
cd sentinelbank
powershell -ExecutionPolicy Bypass -File .\scripts\windows\bootstrap.ps1   # venv, packages, .env, unit tests
notepad .env                                                                # set SQLSERVER_HOST
.\.venv\Scripts\Activate.ps1
python -m sentinelbank check-connection
code .                                                                      # then open notebooks\01_database_setup.ipynb
```

Details: [docs/01_environment_setup.md](docs/01_environment_setup.md).

## Repository layout

```
sql/                  numbered, re-runnable T-SQL scripts
  01_database/        database, schemas, tables, indexes, views, triggers, encryption, demo data
  02_sql_injection/   secure procedures, roles and permissions, lab and attack simulations
notebooks/            one notebook per phase (run cell by cell)
src/sentinelbank/     Python package: configuration, SQL Server access, script runner, CLI
tests/                unit tests and repository hygiene checks (no SQL Server needed)
scripts/windows/      PowerShell: bootstrap and database deployment
docs/                 documentation (docs/ar has an Arabic step-by-step guide)
automation/ agent/ deploy/   planned components, with their design rules
.github/workflows/    continuous integration
```

## Principles

- **Defense in depth**: the database enforces its own rules even if the application is compromised.
- **Least privilege**: one role per component, schema-level and column-level permissions.
- **No secrets in git**: passwords come from `.env` or prompts; SQL scripts use `$(Variable)` placeholders.
- **Re-runnable scripts**: every SQL script can be run again safely.
- **Humans approve risky actions**: automation and the agent only propose (`ops.ActionQueue`).

## Known limitations

- The SQL scripts have not yet been run end-to-end on a live SQL Server instance. Run notebook 01 and open an issue if anything fails.
- The dataset used for fraud detection (PaySim) is simulated; its results are an upper bound.
- No license has been chosen yet. Add a `LICENSE` file before publishing.

## Development

```powershell
python -m pytest -q
```

Continuous integration runs the same tests on every push.
