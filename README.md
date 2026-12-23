# AI Coding Assistant Workflow Audit & MCP Toolkit

A way to measure whether an AI coding assistant such as Claude Code actually saves a team time, plus a small MCP server that gives the assistant the team's backlog.

It moves the conversation from "the new tool feels faster" to a measured answer, such as "it saves time on these specific tasks, but costs time on architectural refactoring unless it has sprint context." The data in this repo is mock data that shows how the measurement works.

## Reading the example data

In the [mock audit](data/audit_results.csv), scaffolding a REST controller takes 25 minutes manually and 5 with assistance. The dashboard calculates 20 minutes saved, or 80% of the baseline. In the same file, migrating an authentication wrapper takes 90 minutes manually and 110 with assistance, a 20-minute loss. These illustrative records show why the dashboard reports rework and quality alongside speed. They do not measure productivity at an employer.

## What's here

- `docs/measurement_protocol.md`: how to time 15 recurring sprint tasks by hand, with an assistant, and with the assistant plus backlog context, and the limits of that design.
- `data/audit_results.csv` and `dashboard/`: mock results and a Streamlit dashboard of time saved, rework and the tasks where assistance cost time.
- `mcp_server/`: a Model Context Protocol server that lets Claude Code read a repo's open issues and sprint burndown, and search its issues, through the GitHub CLI.
- `scripts/seed_github_backlog.py`: creates a three-sprint mock backlog in a repo so the server has something to read.

## Running it

### 1. The Dashboard
To view the audit results:
```bash
cd dashboard
pip install -r requirements.txt
streamlit run app.py
```

### 2. The MCP Server
The MCP server exposes three tools (`get_open_tickets`, `get_sprint_burndown`, `search_docs`, which searches issues) to Claude Code using the GitHub API. It relies on the GitHub CLI (`gh`) being authenticated.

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
