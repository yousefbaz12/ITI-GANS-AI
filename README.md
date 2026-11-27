
<div align="center">

# ITI GANS-AI

### My journey through the ITI Generative AI track

Coursework, labs, and small projects, added week by week as I learn.

![Week 1](https://img.shields.io/badge/Week%201-Finished-success?style=for-the-badge)
![Week 2](https://img.shields.io/badge/Week%202-Finished-success?style=for-the-badge)
![Week 3](https://img.shields.io/badge/Week%203-Finished-success?style=for-the-badge)
![Progress](https://img.shields.io/badge/Progress-3%2F14%20weeks-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NASA API](https://img.shields.io/badge/NASA-NeoWs%20API-0B3D91?style=for-the-badge)
![OpenAI API](https://img.shields.io/badge/OpenAI-Chat%20API-10A37F?style=for-the-badge&logo=openai)
![Platform](https://img.shields.io/badge/Windows-PowerShell-5391FE?style=for-the-badge)

[About](#about) ·
[Progress](#course-progress) ·
[Week 1](#week-1-nasa-asteroid-report) ·
[Week 2](#week-2-generative-ai-use-case-brief) ·
[Week 3](#week-3-smartprompt) ·
[Getting started](#getting-started) ·
[Roadmap](#roadmap) ·
[Repository guide](#repository-guide)

</div>

---

## Assignments

- [Task 1 — NASA](Task%201/)
- [Task 2 — LabForge AI](Task%202/)
- [Task 3 — SmartPrompt](Task%203/)

## About

Hi, and welcome! This repository is where I keep my work from the ITI Generative AI track.

The course starts with Python foundations and gradually moves towards generative AI applications, agents, retrieval, and evaluation.

A few things you'll find here:

- Python projects and practical assignments.
- Generative AI use-case analysis.
- REST API and LLM API integration.
- Token consumption and API cost analysis.
- Responsible AI and institutional data privacy.
- Setup instructions for each practical project.
- Short notes on what I learned each week.
- A roadmap of the topics still ahead.

Finished weeks are marked **Finished**, and the week I'm working on is marked **In progress**.

---

## Course progress

```text
[███░░░░░░░░░░░] 3 of 14 weeks finished (21.4%)
```

| Week | Topic | Assignment | Status |
| :--: | :---- | :--------- | :----: |
| **W1** | Python foundations | NASA Asteroid Report | **Finished** |
| **W2** | The generative AI landscape | Departmental Use-Case Brief | **Finished** |
| **W3** | Generative AI for the developer | SmartPrompt – Chat Completion API | **Finished** |
| W4 | AI-assisted coding | — | Upcoming |
| W5 | Building Gen-AI powered apps | — | Upcoming |
| W7 | Agent foundations | — | Upcoming |
| W8 | Frameworks and orchestration | — | Upcoming |
| W9 | Multi-agent teams and landscape | — | Upcoming |
| W10 | From chains to graphs | — | Upcoming |
| W11 | Tool-use and MCP | — | Upcoming |
| W12 | Retrieval science | — | Upcoming |
| W13 | Agentic RAG | — | Upcoming |
| W14 | Defensive engineering | — | Upcoming |
| W15 | Evaluation and observability | — | Upcoming |

W6 isn't in the course outline I have, so I'll add it once the topic is confirmed.

---

## Week 1: NASA asteroid report

**Status: Finished**

The first assignment was a Python program that communicates with a public REST API, processes the returned JSON data, stores each result in a small class, and prints a readable report.

I used NASA's asteroid data to practice working with real-world API responses.

### What it does

- Fetches data from NASA's NeoWs (Near Earth Object Web Service).
- Turns every asteroid into an `Asteroid` object.
- Uses a `show()` method to display asteroid information.
- Loads the API key from a local `.env` file.
- Retrieves asteroid data for September 7, 2025.

### What each report shows

| Field | Description |
| :---- | :---------- |
| Name | The asteroid's designation |
| Max diameter | Estimated maximum diameter in kilometres |
| Hazard status | Whether NASA classifies it as potentially hazardous |

### Example output

This is an illustrative example. Actual values depend on the API response.

```text
Status code: 200

Name: (2020 XY)
Estimated max diameter: 0.152 km
Potentially hazardous: False
-----------------------------
Name: (2019 AB)
Estimated max diameter: 0.431 km
Potentially hazardous: True
-----------------------------
```

### What I practiced

| Concept | Application |
| :------ | :---------- |
| HTTP requests | Calling the NASA REST endpoint |
| JSON parsing | Processing nested dictionaries and lists |
| Object-oriented programming | The Asteroid class |
| Environment variables | Protecting API credentials |
| Virtual environments | Managing project dependencies |

### How it works

```text
.env
  |
  v
NASA NeoWs API
  |
  v
JSON Response
  |
  v
Asteroid Objects
  |
  v
Terminal Report
```

### Using a different date

To retrieve asteroid information for another day, update:

- `start_date`
- `end_date`
- The date used to access `data["near_earth_objects"]`

---

## Week 2: Generative AI use-case brief

**Status: Finished**

The second assignment focuses on identifying a practical generative AI use case within the participant's own department.

Unlike the first assignment, this task focuses on understanding the business problem, evaluating the suitability of generative AI, and considering the risks associated with its adoption.

### Assignment requirements

Prepare a two-page use-case brief covering:

- The problem within the department.
- Why generative AI is suitable for solving the problem.
- What could go wrong during implementation or deployment.
- What data must never leave the institution.

### Main areas of analysis

| Area | Description |
| :--- | :---------- |
| Problem identification | Understanding the existing departmental challenge |
| Generative AI suitability | Explaining why generative AI fits the use case |
| Expected benefits | Identifying potential improvements |
| Risk assessment | Considering hallucinations, bias, and unreliable outputs |
| Data privacy | Identifying confidential and sensitive information |
| Institutional security | Preventing unauthorized external data exposure |
| Human oversight | Maintaining accountability for AI-generated outputs |

### Potential risks considered

- Incorrect or misleading AI-generated information.
- Exposure of confidential institutional data.
- Bias in generated responses.
- Overreliance on automated decisions.
- Unauthorized access to sensitive information.
- Lack of human verification.

### Data protection considerations

Examples of information that should remain protected include:

- Personal and confidential records.
- Internal institutional documents.
- Authentication credentials and API keys.
- Financial and administrative information.
- Sensitive employee or student information.
- Restricted research and operational data.

### Deliverable

A two-page departmental use-case brief describing the problem, proposed application, potential risks, and institutional data protection requirements.

### What I practiced

| Concept | Application |
| :------ | :---------- |
| Use-case identification | Finding a relevant departmental problem |
| Generative AI evaluation | Assessing the suitability of AI |
| Responsible AI | Understanding the limitations of AI systems |
| Risk assessment | Identifying possible implementation failures |
| Data governance | Defining sensitive data boundaries |
| Technical communication | Preparing a structured use-case brief |

---

## Week 3: SmartPrompt

### Chat Completion API with Automated Token & Cost Analysis

**Status: Finished**

The third assignment was to develop a Python script that calls the Chat Completion API and automatically analyzes token consumption and API costs.

I developed SmartPrompt, a simple command-line application that generates AI responses while monitoring the estimated cost of each interaction.

The main idea was to make API usage easier to understand and manage instead of simply displaying generated responses.

### What it does

- Connects to the OpenAI Chat Completion API.
- Accepts questions through the terminal.
- Generates short or detailed responses.
- Tracks input, output, cached, and total tokens.
- Calculates the estimated cost of each request.
- Tracks total session spending.
- Allows users to define a session budget.
- Estimates the number of remaining affordable requests.
- Displays a warning when 80% of the budget is consumed.
- Automatically saves usage statistics in a CSV file.
- Displays a summary at the end of the session.

### Technologies used

| Technology | Purpose |
| :--------- | :------ |
| Python | Application development |
| OpenAI API | Text generation |
| GPT-4.1 Mini | Language model |
| python-dotenv | Loading environment variables |
| CSV | Recording usage statistics |
| OS | Environment and file management |
| Datetime | Recording request timestamps |

### How it works

```text
User Input
    |
    v
Session Budget & Response Mode
    |
    v
OpenAI Chat Completion API
    |
    v
Generated Response
    |
    +-----------------------+
    |                       |
    v                       v
Token Analysis         Cost Calculation
    |                       |
    +-----------+-----------+
                |
                v
        Budget Monitoring
                |
                v
     Remaining Requests Estimate
                |
                v
          CSV Usage Report
                |
                v
           Session Summary
```

### Token analysis

| Metric | Description |
| :----- | :---------- |
| Input tokens | Tokens sent to the model |
| Cached tokens | Input tokens processed using prompt caching |
| Output tokens | Tokens generated by the model |
| Total tokens | Combined input and output tokens |
| Request cost | Estimated cost of a single request |
| Session cost | Estimated cost of all session requests |
| Remaining budget | Unspent portion of the selected budget |

### Cost calculation

The program calculates the estimated request cost using the configured model prices.

```text
Uncached Input = Input Tokens - Cached Tokens

Request Cost =
    (
        Uncached Input * Input Price
        + Cached Tokens * Cached Price
        + Output Tokens * Output Price
    ) / 1,000,000
```

The average request cost is calculated as:

```text
Average Cost = Total Session Cost / Number of Requests
```

The estimated number of remaining affordable requests is:

```text
Remaining Requests = Remaining Budget / Average Cost
```

The result is rounded down to a whole number.

### Response modes

| Mode | Description | Maximum completion tokens |
| :--- | :---------- | :-----------------------: |
| Short | Brief and direct responses | 150 |
| Detailed | More comprehensive explanations | 500 |

This allows users to control the maximum response length according to their needs.

### Project contribution

Instead of building a basic API caller, I added a budget-aware usage tracker.

The program uses previous request costs to estimate future API consumption. It also allows users to control response length and monitor their spending throughout the session.

| Feature | Basic API Caller | SmartPrompt |
| :------ | :--------------: | :---------: |
| AI response generation | Yes | Yes |
| Token analysis | No | Yes |
| Cost estimation | No | Yes |
| Cached token analysis | No | Yes |
| Response length control | No | Yes |
| Session budget | No | Yes |
| Budget warning | No | Yes |
| Remaining requests estimation | No | Yes |
| CSV reporting | No | Yes |
| Session summary | No | Yes |

### Example output

The following output is illustrative and does not represent an actual API execution.

```text
Session budget in USD: 0.01

Your question: What is machine learning?

Answer mode: 1 = short, 2 = detailed: 1

AI: Machine learning enables computers to learn
patterns from data and make predictions.

Input tokens: 24
Cached input tokens: 0
Output tokens: 40
Total tokens: 64

Request cost: $0.00007360
Session cost: $0.00007360
Remaining budget: $0.00992640

Estimated remaining questions: 134
```

### Session summary

```text
Session summary
-----------------------------
Requests: 1
Tokens: 64
Total estimated cost: $0.00007360
```

### CSV usage report

The application automatically creates a `usage.csv` file after the first successful request.

| Column | Description |
| :----- | :---------- |
| time | Request timestamp |
| model | Language model used |
| mode | Selected response mode |
| input_tokens | Number of input tokens |
| cached_tokens | Number of cached input tokens |
| output_tokens | Number of generated tokens |
| total_tokens | Total token consumption |
| cost_usd | Estimated request cost in USD |

### What I practiced

| Concept | Application |
| :------ | :---------- |
| LLM API integration | Calling the Chat Completion API |
| Prompt engineering | Controlling generated responses |
| Token management | Understanding model consumption |
| Cost analysis | Estimating API expenses |
| Budget management | Monitoring session spending |
| CSV handling | Recording usage statistics |
| Exception handling | Managing failed requests |
| Environment variables | Protecting API credentials |
| Python fundamentals | Variables, conditions, and loops |

### Implementation notes

The application uses a simple procedural Python implementation without custom classes, inheritance, or additional user-defined functions.

Each question is processed independently to avoid sending unnecessary conversation history.

API costs are estimates based on the configured model prices. The session budget is an advisory limit rather than a strict spending cap.

The model availability and pricing should be checked before running the application.

---

## Getting started

### Prerequisites

- Python 3.x
- Windows PowerShell or another terminal
- Internet connection
- NASA API key for Week 1
- OpenAI API key for Week 3

Week 2 is a written assignment and does not require Python or an API key.

### Week 1: NASA Asteroid Report

Navigate to the project folder:

```powershell
cd "Task 1"
```

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
pip install -r requirements.txt
```

Copy the environment template:

```powershell
Copy-Item .env.example .env
```

Add your NASA API key:

```dotenv
NASA_API_KEY=your_nasa_api_key_here
```

A NASA API key can be obtained from:

https://api.nasa.gov/

Run the program:

```powershell
python main.py
```

### Week 2: Departmental Use-Case Brief

Open the written assignment inside the Week 2 folder.

No additional software dependencies or API credentials are required.

### Week 3: SmartPrompt

Navigate to the project folder:

```powershell
cd "Task 3"
```

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
pip install -r requirements.txt
```

The required packages are:

```text
openai
python-dotenv
```

Copy the environment template:

```powershell
Copy-Item .env.example .env
```

Add your OpenAI API key:

```dotenv
OPENAI_API_KEY=your_openai_api_key_here
```

OpenAI API keys can be managed at:

https://platform.openai.com/api-keys

Run the application:

```powershell
python main.py
```

Enter a session budget, write a question, and select the preferred response mode.

Type `exit` to end the session.

---

## Troubleshooting

<details>
<summary><b>Python is not recognized</b></summary>

Try using the Python launcher:

```powershell
py -m venv venv
```

</details>

<details>
<summary><b>PowerShell blocks the activation script</b></summary>

Run Python directly from the virtual environment:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe main.py
```

</details>

<details>
<summary><b>API key is missing or invalid</b></summary>

Check that:

- The `.env` file exists in the project folder.
- The environment variable name is correct.
- The API key is valid.
- The key has not been revoked.

Week 1 uses `NASA_API_KEY`.

Week 3 uses `OPENAI_API_KEY`.

</details>

<details>
<summary><b>OpenAI API returns an insufficient quota error</b></summary>

Check the billing settings and available API credits in your OpenAI Platform account.

A ChatGPT subscription does not automatically include OpenAI API credits.

</details>

<details>
<summary><b>The selected model is unavailable</b></summary>

Check which models are available to your API account.

If you change the model in `main.py`, update the configured token prices accordingly.

</details>

<details>
<summary><b>Estimated cost differs from actual billing</b></summary>

The program calculates estimated costs using configured token prices.

Check the official pricing page and update the values when necessary:

https://openai.com/api/pricing/

</details>

---

## Roadmap

- [x] **W1:** Python foundations – NASA Asteroid Report
- [x] **W2:** The generative AI landscape – Departmental Use-Case Brief
- [x] **W3:** Generative AI for the developer – SmartPrompt
- [ ] **W4:** AI-assisted coding
- [ ] **W5:** Building Gen-AI powered apps
- [ ] **W7:** Agent foundations
- [ ] **W8:** Frameworks and orchestration
- [ ] **W9:** Multi-agent teams and landscape
- [ ] **W10:** From chains to graphs
- [ ] **W11:** Tool-use and MCP
- [ ] **W12:** Retrieval science
- [ ] **W13:** Agentic RAG
- [ ] **W14:** Defensive engineering
- [ ] **W15:** Evaluation and observability

---

## Repository guide

```text
ITI-GANS-AI/
│
├── Task 1/
│   ├── main.py
│   ├── requirements.txt
│   └── .env.example
│
├── Task 2/
│   └── Use_Case_Brief.md
│
├── Task 3/
│   ├── main.py
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
│
├── .gitignore
├── LICENSE
└── README.md
```

The repository is organized by week so that each assignment can be accessed independently.

Local API keys, virtual environments, Python cache files, and generated usage reports are excluded from Git.

---

## Security

- Never commit real `.env` files.
- Only commit `.env.example` files containing placeholders.
- Never include API keys directly in Python scripts.
- Do not send confidential institutional data to external AI services without authorization.
- Review generated content before relying on it.
- Revoke and replace any API key that is accidentally exposed.
- Review staged files before pushing changes to GitHub.

Recommended `.gitignore`:

```gitignore
.env
venv/
.venv/
__pycache__/
*.pyc
usage.csv
.ipynb_checkpoints/
```

---

## Saving changes to GitHub

Once the remote repository is connected, this is the workflow I use to upload updates:

```powershell
git status
git add .
git diff --cached
git commit -m "Add Week 2 use-case brief and Week 3 SmartPrompt"
git push
```

---

## Useful resources

- [Python Documentation](https://docs.python.org/3/)
- [NASA API](https://api.nasa.gov/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [OpenAI API Pricing](https://openai.com/api/pricing/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Git Documentation](https://git-scm.com/doc)

---

## License

This repository is intended for educational purposes.

See the [LICENSE](LICENSE) file for license information.

---

<div align="center">

### Learning, building, and improving — one week at a time.

![Progress](https://img.shields.io/badge/Completed-3%20of%2014%20weeks-success?style=flat-square)

**ITI Generative AI Track**

</div>
