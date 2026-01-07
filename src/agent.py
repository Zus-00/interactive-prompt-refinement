"""
LLM Agent with Rule-Based Prompt Enhancement
"""

from typing import List, Optional
from datetime import datetime

from src.schemas import Rule, RuleSet
from src.config import Config


class PolicySummarizerAgent:
    """
    Agent that summarizes policy documents with dynamic rule-based constraints
    """
    
    def __init__(self, ruleset: Optional[RuleSet] = None):
        """
        Initialize agent with optional ruleset
        
        Args:
            ruleset: RuleSet to apply to prompts
        """
        self.config = Config()
        self.ruleset = ruleset or RuleSet(
            name="default",
            description="Default ruleset for policy summarization"
        )
        self.base_prompt = self._create_base_prompt()
    
    def _create_base_prompt(self) -> str:
        """Create the base prompt template"""
        return """You are an expert policy analyst. Your task is to summarize policy documents clearly and accurately.

Analyze the following policy document and provide a concise summary."""
    
    def add_rule(self, rule: Rule):
        """Add a rule to the agent's ruleset"""
        self.ruleset.add_rule(rule)
    
    def generate_enhanced_prompt(self, document_text: str) -> str:
        """
        Generate prompt with rules applied
        
        Args:
            document_text: The policy document to summarize
            
        Returns:
            Enhanced prompt string with rules integrated
        """
        # Start with base prompt
        prompt = self.base_prompt
        
        # Add rules if any exist
        if self.ruleset.rules:
            rules_section = self.ruleset.to_prompt_section()
            prompt += f"\n{rules_section}"
        
        # Add the document
        prompt += f"\n\n**Policy Document:**\n{document_text}"
        
        # Add final instruction
        prompt += "\n\n**Summary:**"
        
        return prompt
    
    def summarize(self, document_text: str, use_mock: bool = True) -> str:
        """
        Generate summary of document
        
        Args:
            document_text: Policy document to summarize
            use_mock: If True, return mock response (for testing without API)
            
        Returns:
            Summary text
        """
        enhanced_prompt = self.generate_enhanced_prompt(document_text)
        
        if use_mock:
            return self._generate_mock_summary(document_text)
        else:
            # TODO: Implement actual LLM API call
            # return self._call_llm_api(enhanced_prompt)
            return "LLM API integration coming soon..."
    
    def _generate_mock_summary(self, document_text: str) -> str:
        """
        Generate a mock summary for testing (simulates following rules)
        """
        # Parse key information from document
        lines = document_text.split('\n')
        
        # Extract basic info
        summary_parts = []
        
        # Check if we have statistics rule
        has_stats_rule = any(
            'statistic' in rule.constraint.lower() or 'numerical' in rule.constraint.lower()
            for rule in self.ruleset.rules
        )
        
        # Check length constraints
        length_constraint = None
        for rule in self.ruleset.rules:
            if rule.type == "length":
                # Extract number from constraint
                import re
                match = re.search(r'(\d+)\s*sentence', rule.constraint)
                if match:
                    length_constraint = int(match.group(1))
        
        # Check focus areas
        focus_topics = []
        for rule in self.ruleset.rules:
            if rule.type == "content_focus" and "emphasize" in rule.constraint.lower():
                focus_topics.append(rule.constraint)
        
        # Generate summary based on rules
        if has_stats_rule:
            summary_parts.append(
                "The policy addresses key statistics: 23% elderly population, "
                "45% report transportation difficulties, 30% of bus stops have seating."
            )
        else:
            summary_parts.append(
                "The policy addresses elderly transportation challenges in Malmö."
            )
        
        if focus_topics:
            summary_parts.append(
                "Focus areas include accessibility barriers such as inadequate seating "
                "and digital payment system challenges."
            )
        
        summary_parts.append(
            "Solutions include the 'Närtrafik' door-to-door service, "
            "200 additional benches, and driver training programs."
        )
        
        # Apply length constraint
        full_summary = " ".join(summary_parts)
        
        if length_constraint:
            sentences = full_summary.split('. ')
            full_summary = '. '.join(sentences[:length_constraint]) + '.'
        
        return full_summary
    
    def get_current_rules_summary(self) -> str:
        """Get human-readable summary of active rules"""
        if not self.ruleset.rules:
            return "No active rules"
        
        summary = f"Active Rules ({len(self.ruleset.rules)}):\n"
        for i, rule in enumerate(self.ruleset.rules, 1):
            summary += f"{i}. [{rule.type}] {rule.constraint}\n"
        
        return summary


class InteractiveFeedbackLoop:
    """
    Manages the complete feedback loop: Agent → Output → Feedback → Rules → Enhanced Agent
    """
    
    def __init__(self):
        self.agent = PolicySummarizerAgent()
        self.history = []
    
    def run_iteration(
        self,
        document_text: str,
        feedback: Optional[str] = None
    ) -> dict:
        """
        Run one iteration of the feedback loop
        
        Args:
            document_text: Policy document to summarize
            feedback: Optional user feedback from previous iteration
            
        Returns:
            Dictionary with summary, prompt, and metadata
        """
        from src.rule_extraction import RuleExtractor
        from src.schemas import FeedbackInput
        
        # If feedback provided, extract and add rules
        if feedback:
            extractor = RuleExtractor()
            feedback_input = FeedbackInput(
                feedback_text=feedback,
                agent_output=self.history[-1]["summary"] if self.history else ""
            )
            
            extraction_result = extractor.extract_rules(feedback_input)
            
            for rule in extraction_result.extracted_rules:
                self.agent.add_rule(rule)
            
            print(f"\n✓ Extracted rule: {extraction_result.extracted_rules[0].constraint}")
            print(f"  Confidence: {extraction_result.confidence:.2f}")
        
        # Generate summary
        enhanced_prompt = self.agent.generate_enhanced_prompt(document_text)
        summary = self.agent.summarize(document_text, use_mock=True)
        
        # Record iteration
        iteration = {
            "timestamp": datetime.now(),
            "iteration_number": len(self.history) + 1,
            "feedback": feedback,
            "active_rules": len(self.agent.ruleset.rules),
            "prompt": enhanced_prompt,
            "summary": summary
        }
        
        self.history.append(iteration)
        
        return iteration
    
    def get_history_summary(self) -> str:
        """Get summary of all iterations"""
        if not self.history:
            return "No iterations yet"
        
        summary = f"Feedback Loop History ({len(self.history)} iterations):\n\n"
        
        for iteration in self.history:
            summary += f"Iteration {iteration['iteration_number']}:\n"
            summary += f"  Rules: {iteration['active_rules']}\n"
            if iteration['feedback']:
                summary += f"  Feedback: {iteration['feedback'][:60]}...\n"
            summary += f"  Summary length: {len(iteration['summary'])} chars\n\n"
        
        return summary