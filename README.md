# Claude

Small Python scripts that call the Claude API with the Anthropic SDK, plus setup notes for the `ant` CLI.

Written for: you, on Windows with Git Bash or PowerShell.

## Scripts

| File | What it does |
|---|---|
| `hello.py` | Prints the Python SDK version. Use it to check the install. |
| `first_call.py` | Sends one question to `claude-haiku-5-5` and prints the answer, the stop reason, token counts and the raw response. |

## Prerequisites

- Python 3.9 or newer, with `venv`
- Git
- An Anthropic API key from the [Claude Platform console](https://platform.claude.com)

## Setup

Run these from the project folder.

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/Scripts/activate        # Git Bash on Windows
```

```powershell
.\.venv\Scripts\Activate.ps1         # PowerShell
```

On macOS or Linux, use `source .venv/bin/activate`.

Install the packages:

```bash
pip install -r requirements.txt
```

The pinned versions are `anthropic==1.13.0` and `python-dotenv==1.2.4`, plus their dependencies.

## API key

1. Copy the template:

   ```bash
   cp .env.example .env
   ```

2. Open `.env` and paste your key after `ANTHROPIC_API_KEY=`.

`.env` is listed in `.gitignore`, so git won't commit it. Never paste the key into a script or commit it.

## Run

```bash
python hello.py
python first_call.py
```

`first_call.py` reads the key from `.env` through `python-dotenv`. A successful run prints one sentence, then `stop_reason`, token counts and the request id.

## Optional: the `ant` CLI

`ant` is Anthropic's command-line client. Install it, then log in once:

```bash
curl -fsSL https://platform.claude.com/install/ant.sh | sh
ant auth login
```

Send a test message:

```bash
ant messages create --model claude-opus-5-5 --max-tokens 1024 --message "{role: user, content: 'Hello, world'}"
```

## Updating the pinned packages

After you install or upgrade a package, regenerate the lock file:

```bash
pip freeze > requirements.txt
```

In Windows PowerShell, `>` saves the file as UTF-16. pip reads that, but other tools may not, so prefer `pip freeze | Out-File -Encoding utf8 requirements.txt` in PowerShell.

## Troubleshooting

- **`AuthenticationError` or `api_key` missing:** check that `.env` exists in the folder you run from and that the key is on the `ANTHROPIC_API_KEY=` line with no spaces or quotes.
- **`ModuleNotFoundError: anthropic`:** the virtual environment isn't active. Activate it and run `pip install -r requirements.txt` again.
- **`command not found: ant`:** open a new terminal after installing, so the updated `PATH` is loaded.
