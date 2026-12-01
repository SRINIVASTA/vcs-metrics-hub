# GitHub Portfolio Analytics

A local web application (`http://localhost:8501`) for aggregating, filtering, and archiving cross-repository traffic and clone telemetry across your version control account using Streamlit, Pandas, Requests, and Plotly.

## About

GitHub Portfolio Analytics provides a lightweight, local-first telemetry pipeline for collecting 14-day page view and Git clone statistics across all owned repositories, isolating external human visitors from owner maintenance, and persisting historical CSV snapshots without external cloud dependencies.

Built and maintained by [T A Srinivas (@SRINIVASTA)](https://github.com), this repository hosts a Streamlit sidebar gateway, a paginated GitHub REST API client, a deduplicating analytics engine with local CSV storage, and interactive Plotly trend visualizations.

### ⭐ Show Your Support

If you clone, test, or build upon **GitHub Portfolio Analytics**, please consider giving this repository a **Star ⭐** on GitHub—it helps others discover the project and supports continued development!


<img src="assets/desktop.png" width="100%">

## Modules in this repo

| Module | Description |
| :--- | :--- |
| `config.py` | Centralizes API base endpoints (`https://api.github.com`), cache TTL intervals (`3600s`), and HTTP request timeout thresholds. |
| `github_client.py` | Authenticates via Personal Access Token, dynamically resolves the account owner, paginates across all public and private repositories, and fetches 14-day view and clone payloads. |
| `analytics.py` | Transforms raw JSON payloads into structured daily records, calculates owner-excluded visitor counts (`max(0, uniques - 1)`), and merges deduplicated rows into `data/traffic_history.csv`. |
| `ui_components.py` | Renders executive KPI metric cards, multi-repository Plotly line and bar trend tabs, and responsive dark-mode layouts. |

### Architecture & Workflow

```mermaid
flowchart TD
    subgraph User_Interface_Layer["User Interface Layer - Localhost 8501"]
        A["app.py<br>Streamlit Sidebar Gateway"] e1@-->|"Step 1 - Load Local PAT Secret"| B[".streamlit/secrets.toml<br>Authenticated Token Store"]
        A e2@-->|"Step 2 - Trigger Sync or Filter"| C["github_client.py<br>Paginated REST API Client"]
    end

    subgraph Ingestion_Analytics_Layer["API Ingestion and Analytics Layer"]
        C e3@-->|"Raw Views & Clones JSON"| D{"Cached Payload Valid?"}
        D e4@-->|"No - Fetch Live 14d Window"| E["analytics.py<br>Visitor Math & Deduplicator"]
        D e5@-->|"Yes - Reuse TTL Cache"| E
        E e6@-->|"Read & Merge History"| F[("data/traffic_history.csv<br>Persistent Local Archive")]
    end

    subgraph Visualization_Layer["Interactive Telemetry Layer"]
        F e7@-->|"Filtered Date & Repo Slice"| G["app.py Sidebar Filters<br>Date, Visibility & External Toggle"]
        G e8@-->|"Aggregated Metrics"| H["ui_components.py<br>KPI Cards & Plotly Trend Charts"]
        H e9@-->|"Rendered Dashboard"| I["Local Browser Output<br>http://localhost:8501 + Audit Log"]
    end

    e1@{ animate: true }
    e2@{ animate: true }
    e3@{ animate: true }
    e4@{ animate: true }
    e5@{ animate: true }
    e6@{ animate: true }
    e7@{ animate: true }
    e8@{ animate: true }
    e9@{ animate: true }
```

### Key Capabilities

* **Cross-Repository Discovery & Visibility Filtering:** Automatically scans all owned public and private repositories without hardcoding usernames, with instant sidebar filtering by visibility (`All`, `Public`, `Private`) or specific project names.
* **Owner-Excluded Visitor Estimation:** Separates routine repository maintenance from genuine outside attention by computing estimated external visitors (`max(0, unique_visitors - 1)`) alongside automated bot clone counts.
* **Persistent Local Historical Archive:** Appends each rolling 14-day API sync into `data/traffic_history.csv` with `(Date, Repository)` deduplication so historical telemetry is preserved permanently on disk.

## Repository Structure

```text
vcs-metrics-hub/
├── .streamlit/
│   └── config.toml               # Corporate GitHub Dark theme and headless server settings
│   
├── src/
│   ├── __init__.py               # Core telemetry package initializer
│   ├── config.py                 # API endpoint URL, cache TTL, and timeout constants
│   ├── github_client.py          # GitHub REST API wrapper with dynamic owner lookup
│   ├── analytics.py              # Data normalization, external visitor math, and CSV persistence
│   └── ui_components.py          # Executive KPI cards and interactive Plotly trend charts
├── .gitignore                    # Ignores secrets.toml, venv/, __pycache__/, and local CSV logs
├── app.py                        # Main Streamlit web UI with sidebar controls and audit log
├── LICENSE                       # MIT License — Copyright (c) 2026 T A Srinivas
├── requirements.txt              # Python dependencies (streamlit, requests, pandas, plotly)
└── README.md                     # Setup guide, usage instructions, and architecture diagram
```

## Installation & Local Setup

You can clone and run VCS Metrics Hub locally across Windows, macOS, and Linux:

### 1. Clone the repository

```bash
git clone https://github.com/vcs-metrics-hub.git
cd vcs-metrics-hub
```

### 2. Set up Python environment

```bash
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS / Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```


### 3. Launch the application

```bash
streamlit run app.py
```

Open your browser and navigate to `http://localhost:8501`.

## License

This repository is licensed under the [MIT License](LICENSE) — Copyright (c) 2026 [T A Srinivas](https://github.com).

## Disclaimer

This project is intended for personal repository analytics, portfolio monitoring, and developer telemetry. Users are responsible for securing their Personal Access Tokens locally and adhering to GitHub API rate limits and terms of service.

## ⭐ Support & Contribution

If you clone, test, or build upon this repository, please consider giving it a **Star (⭐)** on GitHub—it helps others discover the project and supports continued development.

- **Found a bug or have an idea?** Open an [Issue](https://github.com).
- **Want to improve the code?** Feel free to **Fork** this repository and submit a Pull Request.
- **Lead Architect & Developer:** T A Srinivas ([@SRINIVASTA](https://github.com))

* **Lead Architect & Developer:** [Srinivasta](https://github.com/SRINIVASTA)

### 🌐 Let’s Connect

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/srinivas-t-a-557637119/)
[![Kaggle](https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/srinivasta)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:tasrinivass@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/srinivasta)
[![Website](https://img.shields.io/badge/Website-000000?style=for-the-badge&logo=website&logoColor=white)](https://srinivasta.github.io)

💡 *Engineered with automated telemetry pipelines to bridge the gap between ephemeral GitHub API metrics and persistent portfolio analytics.*
