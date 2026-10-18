#!/usr/bin/env python3
"""Back up, flash, or restore Keyball61 through Caterina (Linux only)."""
import runpy
from pathlib import Path

if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('keyball44-avr.py')))['main']('keyball61')
