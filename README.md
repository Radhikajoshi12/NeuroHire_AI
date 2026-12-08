# 🧠 NeuroHire AI
### Evidence-Based Recruitment Intelligence & Technical Assessment Platform

NeuroHire AI is an AI-powered candidate assessment platform that analyzes resumes against job descriptions, evaluates skill evidence, identifies competency gaps, and generates personalized technical interview questions and development recommendations.

Built using **Python, Streamlit, LangGraph, LangChain, Google Gemini, Pydantic, and FastMCP**.

---

## 🚀 Key Features

- **Resume Parsing:** Extracts text and candidate information from uploaded PDF resumes.
- **Candidate Profiling:** Dynamically identifies technical skills, experience, projects, and supporting evidence.
- **Job Description Analysis:** Extracts role-specific requirements, importance levels, and technical competencies.
- **Evidence-Based Matching:** Classifies job requirements as matched, partially evidenced, or not evidenced.
- **Weighted Evidence Scoring:** Calculates a transparent score based on requirement importance and evidence classification.
- **GitHub Intelligence:** Optionally retrieves public GitHub profile and repository metadata.
- **AI-Generated Interview Kit:** Generates role-specific technical questions, evaluation points, difficulty levels, and follow-up questions.
- **Development Recommendations:** Identifies strengths, competency gaps, and suggested improvement areas.
- **PDF Assessment Reports:** Generates downloadable candidate assessment reports.

## 🏗️ System Architecture

```text
              Resume PDF + Job Description
                          |
                          v
                 Resume Parsing
                          |
                          v
                 Candidate Analysis
                          |
                          v
                  Job Analysis
                          |
                          v
               GitHub Intelligence
                          |
                          v
                Evidence Matching
                          |
                          v
              Weighted Score Calculation
                          |
                          v
                Interview Generation
                          |
                          v
              Development Recommendations
                          |
                          v
                 PDF Assessment Report
```

### Multi-Agent Workflow

The assessment workflow is orchestrated using **LangGraph** and consists of specialized processing stages:

1. Candidate Analysis Agent
2. Job Analysis Agent
3. GitHub Intelligence
4. Evidence Matching Agent
5. Deterministic Score Calculation
6. Interview Generation Agent
7. Development Recommendations Agent

Pydantic schemas validate structured LLM outputs, while separate service modules handle resume parsing, GitHub API integration, and PDF generation.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| AI / LLM | Google Gemini |
| Agent Orchestration | LangGraph |
| LLM Framework | LangChain |
| Data Validation | Pydantic |
| Resume Processing | PyPDF |
| Developer API Integration | GitHub API, PyGithub |
| Agent Tool Integration | FastMCP |
| PDF Generation | ReportLab |
| Containerization | Docker |
| Testing | Pytest |

## 📁 Project Structure

```text
NeuroHire_AI/
│
├── neurohire/
│   ├── __init__.py
│   ├── config.py
│   ├── errors.py
│   ├── github_service.py
│   ├── graph.py
│   ├── report_generator.py
│   ├── resume_parser.py
│   └── schemas.py
│
├── tests/
│   ├── test_resume_parser.py
│   └── test_scoring.py
│
├── app.py
├── mcp_server.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── .env.example
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or newer
- Google Gemini API key
- Git (for cloning the repository)

### 1. Clone the repository

```bash
git clone https://github.com/Radhikajoshi12/NeuroHire_AI.git
cd NeuroHire_AI
```

### 2. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

```env
GOOGLE_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
GITHUB_TOKEN=
MAX_RESUME_CHARS=45000
MAX_JOB_CHARS=25000
GITHUB_REPO_LIMIT=8
```

Replace the placeholder with your actual Gemini API key.

**Important:** Never upload `.env` or API keys to GitHub.

### 4. Run the application

```bash
py -m streamlit run app.py
```

The application will open in your browser.

## 🐳 Docker Support

NeuroHire AI includes a Dockerfile for containerized deployment.

Build the Docker image:

```bash
docker build -t neurohire-ai .
```

Run the container:

```bash
docker run -p 7860:7860 --env-file .env neurohire-ai
```

Open `http://localhost:7860` in your browser.

Docker must be installed on the machine performing these commands. Alternatively, a compatible hosting platform can build the image remotely from the Dockerfile.

## 🧪 Testing

Run the automated test suite using:

```bash
py -m pytest -q
```

## 🔌 Model Context Protocol (MCP)

The project includes a standalone FastMCP server that exposes a GitHub inspection tool:

`inspect_public_github_profile(username)`

Run the MCP server separately:

```bash
py mcp_server.py
```

The Streamlit application currently uses the shared GitHub service directly. The MCP server is a separate integration endpoint for MCP-compatible clients.

## 🔐 Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `GOOGLE_API_KEY` | Yes | — | Gemini API authentication |
| `GEMINI_MODEL` | No | `gemini-2.5-flash` | Gemini model selection |
| `GITHUB_TOKEN` | No | — | Optional GitHub API authentication |
| `MAX_RESUME_CHARS` | No | `45000` | Maximum resume text length |
| `MAX_JOB_CHARS` | No | `25000` | Maximum job description length |
| `GITHUB_REPO_LIMIT` | No | `8` | Maximum public repositories inspected |

## ⚖️ Responsible AI and Limitations

- NeuroHire AI provides evidence-based assessment assistance, not automated hiring decisions.
- Evidence coverage is not a hiring probability or a candidate suitability guarantee.
- Missing resume evidence does not establish that a candidate lacks a particular skill.
- AI-generated assessments and recommendations should be independently verified.
- Public GitHub metadata does not establish repository authorship or technical proficiency.
- The current resume parser supports text-based PDFs; scanned documents requiring OCR are not supported.
- Candidate information should only be processed with appropriate authorization and consent.
- External LLM services may process submitted resume and job description content. Review applicable privacy and data-use terms before using real candidate information.

## 👩‍💻 Author

**Radhika Joshi**

Artificial Intelligence and Data Science Graduate

GitHub: [@Radhikajoshi12](https://github.com/Radhikajoshi12)

---

*NeuroHire AI — Turning candidate information into structured, evidence-based technical assessments.*
