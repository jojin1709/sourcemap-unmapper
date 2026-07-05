# 🗺️ SourceMap Unmapper Pro v2.0

### Bug Bounty Recon Engine — Find Secrets, Endpoints & Source Code in JavaScript Source Maps

SourceMap Unmapper is a **bug bounty reconnaissance tool** that automatically discovers JavaScript source map (`.js.map`) files on targets, reconstructs the original unminified source code, and scans for secrets and hidden API endpoints.

---

## 🌐 Live Web Version (No Installation Needed)
You can use the web interface directly in your browser (purely client-side, no data leaves your machine):
👉 **[sourcemap-unmapper.vercel.app](https://sourcemap-unmapper.vercel.app/)**

---

## 💻 Terminal CLI (Python Version)
Use the Python CLI to bypass browser CORS limitations and run automated recon scans.

### Installation
```bash
pip install requests
```

### Usage
```bash
# Scan a single target
python sourcemap_unmapper.py https://target.com

# Scan multiple targets from a file (one URL per line)
python sourcemap_unmapper.py targets.txt
```

---

## ⚡ Features
- **Auto-Discovery**: Automatically crawls target pages to find scripts and their source maps.
- **Source Code Reconstruction**: Rebuilds the original folder structure and unminified code files from `.map` sources.
- **Secret Detection**: Checks files for **100+ patterns** (AWS access keys, Google API keys, database credentials, Slack webhooks, JWT tokens, etc.).
- **Endpoint Extractor**: Gathers internal API paths, GraphQL query routes, and admin panels.
- **Report Generation**: Exports detailed JSON reports (`sourcemap_report.json`) that can be loaded into the Web GUI for visual analysis or attached to bug reports.

---

## 🛡️ License & Disclaimer
Developed by **JOJIN JOHN**

This tool is for authorized security testing and research only. The author assumes no liability for misuse.
