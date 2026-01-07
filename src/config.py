"""
Configuration settings for the project
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Project configuration"""
    
    # Project paths
    PROJECT_ROOT = Path(__file__).parent.parent
    DATA_DIR = PROJECT_ROOT / "data"
    RESULTS_DIR = PROJECT_ROOT / "results"
    
    # API keys (we'll add these later if needed)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
    
    # Model settings
    DEFAULT_MODEL = "gpt-3.5-turbo"  # For rule extraction
    TEMPERATURE = 0.3  # Lower = more consistent
    MAX_TOKENS = 500
    
    # Rule extraction settings
    CONFIDENCE_THRESHOLD = 0.7
    MAX_RULES_PER_FEEDBACK = 3
    
    @classmethod
    def ensure_dirs(cls):
        """Create necessary directories if they don't exist"""
        cls.DATA_DIR.mkdir(exist_ok=True)
        cls.RESULTS_DIR.mkdir(exist_ok=True)

# Create directories on import
Config.ensure_dirs()