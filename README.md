# NeuroHire AI

Evidence-based recruitment intelligence and technical interview preparation, built with Streamlit, LangGraph, Gemini, GitHub API and Pydantic.

## What it does

- Extracts text from text-based PDF resumes.
- Dynamically extracts candidate skills and evidence from the submitted resume.
- Dynamically extracts role requirements and relative importance from the submitted job description.
- Compares requirements against supplied evidence and classifies each as matched, partially evidenced or not evidenced.
- Calculates a transparent weighted evidence-coverage score. This is not a hiring probability or a hire/reject recommendation.
- Optionally inspects public GitHub profile and repository metadata.
- Generates role-specific technical interview questions and development suggestions.
- Produces a downloadable PDF report.

## Architecture

`app.py` handles the Streamlit interface. `neurohire/graph.py` builds the LangGraph workflow: candidate analysis → job analysis → GitHub intelligence → evidence matching → deterministic score calculation → interview generation → development recommendations. Pydantic models validate structured model outputs. Resume parsing, GitHub access and PDF generation are isolated in separate service modules. `mcp_server.py` exposes the GitHub inspection service as a standalone MCP tool server.

The Streamlit app calls the shared GitHub service directly; it does not claim to be an MCP client. Run the MCP server separately when connecting an MCP-compatible client.

## Requirements

- Python 3.10 or newer
- A Gemini API key
- Optional GitHub personal access token for higher API rate limits

## Local setup (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set `GOOGLE_API_KEY`. Never commit `.env` or share API keys. Then run:

```powershell
streamlit run app.py
```

## Run tests

```powershell
pytest -q
```

## Run the standalone MCP server

```powershell
python mcp_server.py
```

The MCP server exposes `inspect_public_github_profile(username)`. The Streamlit app currently uses the same GitHub service module directly. This separation avoids pretending that an in-process Python import is MCP protocol communication.

## Deploy on Streamlit Community Cloud

1. Push this project to a private or public GitHub repository. Do not include `.env`.
2. Create a Streamlit Community Cloud app and select this repository, branch and `app.py`.
3. In the app's Secrets settings, add:

```toml
GOOGLE_API_KEY = "your-real-key"
GEMINI_MODEL = "gemini-2.5-flash"
# Optional
GITHUB_TOKEN = "your-github-token"
```

4. Deploy and test with a synthetic resume and a sample job description before processing real candidate data.

The app reads local environment variables and falls back to Streamlit secrets in the hosted runtime.

## Important limitations and responsible use

- This version supports text-based PDFs; scanned resumes need OCR, which is not included.
- Gemini free-tier availability, model access, rate limits and terms can change. Check the current Google AI pricing and data-use terms before production use.
- Candidate documents are not saved in a database by this application. The current session and hosting platform may still process data in memory or logs; do not describe this as zero data retention.
- Do not upload candidate data without a lawful basis and appropriate notice/consent. Minimize personal data and avoid sending unnecessary identifiers to an external model.
- AI outputs can be incomplete or incorrect. Verify extracted evidence and all report content.
- Missing evidence is not proof that a candidate lacks a skill. Use this tool as decision support only; never make an automated hiring decision from its score.
- Public GitHub metadata does not prove that the candidate authored a repository or has a particular proficiency.
- Before real recruitment use, conduct privacy, security, bias, accessibility and legal reviews appropriate to your jurisdiction.

## Environment variables

| Variable | Required | Default | Purpose |
|---|---|---|---|
| `GOOGLE_API_KEY` | Yes | — | Gemini authentication |
| `GEMINI_MODEL` | No | `gemini-2.5-flash` | Gemini model identifier |
| `GITHUB_TOKEN` | No | — | Optional GitHub API authentication |
| `MAX_RESUME_CHARS` | No | `45000` | Maximum resume text passed to the workflow |
| `MAX_JOB_CHARS` | No | `25000` | Reserved job-description limit |
| `GITHUB_REPO_LIMIT` | No | `8` | Maximum repositories inspected (capped at 20) |
