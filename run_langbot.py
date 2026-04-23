#!/usr/bin/env python3
"""
LangBot startup script with sqlite3 fix for older systems.
This script patches sqlite3 to use pysqlite3-binary which supports newer sqlite versions.
"""

# Patch sqlite3 to use pysqlite3 before any other imports
import sys

try:
    import pysqlite3
    sys.modules['sqlite3'] = pysqlite3
    print("Successfully patched sqlite3 with pysqlite3")
except ImportError:
    print("Warning: pysqlite3 not found, using system sqlite3")

# Now import and run the main module
from langbot.__main__ import main

if __name__ == "__main__":
    main()