# GenAI Cold Email Generator

An AI-powered Streamlit application that generates tailored professional cold emails from a job posting and a user's portfolio. It uses a Groq-hosted language model to extract job requirements, ChromaDB to retrieve relevant portfolio links, and an optional humanizer step to make the final email sound more natural.

## Live Demo

**Streamlit App:** https://cold-email-generator-du9dbvjfpxt8jbfmrxcfeu.streamlit.app/

**GitHub Repository:** https://github.com/Chetanbhagat21/Cold-Email-Generator

## Overview

Writing a relevant cold email for every job opportunity can take time. This application helps automate the first draft by combining information from a job description with relevant work or project links from a portfolio CSV.

The user can provide a job posting URL or paste the job description manually. The application extracts important job details, finds relevant portfolio links, and generates a concise email with a call to action.

## Features

- **Job description input:** Use a job posting URL or paste the description manually.
- **Job information extraction:** Extracts the role, company, experience requirement, and skills into structured JSON.
- **Portfolio upload:** Upload a CSV file containing skills and their related links.
- **Semantic portfolio matching:** Uses ChromaDB to retrieve portfolio links relevant to the extracted job skills.
- **AI-generated email:** Creates a professional cold email using the extracted job information and matched portfolio links.
- **Optional humanizer:** Rewrites the generated email in a more natural, conversational, and professional tone.
- **Streamlit interface:** Simple web interface for entering job information and reviewing the generated result.

## Application Workflow

1. Upload the portfolio CSV file in the sidebar.
2. Optionally enable **Human-like Email**.
3. Paste a job posting URL, or enter the job description manually.
4. Select **Generate Cold Email**.
5. The application extracts job details and required skills.
6. ChromaDB retrieves relevant portfolio links.
7. The language model generates the cold email.
8. If the humanizer option is enabled, the email is rewritten to sound more natural.
9. Review the job details, portfolio links, and final email in the application.

## Screenshots

### Before generation

The initial application screen, where the user uploads a portfolio CSV and provides a job URL or job description.

![Application input screen](screenshots/01-before.webp)

### Extracted job details

The application displays the extracted role, company, experience requirement, and skills.

![Extracted job details](screenshots/02-job-details.webp)

### Extracted skills

A closer view of the skills identified from the job description.

![Extracted skills](screenshots/03-extracted-skills.webp)

### Generated cold email

The application displays the portfolio links selected by the retrieval step and the generated email.

![Generated cold email](screenshots/04-generated-email.webp)

## Technology Stack

| Component | Technology |
|---|---|
| User interface | Streamlit |
| Programming language | Python |
| Language model integration | LangChain |
| LLM provider | Groq |
| Configured model | `openai/gpt-oss-120b` |
| Vector database | ChromaDB |
| Data handling | Pandas |
| Job page extraction | Requests, BeautifulSoup |
| Structured job information | JSON |

## Portfolio CSV Format

The application expects a CSV file with these two column names:

- `skill` — a skill, project area, or area of expertise.
- `link` — the corresponding portfolio or project URL.

Example:

```csv
skill,link
Machine Learning,https://example.com/machine-learning-project
Python,https://example.com/python-project
Data Analysis,https://example.com/data-analysis-project
```

Use your own project descriptions and valid links. The sample URLs above are placeholders.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Chetanbhagat21/Cold-Email-Generator.git
cd Cold-Email-Generator
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure the Groq API key

Create a file at:

```text
.streamlit/secrets.toml
```

Add your key:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Replace the placeholder with your own Groq API key.

**Security:** Never commit `secrets.toml`, API keys, or other credentials to GitHub. Configure `GROQ_API_KEY` through Streamlit secrets when deploying the application.

### 5. Run the application

```bash
python -m streamlit run app.py
```

Streamlit will provide a local URL in the terminal. Open that URL in your browser.

## Requirements

The main dependencies are listed in `requirements.txt`. The ChromaDB and Tokenizers versions are pinned to maintain a compatible deployment environment.

- Streamlit
- LangChain
- LangChain Core
- LangChain Groq
- ChromaDB
- Tokenizers
- Pandas
- Requests
- BeautifulSoup4

## Deployment

The application is deployed using Streamlit Community Cloud.

For your own deployment:

1. Push the project to a GitHub repository.
2. Open Streamlit Community Cloud and create a new app.
3. Select the repository, branch, and `app.py` as the main file.
4. Add `GROQ_API_KEY` in the app's Secrets settings.
5. Deploy the application.

Do not upload your local `.streamlit/secrets.toml` file to the repository.

## Project Structure

```text
Cold-Email-Generator/
├── app.py
├── requirements.txt
├── README.md
├── screenshots/
│   ├── 01-before.webp
│   ├── 02-job-details.webp
│   ├── 03-extracted-skills.webp
│   └── 04-generated-email.webp
└── .streamlit/
    └── secrets.toml  # Local secret file; do not commit
```

The `screenshots/` directory is for the README images. The `.streamlit/secrets.toml` file is created locally or configured through the deployment platform; it should not be pushed to GitHub.

## Important Notes

- The portfolio CSV must contain the exact column names `skill` and `link`.
- A job URL must be accessible to the application's page-fetching request. Some websites may block automated requests; in that case, paste the job description manually.
- Generated emails are drafts. Review the role, company, skills, portfolio links, experience claims, achievements, and contact details before using or sending an email.
- The application uses an in-memory ChromaDB client in the current implementation; portfolio data is loaded when the generation workflow runs.

## Future Improvements

- Add stronger CSV validation and clearer input error messages.
- Improve job-page extraction for websites that restrict automated access.
- Add controls to edit the generated email before copying or exporting it.
- Improve retrieval evaluation and portfolio matching for larger portfolios.
- Add automated tests for the extraction, retrieval, and generation workflow.

## Author

**Chetan Bhagat**

- GitHub: [Chetanbhagat21](https://github.com/Chetanbhagat21)
- LinkedIn: [chetan-bhagat](https://www.linkedin.com/in/chetan-bhagat-3555b4318/)
