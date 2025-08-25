#!/usr/bin/env python3
"""
Launcher script for the Harbu Darbu Python application
Run this from the root directory of the project
"""

import sys
import os

# Add the current directory to Python path so imports work
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Now import and run the main application
from harbu_darbu.main import main

if __name__ == "__main__":
    main()
