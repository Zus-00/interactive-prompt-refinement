"""
Evaluation Framework for Rule-Based Prompt Refinement
"""

from typing import List, Dict, Tuple
from datetime import datetime
import json
from pathlib import Path

from rich.console import Console
from rich.table import Table

from src.agent import PolicySummarizerAgent, InteractiveFeedbackLoop
from src.schemas import Rule, RuleSet

console = Console()


class EvaluationMetrics:
    """Calculate evaluation metrics for summaries"""
    
    @staticmethod
    def summary_length(text: str) -> int:
        """Count words in summary"""
        return len(text.split())
    
    @staticmethod
    def contains_statistics(text: str) -> bool:
        """Check if summary contains numerical data"""
        import re
        return bool(re.search(r'\d+%|\d+\.\d+|\d+ [A-Z]{3}', text))
    
    @staticmethod
    def sentence_count(text: str) -> int:
        """Count sentences in text"""
        import re
        sentences = re.split(r'[.!?]+', text)
        return len([s for s in sentences if s.strip()])
    
    @staticmethod
    def keyword_coverage(text: str, keywords: List[str]) -> float:
        """Calculate what percentage of keywords appear in text"""
        text_lower = text.lower()
        found = sum(1 for kw in keywords if kw.lower() in text_lower)
        return found / len(keywords) if keywords else 0.0


class ABTestRunner:
    """
    Run A/B tests comparing agent with and without rules
    """
    
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.results = []
    
    def run_test(
        self,
        document: str,
        rules: List[Rule],
        test_name: str = "Test"
    ) -> Dict:
        """
        Run A/B test: baseline vs with rules
        
        Args:
            document: Policy document to summarize
            rules: Rules to apply in version B
            test_name: Name for this test
            
        Returns:
            Dictionary with comparison results
        """
        console.print(f"\n[bold cyan]Running A/B Test: {test_name}[/bold cyan]")
        
        # Version A: No rules (baseline)
        agent_a = PolicySummarizerAgent()
        summary_a = agent_a.summarize(document, use_mock=True)
        
        # Version B: With rules
        ruleset_b = RuleSet(name=test_name, description="Test ruleset")
        for rule in rules:
            ruleset_b.add_rule(rule)
        
        agent_b = PolicySummarizerAgent(ruleset=ruleset_b)
        summary_b = agent_b.summarize(document, use_mock=True)
        
        # Calculate metrics
        metrics_a = {
            "length": EvaluationMetrics.summary_length(summary_a),
            "sentences": EvaluationMetrics.sentence_count(summary_a),
            "has_statistics": EvaluationMetrics.contains_statistics(summary_a),
        }
        
        metrics_b = {
            "length": EvaluationMetrics.summary_length(summary_b),
            "sentences": EvaluationMetrics.sentence_count(summary_b),
            "has_statistics": EvaluationMetrics.contains_statistics(summary_b),
        }
        
        # Calculate improvement
        improvement = {
            "length_change": metrics_b["length"] - metrics_a["length"],
            "statistics_added": metrics_b["has_statistics"] and not metrics_a["has_statistics"],
            "rules_applied": len(rules)
        }
        
        result = {
            "test_name": test_name,
            "timestamp": datetime.now().isoformat(),
            "version_a": {
                "summary": summary_a,
                "metrics": metrics_a,
                "rules": 0
            },
            "version_b": {
                "summary": summary_b,
                "metrics": metrics_b,
                "rules": len(rules),
                "rule_types": [r.type for r in rules]
            },
            "improvement": improvement
        }
        
        self.results.append(result)
        return result
    
    def display_comparison(self, result: Dict):
        """Display A/B test results in a nice table"""
        
        table = Table(title=f"A/B Test: {result['test_name']}")
        table.add_column("Metric", style="cyan")
        table.add_column("Version A (Baseline)", style="yellow")
        table.add_column("Version B (With Rules)", style="green")
        table.add_column("Change", style="magenta")
        
        # Word count
        a_len = result['version_a']['metrics']['length']
        b_len = result['version_b']['metrics']['length']
        change = b_len - a_len
        table.add_row(
            "Word Count",
            str(a_len),
            str(b_len),
            f"+{change}" if change > 0 else str(change)
        )
        
        # Sentences
        a_sent = result['version_a']['metrics']['sentences']
        b_sent = result['version_b']['metrics']['sentences']
        table.add_row(
            "Sentences",
            str(a_sent),
            str(b_sent),
            str(b_sent - a_sent)
        )
        
        # Statistics
        a_stats = "Yes" if result['version_a']['metrics']['has_statistics'] else "No"
        b_stats = "Yes" if result['version_b']['metrics']['has_statistics'] else "No"
        table.add_row(
            "Contains Statistics",
            a_stats,
            b_stats,
            "✓ Added" if result['improvement']['statistics_added'] else "-"
        )
        
        # Rules
        table.add_row(
            "Active Rules",
            "0",
            str(result['version_b']['rules']),
            f"+{result['version_b']['rules']}"
        )
        
        console.print(table)
        
        # Show summaries
        console.print(f"\n[yellow]Version A (Baseline):[/yellow]")
        console.print(result['version_a']['summary'])
        
        console.print(f"\n[green]Version B (With Rules):[/green]")
        console.print(result['version_b']['summary'])
    
    def save_results(self, filepath: str = "results/ab_test_results.json"):
        """Save all test results to file"""
        filepath = Path(filepath)
        filepath.parent.mkdir(exist_ok=True)
        
        with open(filepath, 'w') as f:
            json.dump(self.results, f, indent=2)
        
        console.print(f"\n[green]✓ Results saved to {filepath}[/green]")
    
    def generate_report(self) -> str:
        """Generate summary report of all tests"""
        if not self.results:
            return "No test results available"
        
        report = f"# Evaluation Report\n\n"
        report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        report += f"Total Tests: {len(self.results)}\n\n"
        
        for i, result in enumerate(self.results, 1):
            report += f"## Test {i}: {result['test_name']}\n\n"
            report += f"- Rules Applied: {result['version_b']['rules']}\n"
            report += f"- Word Count Change: {result['improvement']['length_change']}\n"
            report += f"- Statistics Added: {'Yes' if result['improvement']['statistics_added'] else 'No'}\n\n"
        
        return report


class ExpertEvaluator:
    """
    Simulate expert evaluation (in real scenario, humans would rate)
    """
    
    def __init__(self):
        self.criteria = {
            "accuracy": "How accurate is the summary?",
            "completeness": "Does it cover key points?",
            "clarity": "Is it clear and understandable?",
            "follows_rules": "Does it follow the specified rules?"
        }
    
    def evaluate(self, summary: str, rules: List[Rule]) -> Dict[str, int]:
        """
        Simulate expert evaluation (1-5 scale)
        In real implementation, this would be human input
        """
        # Mock evaluation scores
        scores = {
            "accuracy": 4,
            "completeness": 4,
            "clarity": 5,
            "follows_rules": 4 if rules else 3
        }
        
        return scores