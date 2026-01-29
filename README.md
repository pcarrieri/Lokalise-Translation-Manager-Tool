![Logo](assets/logo.jpeg)
[![Version](https://img.shields.io/badge/version-1.4.0-green)](https://github.com/pcarrieri/Lokalise-Translation-Manager-Tool/releases)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/pcarrieri/Lokalise-Translation-Manager-Tool.svg)](./LICENSE)
[![Stars](https://img.shields.io/github/stars/pcarrieri/Lokalise-Translation-Manager-Tool.svg?style=social)](https://github.com/pcarrieri/Lokalise-Translation-Manager-Tool/stargazers)
[![Issues](https://img.shields.io/github/issues/pcarrieri/Lokalise-Translation-Manager-Tool.svg)](https://github.com/pcarrieri/Lokalise-Translation-Manager-Tool/issues)

> A complete end-to-end localization pipeline for iOS and Android projects powered by Lokalise and OpenAI.

---

## What's New in 1.4.0

- Interactive configuration validation with auto-creation
- Web server starts after workflow completion with automatic browser opening
- Full English localization of all CLI output
- Project restructured with source in `src/` directory

[View Full Changelog](./changelogs140.md)

---

## Overview

**Lokalise Translation Manager Tool** is a powerful CLI + Web UI application that automates the entire translation lifecycle:

- Scans your iOS and Android projects for localization keys
- Detects missing translations
- Translates automatically using OpenAI
- Uploads translations back to Lokalise
- Optionally detects and deletes unused Lokalise keys
- Generates detailed CSV reports
- Provides a full web UI to browse and edit reports
- Supports custom plugins at various stages of execution

> Designed for engineers, localization teams, and product owners looking to automate localization with precision and control.

---

## Features

- Fully modular architecture
- Works with both iOS (`.swift`) and Android (`.kt` / `.java`) projects
- Plugin system for pre/post-processing (ACTION, PROMPT, EXTENSION types)
- Local config file for safe API key storage
- Full report generation (`output/`)
- Interactive prompts with safe-guards for critical actions
- Handles Lokalise API rate limits automatically
- Smart diffing of translation usage
- Web UI for CSV browsing and editing
- Safe start/stop handling of React & Flask services

---

## Project Structure

```
Lokalise-Translation-Manager-Tool/
├── bin/                              # Launch scripts
│   ├── lokalise-tool                 # Unix launcher (recommended)
│   └── lokalise-tool.bat             # Windows launcher
├── src/                              # Python package
│   └── lokalise_translation_manager/
│       ├── core.py                   # Main orchestrator
│       ├── paths.py                  # Centralized path configuration
│       ├── download/                 # Lokalise file downloads
│       ├── scanner/                  # iOS and Android code scanners
│       ├── translator/               # OpenAI translation logic
│       ├── plugins/                  # Custom plugins
│       └── utils/                    # Utility modules
├── config/                           # Configuration files
│   ├── user_config.json              # API keys, project paths
│   ├── plugins_config.json           # Plugin settings
│   ├── supported_languages.json      # Language configuration
│   └── excluded_locales.ini          # Languages to skip
├── data/                             # Runtime data and cache
│   ├── cache/                        # Downloaded Lokalise files
│   └── intermediate/                 # Processing temp files
├── output/                           # Generated reports
├── webapp/                           # Web application
│   ├── backend/                      # Flask API (port 5050)
│   └── frontend/                     # React app (port 5173)
├── tests/                            # Test suite
├── run.py                            # Entry point
├── LokaliseTool.command              # Legacy launcher (symlink)
└── README.md
```

---

## Requirements

- **Python 3.8+**
- **Node.js >= 18.18.0**
- **npm >= 9**
- A Lokalise API Key (Read/Write)
- An OpenAI API Key

---

## Quick Start

### macOS / Linux (Recommended)

```bash
./bin/lokalise-tool
```

### Windows

```bash
bin\lokalise-tool.bat
```

### Legacy (still works)

```bash
./LokaliseTool.command  # macOS/Linux
```

This will:
1. Setup Python virtual environment
2. Install dependencies
3. Run the CLI workflow (`run.py`)
4. Start Flask backend on port `5050`
5. Start React frontend on port `5173`
6. Open the browser at http://localhost:5173

### CLI only (no UI)

```bash
python3 run.py
```

---

## Initial Setup

```bash
git clone https://github.com/pcarrieri/Lokalise-Translation-Manager-Tool.git
cd Lokalise-Translation-Manager-Tool
./bin/lokalise-tool
```

On the first run, you'll be prompted to provide:
- iOS and Android project paths
- Lokalise Project ID and API Key
- OpenAI API Key

The tool validates paths and API keys interactively. If `config/user_config.json` is missing or incomplete, it will be created automatically.

Configuration templates are provided for reference:
- `config/user_config.example.json`
- `config/excluded_locales.example.ini`
- `config/plugins_config.example.json`

---

## Web UI Features

The project includes a full React UI to explore and modify the generated `.csv` reports visually.

- File picker to choose a report
- Interactive data grid (AG Grid)
- Inline editing, column sorting, filtering
- Save edits back to CSV
- Dark mode toggle
- Undo/Redo support

Backend routes (Flask):
- `GET /files` - list all available reports
- `GET /files/<filename>` - load specific CSV
- `POST /files/<filename>` - save changes to disk

> PID management, port cleanup, and auto-kill of previous processes are handled automatically on both platforms.

---

## How It Works (Step-by-Step)

1. **Download Lokalise translations**
2. **Scan your project** (iOS and Android)
3. **Compare** with Lokalise
4. **Detect missing** keys
5. **Auto-translate** via OpenAI
6. **Apply plugins** (optional)
7. **Upload to Lokalise**
8. **Preview deletable keys**
9. **Visualize & edit reports in browser**

---

## Reports Generated

All reports are saved in `output/` and available from the Web UI.

| File                                    | Description                            |
| --------------------------------------- | -------------------------------------- |
| `ios/missing_ios_translations.csv`      | iOS keys with missing translations     |
| `android/missing_android_translations.csv` | Android keys with missing translations |
| `missing_translations.csv`              | Combined missing translations          |
| `translation_done.csv`                  | Keys successfully translated           |
| `ready_to_translations.csv`             | Final input for translation            |
| `final_report.csv`                      | Uploaded translations summary          |
| `ready_to_be_deleted.csv`               | Unused Lokalise keys                   |

---

## Exclude Specific Languages

Create or edit:

```
config/excluded_locales.ini
```

```ini
[EXCLUDED]
excluded_locales = pl, sv, da
```

These languages will be ignored during validation and translation.

---

## Plugin System

Plugins are stored in `src/lokalise_translation_manager/plugins/` and configured via `config/plugins_config.json`.

**Plugin Types:**
- **ACTION** - Execute before translation, can bypass OpenAI by returning True
- **EXTENSION** - Post-process translated data
- **PROMPT** - Modify translation prompts

**Configuration:**
```json
{
  "plugins": {
    "my_plugin.py": {
      "enabled": true,
      "type": "ACTION"
    }
  },
  "settings": {
    "auto_discover_new_plugins": true
  }
}
```

---

## Port Conflicts

The tool automatically kills any process using:
- `5050` - Flask API
- `5173` - React Dev Server

PID tracking via temporary files (`/tmp/*.pid` or `%TEMP%\*.pid`) is used to prevent zombie processes.

---

## Safety First: Deleting Unused Keys

Keys identified as unused are not deleted automatically.

You'll receive:
- A full preview of the deletable keys
- A `ready_to_be_deleted.csv` file
- A **Y/N** confirmation prompt
- Clear warnings and disclaimers

Manual review is strongly encouraged before deleting anything.

---

## Translation Engine

Currently uses OpenAI GPT (4o or 3.5) to perform natural language translation.

Features:
- Prompt injection from plugins
- Skipping completed keys
- Estimated cost tracking (token usage)

---

## Troubleshooting

- `ModuleNotFoundError`: Run `pip install -r requirements.txt`
- `Permission denied`: Try `chmod +x bin/lokalise-tool`
- `File not found`: Ensure project paths are correct in `user_config.json`
- `No config found`: Re-run `./bin/lokalise-tool` to initialize setup

---

## Testing

```bash
# Run all tests
python3 run_tests.py

# Run specific test suites
python3 run_tests.py --unit
python3 run_tests.py --integration

# Run with coverage
python3 run_tests.py --coverage
```

---

## License

Licensed under the [MIT License](./LICENSE).
2025 [Piero Carrieri](https://github.com/pcarrieri)

> Contributions are welcome. Please open a PR or issue!
