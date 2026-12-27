# 🔎 Multi-Agent Research System

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![LLM](https://img.shields.io/badge/LLM-Groq-F55036)
![Search](https://img.shields.io/badge/Search-Tavily-4B5563)

A small research assistant that searches the web, reads a relevant page, writes a report, and reviews the result. Use it from a browser UI or the command line.

## Contents

- [Features](#-features)
- [How it works](#-how-it-works)
- [Getting started](#-getting-started)
- [Usage](#-usage)
- [Security](#-security)
- [Contributing](#-contributing)

## ✨ Features

- **Web search** through Tavily
- **Page extraction** with Requests and Beautiful Soup
- **Report writing and critic review** with a Groq-hosted language model
- **Dark browser UI** with formatted Markdown reports
- **Command-line entry point** for terminal use

## 🧠 How it works

```mermaid
flowchart LR
    A([Your topic]) --> B[Search<br/>Tavily]
    B --> C[Read page<br/>Requests + Beautiful Soup]
    C --> D[Write report<br/>Groq]
    D --> E[Critic review<br/>Groq]
    E --> F([Report and feedback])
```

## 🚀 Getting started

### Prerequisites

- Python 3.10 or newer
- A [Groq](https://console.groq.com/) API key
- A [Tavily](https://app.tavily.com/) API key

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. Create and activate a virtual environment.

   Windows (PowerShell):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   macOS / Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root:

   ```env
   GROQ_API_KEY=your_groq_api_key
   TAVILY_API_KEY=your_tavily_api_key
   ```

## 💻 Usage

Run these from the project root.

### Web UI

```bash
<command to start the web UI>
```

Then open the local address shown in your terminal.

### Command line

```bash
<command to run the CLI>
```

## 🔒 Security

Keep `.env` private and never commit API keys. Add these lines to your `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
```

If a key is ever pushed to GitHub, revoke it and create a new one. Deleting the file in a later commit does not remove it from the history.

## 🤝 Contributing

Issues and pull requests are welcome.
