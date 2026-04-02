#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Pytest bootstrap for repository-local imports."""

import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
