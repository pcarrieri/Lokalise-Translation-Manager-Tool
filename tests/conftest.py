"""
Pytest configuration and fixtures for Lokalise Translation Manager tests.

This file is automatically loaded by pytest and provides common configuration
and fixtures for all tests.
"""

import sys
from pathlib import Path

# Add src directory to Python path for imports
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))
