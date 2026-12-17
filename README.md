# AI Coding Assistant Workflow Audit & MCP Toolkit

This toolkit provides engineering teams with a structured methodology and the technical infrastructure to measure the actual ROI of AI coding assistants such as Claude Code.

It moves the conversation from "the new tool feels faster" to a measured answer, such as "it saves time on these specific tasks, but costs time on architectural refactoring unless it has sprint context." The data in this repo is mock data that shows how the measurement works.

## Reading the example data

In the [mock audit](data/audit_results.csv), scaffolding a REST controller takes 25 minutes manually and 5 with assistance. The dashboard calculates 20 minutes saved, or 80% of the baseline. In the same file, migrating an authentication wrapper takes 90 minutes manually and 110 with assistance, a 20-minute loss. These illustrative records show why the dashboard reports rework and quality alongside speed. They do not measure productivity at an employer.

## Components

1. **Measurement Protocol (`docs/measurement_protocol.md`):** A rigorous framework for instrumenting 15 recurring sprint tasks and tracking baseline vs. assisted time.
2. **Mock Data & Dashboard (`data/`, `dashboard/`):** A Streamlit dashboard visualizing the audit results, highlighting time saved, rework rates, and task categories where AI assistance struggles.
3. **GitHub Projects MCP Server (`mcp_server/`):** A Python-based Model Context Protocol (MCP) server that gives Claude Code direct access to your live sprint backlog and tickets, eliminating the need to copy-paste context.
4. **Adoption Materials (`docs/`):** Templates for executive rollout recommendations and internal team presentations.

## Setup Instructions

### 1. The Dashboard
To view the audit results:
```bash
cd dashboard
pip install -r requirements.txt
streamlit run app.py
```

### 2. The MCP Server
The MCP server exposes tools (`get_open_tickets`, `get_sprint_burndown`) to Claude Code using the GitHub API. It relies on the GitHub CLI (`gh`) being authenticated.

```bash
cd mcp_server
pip install -r requirements.txt
```

To configure Claude Code to use this MCP server, add it to your Claude configuration or run it locally according to the MCP spec.

### 3. Seeding Mock Data
If you want to test the MCP server on this repository, you can generate a mock 3-sprint backlog:
```bash
cd scripts
python seed_github_backlog.py
```
*(Requires `gh` CLI authenticated with repo permissions)*

## Why This Matters
AI coding assistants are only as good as the context they are given. By using MCP to connect Claude Code directly to our project management tools, and by rigorously measuring the outcome, we can implement targeted, ROI-positive tool adoption rather than relying on hype.
