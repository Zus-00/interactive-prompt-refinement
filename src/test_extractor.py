"""
Test the rule extraction module
"""

from rich.console import Console
from rich.panel import Panel
from rich.json import JSON

from src.rule_extraction import RuleExtractor, SimplifiedExtractor
from src.schemas import FeedbackInput

console = Console()


def test_rule_extraction():
    """Test rule extraction with various feedback examples"""
    
    console.print("\n[bold blue]Testing Rule Extraction Module[/bold blue]\n")
    
    # Test cases
    test_feedbacks = [
        "I need more specific statistics in the summary",
        "The summary is too long, keep it to 3 sentences",
        "Please focus on accessibility barriers",
        "Remove background information, it's not relevant",
        "Use a more formal and professional tone",
    ]
    
    extractor = RuleExtractor()
    
    for i, feedback_text in enumerate(test_feedbacks, 1):
        console.print(f"\n[cyan]Test Case {i}:[/cyan]")
        console.print(f"[yellow]Feedback:[/yellow] {feedback_text}")
        
        # Create feedback input
        feedback_input = FeedbackInput(
            feedback_text=feedback_text,
            agent_output="Sample agent output..."
        )
        
        # Extract rules
        result = extractor.extract_rules(feedback_input)
        
        # Display results
        rule = result.extracted_rules[0]
        
        console.print(f"\n[green]Extracted Rule:[/green]")
        console.print(f"  Type: {rule.type}")
        console.print(f"  Constraint: {rule.constraint}")
        console.print(f"  Priority: {rule.priority}")
        console.print(f"  Confidence: {result.confidence:.2f}")
        console.print(f"\n[blue]Reasoning:[/blue] {result.reasoning}")
        console.print("-" * 80)


def test_simplified_extractor():
    """Test the simplified template-based extractor"""
    
    console.print("\n[bold blue]Testing Simplified Extractor[/bold blue]\n")
    
    test_feedbacks = [
        "I need more statistics",
        "Too long, make it shorter",
        "Focus on accessibility issues",
    ]
    
    extractor = SimplifiedExtractor()
    
    for feedback_text in test_feedbacks:
        console.print(f"\n[yellow]Feedback:[/yellow] {feedback_text}")
        
        rule = extractor.extract_from_feedback(feedback_text)
        
        if rule:
            console.print(f"[green]✓ Rule extracted:[/green] {rule.constraint}")
        else:
            console.print(f"[red]✗ No matching template found[/red]")


if __name__ == "__main__":
    test_rule_extraction()
    test_simplified_extractor()
    
    console.print("\n[bold green]✅ All tests completed![/bold green]\n")