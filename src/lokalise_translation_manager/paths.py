"""
Centralized Path Configuration for Lokalise Translation Manager Tool

This module provides a single source of truth for all file and directory paths
used throughout the application. It ensures consistency across all modules and
simplifies maintenance.

Usage:
    from lokalise_translation_manager.paths import (
        PROJECT_ROOT,
        CONFIG_DIR,
        OUTPUT_DIR,
        CACHE_DIR,
        ...
    )

Path Discovery:
    The project root is discovered by traversing up from this file's location
    until a directory containing 'config/' is found. This works regardless of
    how the module is imported or where Python is invoked from.
"""

from pathlib import Path
from typing import Optional


def _find_project_root() -> Path:
    """
    Find the project root directory by looking for the config/ folder.

    Traverses up from this file's location until a directory containing
    'config/' is found. This approach works regardless of installation
    method or current working directory.

    Returns:
        Path: Absolute path to the project root directory

    Raises:
        RuntimeError: If project root cannot be found
    """
    current = Path(__file__).resolve().parent
    # Traverse up until we find the config directory
    while current != current.parent:
        if (current / "config").is_dir():
            return current
        current = current.parent
    raise RuntimeError(
        "Could not find project root (looked for 'config/' directory). "
        "Ensure the project structure is intact."
    )


# =============================================================================
# PROJECT ROOT
# =============================================================================

PROJECT_ROOT = _find_project_root()

# =============================================================================
# MAIN DIRECTORIES
# =============================================================================

# Configuration files directory
CONFIG_DIR = PROJECT_ROOT / "config"

# Output directory for generated reports and CSV files
OUTPUT_DIR = PROJECT_ROOT / "output"

# Data directory for runtime data
DATA_DIR = PROJECT_ROOT / "data"

# Cache directory for downloaded Lokalise files
CACHE_DIR = DATA_DIR / "cache"

# Intermediate files directory (processing temp files)
INTERMEDIATE_DIR = DATA_DIR / "intermediate"

# Source code directory
SRC_DIR = PROJECT_ROOT / "src"

# Package directory
PACKAGE_DIR = SRC_DIR / "lokalise_translation_manager"

# Plugins directory
PLUGINS_DIR = PACKAGE_DIR / "plugins"

# =============================================================================
# PLATFORM-SPECIFIC DIRECTORIES
# =============================================================================

# iOS cache directory (for .strings files)
IOS_CACHE_DIR = CACHE_DIR / "ios"

# Android cache directory (for .xml files)
ANDROID_CACHE_DIR = CACHE_DIR / "android"

# iOS output directory
IOS_OUTPUT_DIR = OUTPUT_DIR / "ios"

# Android output directory
ANDROID_OUTPUT_DIR = OUTPUT_DIR / "android"

# =============================================================================
# CONFIGURATION FILES
# =============================================================================

# User configuration (API keys, project paths)
USER_CONFIG_FILE = CONFIG_DIR / "user_config.json"

# Plugin configuration
PLUGINS_CONFIG_FILE = CONFIG_DIR / "plugins_config.json"

# Supported languages configuration
SUPPORTED_LANGUAGES_FILE = CONFIG_DIR / "supported_languages.json"

# Excluded locales configuration
EXCLUDED_LOCALES_FILE = CONFIG_DIR / "excluded_locales.ini"

# =============================================================================
# OUTPUT FILES - General
# =============================================================================

# Missing translations from scanners
MISSING_TRANSLATIONS_FILE = OUTPUT_DIR / "missing_translations.csv"

# English translations from Lokalise
EN_TRANSLATIONS_FILE = OUTPUT_DIR / "en_translations.csv"

# All translation IDs mapping
ALL_TRANSLATION_IDS_FILE = OUTPUT_DIR / "all_translation_ids.csv"

# Lokalise keys with IDs
LOKALISE_KEYS_FILE = OUTPUT_DIR / "lokalise_keys.csv"

# Merged result (keys + missing translations)
MERGED_RESULT_FILE = OUTPUT_DIR / "merged_result.csv"

# Ready to translate (prepared for OpenAI)
READY_TO_TRANSLATE_FILE = OUTPUT_DIR / "ready_to_translations.csv"

# Mock file for testing translations
READY_TO_TRANSLATE_MOCK_FILE = OUTPUT_DIR / "ready_to_translations_mock.csv"

# Translation done (completed translations)
TRANSLATION_DONE_FILE = OUTPUT_DIR / "translation_done.csv"

# Final report after upload
FINAL_REPORT_FILE = OUTPUT_DIR / "final_report.csv"

# Failed uploads report
FAILED_UPDATE_FILE = OUTPUT_DIR / "failed_update.csv"

# Keys ready to be deleted
READY_TO_BE_DELETED_FILE = OUTPUT_DIR / "ready_to_be_deleted.csv"

# Total keys used by both platforms
TOTAL_KEYS_USED_FILE = OUTPUT_DIR / "total_keys_used_by_both.csv"

# =============================================================================
# OUTPUT FILES - iOS
# =============================================================================

