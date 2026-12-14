<p align="center">
  <a href="https://www.abhyudith.dev/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
      <img alt="Abhyudith M Bharadhwaj — Data Engineer" src="./assets/banner-dark.svg" width="100%" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://www.abhyudith.dev/">Portfolio</a>
  &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/abhyudithb/">LinkedIn</a>
  &nbsp;·&nbsp;
  <a href="https://pypi.org/project/optispark/">PyPI (OptiSpark)</a>
  &nbsp;·&nbsp;
  <a href="https://drive.google.com/file/d/1MyANqPqskYXGqDYOLbohzT-4zRh1oCuh/view?usp=sharing">Resume</a>
  &nbsp;·&nbsp;
  <a href="mailto:abhyudith@gmail.com">abhyudith@gmail.com</a>
</p>

---

Data Engineer at **MiQ Digital** in Bengaluru, building terabyte-scale Databricks, PySpark, and Snowflake Lakehouse pipelines engineered for low latency, automated data quality, and cloud cost efficiency. Creator of **OptiSpark** (`pip install optispark`) and **Pulse Atlas**.

### Production Engineering (MiQ Digital)

- **Lakehouse FinOps & Medallion Tuning:** Cut Databricks compute and DBU spend by **30%** across **1TB+/day** pipelines by introducing **Delta Lake Liquid Clustering**, Z-Ordering, Photon, broadcast hints, and incremental `MERGE` compaction on AWS S3.
- **Enterprise Pipeline Ownership:** Own end-to-end **PySpark, Databricks Workflows, Delta Lake, Unity Catalog, and Snowflake** delivery across four programmatic consumer domains (*Watching, Browsing, Buying, Social*).
- **Databricks Genie Optimization:** Curated Unity Catalog semantic metadata and partitioned Gold views, accelerating Genie SQL runtime by **60%+** for **60+ daily analysts and traders**.
- **Async Crawling & Multi-Agent AI:** Built a high-throughput Python `asyncio` crawler spanning **1.5M+ contextual URLs**, alongside a separate multi-agent **Claude** pipeline on **AWS Bedrock Agents** automating contextual-to-brand taxonomy mapping for DV360 and The Trade Desk.
- **Automated Incident Triage:** Integrated **Slack** pipeline alerts with **Cursor** to diagnose failures from notifications, push fixes for minor code defects, and route complex changes for human approval.
- **Geospatial Spark & Vector Search (Intern):** Productionized Data Science prototypes into distributed Apache Spark pipelines on AWS and built an OpenSearch VectorDB pipeline indexing `MiniLM L12 v2` embeddings for low-latency `kNN` retrieval.

---

### Selected Projects & Live Deployments

> All live web apps, interactive pipeline DAGs, and architecture sandboxes are also embedded at **[abhyudith.dev/projects](https://www.abhyudith.dev/projects)**.

| Project | What It Does | Stack | Links |
| :--- | :--- | :--- | :--- |
| **[OptiSpark](https://github.com/Radom12/OptiSpark)** | PySpark optimization copilot diagnosing Zstd EventLogs & Py4J Catalyst skew inside a static Python `ast.NodeVisitor` read-only sandbox + 50MB OOM cap. | PySpark, Py4J, Python AST, FastAPI, Gemini | [Live Sandbox](https://www.abhyudith.dev/projects?inspect=optispark) · [PyPI](https://pypi.org/project/optispark/) · [Source](https://github.com/Radom12/OptiSpark) |
| **[Pulse Atlas](https://github.com/Radom12/pulse-atlas)** | Async HTTP/2 crawler across 5,000+ ATS boards & WARN filings into DuckDB + Polars Medallion tables & atomic Parquet snapshots on a 3D MapLibre globe. | Python `httpx`, DuckDB, Polars, Parquet, Next.js, MapLibre GL | [Live App](https://pulse-atlas-liard.vercel.app) · [Source](https://github.com/Radom12/pulse-atlas) |
| **[Apartment Management System](https://github.com/Radom12/DBMS-Apartment-Management-System-Project)** | 13-table normalized 3NF relational property, lease, parking, service dispatch, and billing suite across 4 role portals (Admin, Owner, Tenant, Employee). | MySQL 8, Normalized 3NF, PHP 8 | [Live App](https://apartment-management-abhyudith.vercel.app) · [Source](https://github.com/Radom12/DBMS-Apartment-Management-System-Project) |
| **[AI Resume Analyzer](https://github.com/Radom12/AI_Resume_Analyzer)** | ATS resume parser & role scorer with skill gap detection, job matching, downloadable scorecards, feedback tracking, and cohort analytics. | Python, spaCy `PhraseMatcher`, NLTK, Scikit-Learn, MySQL, Plotly | [Live App](https://ai-resume-analyzer-abhyudith.vercel.app) · [Source](https://github.com/Radom12/AI_Resume_Analyzer) |
| **[Visio Text](https://github.com/Radom12/Real-Time-Video-Captioning)** | Real-time video accessibility captioning studio pairing frame feature extraction with live subtitle overlays, Web Speech narration, and `.SRT`/`.VTT` export. | Python, Django, OpenCV, PyTorch, HF Transformers | [Live App](https://visio-text-abhyudith.vercel.app) · [Source](https://github.com/Radom12/Real-Time-Video-Captioning) |

---

### Core Engineering Stack

| Layer | Technologies |
| :--- | :--- |
| **Languages & Processing** | `Python (asyncio, AST, Polars, PyArrow)`, `SQL`, `PySpark`, `TypeScript`, `Bash` |
| **Lakehouse & Storage** | `Apache Spark (Catalyst)`, `Databricks (Unity Catalog, Workflows, Genie, Photon)`, `Delta Lake (Liquid Clustering, Medallion)`, `Snowflake`, `DuckDB`, `Parquet` |
| **AI & Search Systems** | `AWS Bedrock Agents (Claude)`, `Google GenAI (Gemini, Gemma)`, `OpenSearch VectorDB (kNN)`, `Sentence Transformers` |
| **Cloud & Backend** | `AWS (S3, Lambda, EC2, ECR, IAM)`, `Docker`, `FastAPI`, `httpx HTTP/2`, `GitHub Actions`, `MySQL`, `Vercel` |

---

<p align="center">
  Explore the interactive system walkthroughs or chat with the portfolio AI assistant at
  <a href="https://www.abhyudith.dev/"><strong>abhyudith.dev</strong></a>.
</p>
