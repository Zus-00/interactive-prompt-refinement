"""
Interactive Demo of the Feedback Loop
"""

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

from src.agent import InteractiveFeedbackLoop
from pathlib import Path

console = Console()

# Sample policy document
SAMPLE_POLICY = """
Malmö Mobility Policy 2024 - Elderly Transportation

Section 1: Background
The city of Malmö recognizes the growing elderly population (65+ years) which currently represents 23% of citizens. Transportation accessibility is crucial for maintaining independence and quality of life.

Section 2: Current Challenges
- 45% of elderly citizens report difficulty using public transportation
- Bus stops lack adequate seating (only 30% have benches)
- Digital payment systems create barriers (67% prefer cash)
- Limited door-to-door services available

Section 3: Proposed Solutions
The city will implement:
1. Specialized transport service "Närtrafik" with door-to-door pickup
2. Installation of 200 additional benches at bus stops by 2025
3. Maintain cash payment option on all buses
4. Training program for bus drivers on elderly assistance
5. Budget allocation: 15 million SEK over 3 years

Section 4: Expected Outcomes
- Reduce transportation barriers by 40%
- Increase elderly public transport usage by 25%
- Improve satisfaction ratings from current 3.2/5 to 4.0/5
"""


def run_interactive_demo():
    """Run interactive feedback loop demo"""
    
    console.print(Panel.fit(
        "[bold blue]Interactive Prompt Refinement Demo[/bold blue]\n"
        "This demo shows how user feedback dynamically improves the agent's output",
        border_style="blue"
    ))
    
    loop = InteractiveFeedbackLoop()
    
    # Iteration 1: Initial summary
    console.print("\n[bold yellow]═══ Iteration 1: Initial Summary (No Rules) ═══[/bold yellow]\n")
    
    iteration1 = loop.run_iteration(SAMPLE_POLICY)
    
    console.print(Panel(
        iteration1["summary"],
        title="[green]Agent Output[/green]",
        border_style="green"
    ))
    
    console.print(f"\n[dim]Active rules: {iteration1['active_rules']}[/dim]")
    
    # Get feedback
    console.print("\n[cyan]What feedback would you give?[/cyan]")
    console.print("[dim]Examples: 'Include more statistics', 'Make it shorter', 'Focus on accessibility'[/dim]")
    
    feedback1 = Prompt.ask("\nYour feedback", default="Include more specific statistics")
    
    # Iteration 2: With first rule
    console.print("\n[bold yellow]═══ Iteration 2: After First Feedback ═══[/bold yellow]\n")
    
    iteration2 = loop.run_iteration(SAMPLE_POLICY, feedback=feedback1)
    
    console.print(Panel(
        iteration2["summary"],
        title="[green]Improved Agent Output[/green]",
        border_style="green"
    ))
    
    console.print(f"\n[dim]Active rules: {iteration2['active_rules']}[/dim]")
    console.print(f"\n[blue]Active Rules:[/blue]")
    console.print(loop.agent.get_current_rules_summary())
    
    # Option for second feedback
    if Prompt.ask("\nAdd more feedback?", choices=["y", "n"], default="y") == "y":
        feedback2 = Prompt.ask("Your feedback", default="Keep it to 3 sentences maximum")
        
        console.print("\n[bold yellow]═══ Iteration 3: After Second Feedback ═══[/bold yellow]\n")
        
        iteration3 = loop.run_iteration(SAMPLE_POLICY, feedback=feedback2)
        
        console.print(Panel(
            iteration3["summary"],
            title="[green]Further Improved Output[/green]",
            border_style="green"
        ))
        
        console.print(f"\n[dim]Active rules: {iteration3['active_rules']}[/dim]")
        console.print(f"\n[blue]All Active Rules:[/blue]")
        console.print(loop.agent.get_current_rules_summary())
    
    # Show history
    console.print("\n[bold cyan]═══ Session Summary ═══[/bold cyan]\n")
    console.print(loop.get_history_summary())
    
    console.print("\n[bold green]✅ Demo completed![/bold green]")
    console.print("\nThis demonstrates how the system learns from feedback to improve outputs!")


if __name__ == "__main__":
    run_interactive_demo()