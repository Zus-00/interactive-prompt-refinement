"""
Simple script to verify environment setup
"""

import sys
from rich.console import Console
from rich.table import Table

console = Console()

def check_environment():
    """Check if all dependencies are installed correctly"""
    
    console.print("\n[bold blue]Checking Environment Setup[/bold blue]\n")
    
    # Python version
    console.print(f"[green]✓[/green] Python version: {sys.version.split()[0]}")
    
    # Check imports
    checks = []
    
    try:
        import pandas as pd
        checks.append(("Pandas", pd.__version__, "✓"))
    except ImportError as e:
        checks.append(("Pandas", str(e), "✗"))
    
    try:
        import numpy as np
        checks.append(("Numpy", np.__version__, "✓"))
    except ImportError as e:
        checks.append(("Numpy", str(e), "✗"))
    
    try:
        import openai
        checks.append(("OpenAI", openai.__version__, "✓"))
    except ImportError as e:
        checks.append(("OpenAI", str(e), "✗"))
    
    try:
        import anthropic
        checks.append(("Anthropic", "installed", "✓"))
    except ImportError as e:
        checks.append(("Anthropic", str(e), "✗"))
    
    try:
        from dotenv import load_dotenv
        checks.append(("Python-dotenv", "installed", "✓"))
    except ImportError as e:
        checks.append(("Python-dotenv", str(e), "✗"))
    
    try:
        import pydantic
        checks.append(("Pydantic", pydantic.__version__, "✓"))
    except ImportError as e:
        checks.append(("Pydantic", str(e), "✗"))
    
    # Create table
    table = Table(title="Dependencies")
    table.add_column("Package", style="cyan")
    table.add_column("Version/Status", style="magenta")
    table.add_column("Status", style="green")
    
    for package, version, status in checks:
        color = "green" if status == "✓" else "red"
        table.add_row(package, version, f"[{color}]{status}[/{color}]")
    
    console.print(table)
    
    # Check project structure
    console.print("\n[bold blue]Checking Project Structure[/bold blue]\n")
    
    import os
    required_dirs = ['src', 'data', 'results', 'notebooks', 'docs', 'tests']
    
    for dir_name in required_dirs:
        if os.path.exists(dir_name):
            console.print(f"[green]✓[/green] {dir_name}/ directory exists")
        else:
            console.print(f"[red]✗[/red] {dir_name}/ directory missing")
    
    console.print("\n[bold green]✅ Environment setup complete![/bold green]\n")

if __name__ == "__main__":
    check_environment()