# iOS final result
IOS_FINAL_RESULT_FILE = IOS_OUTPUT_DIR / "final_result_ios.csv"

# iOS total keys
IOS_TOTAL_KEYS_FILE = IOS_OUTPUT_DIR / "total_keys_used_ios.csv"

# iOS swift files analysis
IOS_SWIFT_FILES_FILE = IOS_OUTPUT_DIR / "swift_files.csv"

# iOS missing translations
IOS_MISSING_TRANSLATIONS_FILE = IOS_OUTPUT_DIR / "missing_ios_translations.csv"

# =============================================================================
# OUTPUT FILES - Android
# =============================================================================

# Android final result
ANDROID_FINAL_RESULT_FILE = ANDROID_OUTPUT_DIR / "final_result_android.csv"

# Android total keys
ANDROID_TOTAL_KEYS_FILE = ANDROID_OUTPUT_DIR / "total_keys_used_android.csv"

# Android missing translations
ANDROID_MISSING_TRANSLATIONS_FILE = ANDROID_OUTPUT_DIR / "missing_android_translations.csv"

# =============================================================================
# INTERMEDIATE FILES
# =============================================================================

# Merged translations result (prepared for translation)
MERGED_TRANSLATIONS_RESULT_FILE = INTERMEDIATE_DIR / "merged_translations_result.csv"

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def ensure_directories_exist() -> None:
    """
    Create all required directories if they don't exist.

    This function should be called early in the application startup
    to ensure all necessary directories are available.
    """
    directories = [
        CONFIG_DIR,
        OUTPUT_DIR,
        IOS_OUTPUT_DIR,
        ANDROID_OUTPUT_DIR,
        DATA_DIR,
        CACHE_DIR,
        IOS_CACHE_DIR,
        ANDROID_CACHE_DIR,
        INTERMEDIATE_DIR,
        PLUGINS_DIR,
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)


def get_input_file() -> Path:
    """
    Get the appropriate input file for translation.

    Returns the mock file if it exists (for testing), otherwise
    returns the real ready_to_translate file.

    Returns:
        Path: Path to the input file
    """
    if READY_TO_TRANSLATE_MOCK_FILE.exists():
        return READY_TO_TRANSLATE_MOCK_FILE
    return READY_TO_TRANSLATE_FILE


# =============================================================================
# MODULE INITIALIZATION
# =============================================================================

# Ensure directories exist when module is imported
ensure_directories_exist()


def prompt_for_config_value(key_name: str, description: str, current_value: Optional[str] = None, is_secret: bool = False) -> Optional[str]:
    """
    Prompt user to enter a configuration value when missing or invalid.

    Args:
        key_name: Name of the config key (for display)
        description: Human-readable description of what's needed
        current_value: The current (invalid) value from config, if any
        is_secret: If True, indicates this is a sensitive value (API key)

    Returns:
        Optional[str]: The new value, or None if user wants to skip
    """
    print(f"\n⚠️  Missing or invalid configuration: {description}")
    if current_value and not is_secret:
        print(f"   Current value: {current_value}")
    elif current_value and is_secret:
        print(f"   Current value: {'*' * 8}...{current_value[-4:] if len(current_value) > 4 else '****'}")

    while True:
        new_value = input(f"\nEnter {description} (or press Enter to skip): ").strip()

        if not new_value:
            print(f"⏭️  Skipping {key_name}.")
            return None

        return new_value


