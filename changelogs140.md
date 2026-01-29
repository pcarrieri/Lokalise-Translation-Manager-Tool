## What's New in 1.4.0

### 🌐 Full Internationalization
- **English localization**: All CLI text converted from Italian to English for better accessibility
- **Consistent messaging**: Standardized output format across all modules

### ⚙️ Interactive Configuration Validation
- **Smart prompts**: Missing configuration values are now requested interactively at runtime
- **Auto-creation**: Configuration file is created from scratch if missing or deleted
- **Path validation**: iOS and Android project paths are validated before execution
- **Graceful handling**: Clear error messages guide users through setup

### 🖥️ Improved Web UI Launch
- **Deferred server start**: Web server now starts AFTER the main workflow completes
- **Automatic browser opening**: Browser opens automatically when reports are ready to view
- **Better UX**: No more waiting for servers during the translation process

### 📁 Project Restructure
- **Source reorganization**: Main package moved to `src/lokalise_translation_manager/`
- **New launcher scripts**: Cross-platform launchers in `bin/` directory
- **Symlink compatibility**: `LokaliseTool.command` symlink maintained for backward compatibility
- **Cleaner structure**: Clear separation between source, config, data, and output directories

### 🔗 New Launch Scripts
- **Unix**: `./bin/lokalise-tool` (recommended)
- **Windows**: `bin\lokalise-tool.bat`
- **Legacy**: `./LokaliseTool.command` still works via symlink

### 🐛 Bug Fixes
- Fixed path validation for iOS and Android projects
- Fixed config file creation when file is missing or deleted
- Fixed `__init__.py` files generation for proper module imports
- Improved error handling during initial setup

---

## Upgrade Notes

### Breaking Changes
None. Existing configurations will continue to work.

### New Project Structure
```
Lokalise-Translation-Manager-Tool/
├── bin/                    # NEW: Launch scripts
│   ├── lokalise-tool       # Unix launcher
│   └── lokalise-tool.bat   # Windows launcher
├── src/                    # NEW: Source package
│   └── lokalise_translation_manager/
├── config/                 # Configuration files
├── data/                   # Cache and intermediate files
├── output/                 # Generated reports
├── webapp/                 # Web application
└── run.py                  # Entry point
```

### Configuration Templates
New `.example` files are provided for reference:
- `config/user_config.example.json`
- `config/excluded_locales.example.ini`
- `config/plugins_config.example.json`

---

## Installation

### Fresh Install
```bash
git clone https://github.com/pcarrieri/Lokalise-Translation-Manager-Tool.git
cd Lokalise-Translation-Manager-Tool
./bin/lokalise-tool  # macOS/Linux
```

### Upgrade from 1.3.0
```bash
git pull origin master
pip install -r requirements.txt
```

Your existing `config/user_config.json` will continue to work. The tool will prompt for any missing values.

---

**Full Changelog**: https://github.com/pcarrieri/Lokalise-Translation-Manager-Tool/compare/v1.3.0...v1.4.0
