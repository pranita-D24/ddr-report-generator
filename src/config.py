"""
Configuration file for DDR Report Generator
Contains all settings and API configuration
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Configuration
ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY')

# File paths
INPUT_DOCS_DIR = 'input_docs'
OUTPUT_REPORTS_DIR = 'output_reports'

# Model settings
MODEL_NAME = 'claude-sonnet-4-20250514'  # Latest Sonnet model
MAX_TOKENS = 4096

# Report structure
DDR_SECTIONS = [
    'Property Issue Summary',
    'Area-wise Observations',
    'Probable Root Cause',
    'Severity Assessment',
    'Recommended Actions',
    'Additional Notes',
    'Missing or Unclear Information'
]

# Validate API key
if not ANTHROPIC_API_KEY:
    raise ValueError(
        "ANTHROPIC_API_KEY not found! "
        "Please set it in your .env file"
    )

print("✅ Configuration loaded successfully!")