def validate_and_update_config() -> dict:
    """
    Validate all required config values and prompt user for missing ones.

    This function checks all required configuration values and interactively
    prompts the user to provide any missing values. It updates the config
    file with the new values.

    Returns:
        dict: The validated configuration dictionary

    Required Config Values:
        - lokalise.project_id: Lokalise project ID
        - lokalise.api_key: Lokalise API key
        - openai.api_key: OpenAI API key
        - project_paths.ios: Path to iOS project (optional, can skip)
        - project_paths.android: Path to Android project (optional, can skip)
    """
    import json

    # Ensure config directory exists
    USER_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Load existing config or create empty
    if USER_CONFIG_FILE.exists():
        try:
            with open(USER_CONFIG_FILE, 'r', encoding='utf-8') as f:
                config = json.load(f)
        except (json.JSONDecodeError, Exception) as e:
            print(f"⚠️  Config file exists but is invalid: {e}")
            print("   Creating a new configuration...")
            config = {}
    else:
        print("📝 No configuration file found. Creating new configuration...")
        config = {}

    config_updated = False

    # If config was empty or newly created, mark as updated to ensure it gets saved
    if not config:
        config_updated = True

    # Ensure nested structures exist - track if we add any
    if "lokalise" not in config:
        config["lokalise"] = {}
        config_updated = True
    if "openai" not in config:
        config["openai"] = {}
        config_updated = True
    if "project_paths" not in config:
        config["project_paths"] = {}
        config_updated = True

    # Validate Lokalise project_id
    if not config["lokalise"].get("project_id"):
        value = prompt_for_config_value(
            "lokalise.project_id",
            "Lokalise Project ID",
            config["lokalise"].get("project_id")
        )
        if value:
            config["lokalise"]["project_id"] = value
            config_updated = True

    # Validate Lokalise api_key
    if not config["lokalise"].get("api_key"):
        value = prompt_for_config_value(
            "lokalise.api_key",
            "Lokalise API Key",
            config["lokalise"].get("api_key"),
            is_secret=True
        )
        if value:
            config["lokalise"]["api_key"] = value
            config_updated = True

    # Validate OpenAI api_key
    if not config["openai"].get("api_key"):
        value = prompt_for_config_value(
            "openai.api_key",
            "OpenAI API Key",
            config["openai"].get("api_key"),
            is_secret=True
        )
        if value:
            config["openai"]["api_key"] = value
            config_updated = True

    # Validate iOS project path
    ios_path = config["project_paths"].get("ios")
    if ios_path and not Path(ios_path).is_dir():
        print(f"\n⚠️  iOS project path does not exist: {ios_path}")
        new_path = prompt_for_path("ios", "project_paths", ios_path)
        if new_path:
            config["project_paths"]["ios"] = new_path
            config_updated = True
    elif not ios_path:
        print("\n📱 iOS project path not configured.")
        new_path = prompt_for_path("ios", "project_paths", None)
        if new_path:
            config["project_paths"]["ios"] = new_path
            config_updated = True

    # Validate Android project path
    android_path = config["project_paths"].get("android")
    if android_path and not Path(android_path).is_dir():
        print(f"\n⚠️  Android project path does not exist: {android_path}")
        new_path = prompt_for_path("android", "project_paths", android_path)
        if new_path:
            config["project_paths"]["android"] = new_path
            config_updated = True
    elif not android_path:
        print("\n🤖 Android project path not configured.")
        new_path = prompt_for_path("android", "project_paths", None)
        if new_path:
            config["project_paths"]["android"] = new_path
            config_updated = True

    # Save updated config
    if config_updated:
        USER_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(USER_CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4)
        print("\n✅ Configuration updated and saved.")

    return config


def prompt_for_path(platform: str, path_type: str, current_path: Optional[str] = None) -> Optional[str]:
    """
    Prompt user to enter a valid path when the configured path doesn't exist.

    This function is called when a scanner detects that the configured project
    or Lokalise path doesn't exist. It prompts the user to enter a new valid path
    and updates the configuration file.

    Args:
        platform: 'ios' or 'android'
        path_type: 'project_paths' or 'lokalise_paths'
        current_path: The current (invalid) path from config

    Returns:
        Optional[str]: The new valid path, or None if user wants to skip
    """
    import json

    path_description = "project" if path_type == "project_paths" else "Lokalise cache"
    platform_name = "iOS" if platform == "ios" else "Android"

    print(f"\n⚠️  The configured {platform_name} {path_description} path does not exist:")
    if current_path:
        print(f"   Current path: {current_path}")
    else:
        print("   No path configured.")

    while True:
        print(f"\nOptions:")
        print(f"  1. Enter a new path for {platform_name} {path_description}")
        print(f"  2. Skip {platform_name} scanning (press Enter with empty input)")

        new_path = input(f"\nEnter the {platform_name} {path_description} path (or press Enter to skip): ").strip()

        if not new_path:
            print(f"⏭️  Skipping {platform_name} scanning.")
            return None

        # Expand user home directory (~)
        new_path = str(Path(new_path).expanduser())

        if Path(new_path).is_dir():
            # Update the configuration file
            try:
                # Ensure config directory exists
                USER_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)

                # Load existing config or create empty
                if USER_CONFIG_FILE.exists():
                    try:
                        with open(USER_CONFIG_FILE, 'r', encoding='utf-8') as f:
                            config = json.load(f)
                    except (json.JSONDecodeError, Exception):
                        config = {}
                else:
                    config = {}

                # Ensure nested structure exists
                if path_type not in config:
                    config[path_type] = {}

                config[path_type][platform] = new_path

                with open(USER_CONFIG_FILE, 'w', encoding='utf-8') as f:
                    json.dump(config, f, indent=4)

                print(f"✅ Configuration updated with new {platform_name} {path_description} path.")
                return new_path

            except Exception as e:
                print(f"❌ Error updating configuration: {e}")
                print("   The path is valid but could not be saved to config.")
                return new_path
        else:
            print(f"❌ Path does not exist: {new_path}")
            print("   Please enter a valid directory path.")


if __name__ == "__main__":
    # Display path configuration when run directly
    print(f"Project Root: {PROJECT_ROOT}")
    print(f"Config Dir: {CONFIG_DIR}")
    print(f"Output Dir: {OUTPUT_DIR}")
    print(f"Data Dir: {DATA_DIR}")
    print(f"Cache Dir: {CACHE_DIR}")
    print(f"Intermediate Dir: {INTERMEDIATE_DIR}")
    print(f"Plugins Dir: {PLUGINS_DIR}")
