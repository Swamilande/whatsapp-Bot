# EngineerX Auto Agent

EngineerX Auto Agent is a lightweight automation system that finds opportunities (internships, hackathons, webinars), summarizes them using an AI model, deduplicates previously posted items, and posts summarized updates to a WhatsApp community via the WhatsApp Cloud API. The system runs on a schedule using APScheduler and stores a local cache to prevent reposting.

This repository is designed to be runnable locally with mocked external integrations so you can try it without API keys.

## Quick start

1. Create a virtual environment and install dependencies:

```powershell
; python -m venv .venv
; .\.venv\Scripts\Activate.ps1
; pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and fill in keys if you have them. The system will run with mocks if no keys are present.

3. Run the agent once:

```powershell
; python main.py
```

4. To run tests:

```powershell
; pytest -q
```

## Structure

Top-level structure matches the project requirements. See `config/sources.json` for example scraping rules.

## Notes

- External calls to OpenAI and WhatsApp are mocked when keys are missing.
- Logs are written to `data/logs/agent.log`.
