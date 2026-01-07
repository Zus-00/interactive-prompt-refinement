"""
Setup configuration for interactive-prompt-refinement
"""

from setuptools import setup, find_packages

setup(
    name="interactive-prompt-refinement",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "python-dotenv>=1.0.0",
        "pydantic>=2.5.0",
        "openai>=1.3.0",
        "anthropic>=0.7.0",
        "pandas>=2.1.3",
        "numpy>=1.26.0",
        "pytest>=7.4.3",
        "rich>=13.7.0",
    ],
    python_requires=">=3.8",
)