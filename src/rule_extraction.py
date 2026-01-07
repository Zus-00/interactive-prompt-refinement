"""
Rule Extraction Module
Converts user feedback into structured rules
"""

import re
import json
from typing import List, Tuple, Optional
from datetime import datetime

from src.schemas import Rule, FeedbackInput, ExtractionResult
from src.config import Config


class RuleExtractor:
    """
    Extracts rules from user feedback using pattern matching and NLP
    """
    
    def __init__(self):
        self.config = Config()
        
        # Keywords that indicate different rule types
        self.rule_type_patterns = {
            "content_focus": [
                r"include|add|focus on|emphasize|highlight|need|want|more",
                r"statistics|numbers|data|metrics|specific",
                r"important|crucial|key|essential"
            ],
            "content_exclude": [
                r"remove|exclude|skip|ignore|don't|avoid|less",
                r"unnecessary|irrelevant|not needed"
            ],
            "style_tone": [
                r"tone|style|formal|casual|professional|friendly",
                r"voice|manner|approach"
            ],
            "format_structure": [
                r"format|structure|organize|arrange|layout",
                r"bullet|list|paragraph|section"
            ],
            "length": [
                r"shorter|longer|brief|concise|detailed|length",
                r"sentence|word|paragraph",
                r"too long|too short"
            ],
            "detail_level": [
                r"more detail|less detail|depth|thorough|comprehensive",
                r"surface level|high level|in-depth"
            ]
        }
    
    def extract_rules(self, feedback_input: FeedbackInput) -> ExtractionResult:
        """
        Main method to extract rules from feedback
        
        Args:
            feedback_input: User feedback object
            
        Returns:
            ExtractionResult with extracted rules and confidence
        """
        feedback_text = feedback_input.feedback_text.lower()
        
        # Step 1: Determine rule type
        rule_type = self._classify_rule_type(feedback_text)
        
        # Step 2: Extract specific constraint
        constraint = self._extract_constraint(feedback_text, rule_type)
        
        # Step 3: Generate rule
        rule = self._create_rule(
            rule_type=rule_type,
            constraint=constraint,
            source_feedback=feedback_input.feedback_text
        )
        
        # Step 4: Calculate confidence
        confidence = self._calculate_confidence(feedback_text, rule_type)
        
        # Step 5: Generate reasoning
        reasoning = self._generate_reasoning(rule_type, constraint, confidence)
        
        return ExtractionResult(
            extracted_rules=[rule],
            confidence=confidence,
            reasoning=reasoning
        )
    
    def _classify_rule_type(self, feedback_text: str) -> str:
        """
        Classify what type of rule this feedback implies
        """
        scores = {}
        
        for rule_type, patterns in self.rule_type_patterns.items():
            score = 0
            for pattern in patterns:
                if re.search(pattern, feedback_text, re.IGNORECASE):
                    score += 1
            scores[rule_type] = score
        
        # Return type with highest score
        best_type = max(scores, key=scores.get)
        
        # Default to content_focus if no clear match
        return best_type if scores[best_type] > 0 else "content_focus"
    
    def _extract_constraint(self, feedback_text: str, rule_type: str) -> str:
        """
        Extract the specific constraint from feedback
        """
        # Common patterns for extracting specifics
        
        # For statistics/numbers
        if re.search(r"statistic|number|data|metric|specific", feedback_text):
            return "Always cite numerical data and statistics from the source document"
        
        # For length constraints
        length_match = re.search(r"(\d+)\s*(sentence|word|paragraph)", feedback_text)
        if length_match:
            num = length_match.group(1)
            unit = length_match.group(2)
            return f"Limit output to maximum {num} {unit}s"
        
        if re.search(r"shorter|brief|concise", feedback_text):
            return "Keep the summary concise and brief, focusing only on key points"
        
        if re.search(r"longer|more detail|thorough", feedback_text):
            return "Provide comprehensive details and thorough explanation"
        
        # For focus areas
        focus_match = re.search(r"(?:focus on|emphasize|highlight)\s+(\w+(?:\s+\w+)?)", feedback_text)
        if focus_match:
            topic = focus_match.group(1)
            return f"Emphasize and prioritize information about {topic}"
        
        # For exclusions
        if re.search(r"remove|exclude|skip|don't include", feedback_text):
            exclude_match = re.search(r"(?:remove|exclude|skip|don't include)\s+(\w+)", feedback_text)
            if exclude_match:
                topic = exclude_match.group(1)
                return f"Exclude or minimize information about {topic}"
        
        # For tone/style
        if re.search(r"formal|professional", feedback_text):
            return "Use formal and professional language"
        
        if re.search(r"casual|friendly|conversational", feedback_text):
            return "Use casual and conversational tone"
        
        # Generic fallback based on type
        generic_constraints = {
            "content_focus": "Focus on the main topics and important details",
            "content_exclude": "Avoid including less relevant information",
            "style_tone": "Adjust writing style appropriately",
            "format_structure": "Organize content in a clear structure",
            "length": "Adjust length appropriately",
            "detail_level": "Balance level of detail appropriately"
        }
        
        return generic_constraints.get(rule_type, "Follow user guidance")
    
    def _create_rule(self, rule_type: str, constraint: str, source_feedback: str) -> Rule:
        """
        Create a Rule object from extracted information
        """
        # Generate unique ID
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        rule_id = f"rule_{rule_type}_{timestamp}"
        
        # Create description
        description = f"Extracted from feedback: {source_feedback[:50]}..."
        
        # Determine priority based on feedback intensity
        priority = self._determine_priority(source_feedback)
        
        return Rule(
            id=rule_id,
            type=rule_type,
            description=description,
            constraint=constraint,
            priority=priority,
            source_feedback=source_feedback
        )
    
    def _determine_priority(self, feedback_text: str) -> int:
        """
        Determine priority based on feedback language intensity
        """
        feedback_lower = feedback_text.lower()
        
        # High priority indicators
        if any(word in feedback_lower for word in ["must", "critical", "essential", "crucial", "important"]):
            return 5
        
        # Medium-high priority
        if any(word in feedback_lower for word in ["should", "need", "require", "necessary"]):
            return 4
        
        # Medium priority
        if any(word in feedback_lower for word in ["would like", "prefer", "want"]):
            return 3
        
        # Default priority
        return 2
    
    def _calculate_confidence(self, feedback_text: str, rule_type: str) -> float:
        """
        Calculate confidence score for the extraction
        """
        confidence = 0.5  # Base confidence
        
        # Increase confidence if feedback is specific
        if len(feedback_text.split()) > 5:
            confidence += 0.1
        
        # Increase if contains numbers or specific terms
        if re.search(r"\d+", feedback_text):
            confidence += 0.15
        
        # Increase if contains clear action words
        action_words = ["include", "remove", "add", "focus", "exclude", "emphasize"]
        if any(word in feedback_text.lower() for word in action_words):
            confidence += 0.15
        
        # Increase if strongly matches rule type patterns
        pattern_matches = sum(
            1 for pattern in self.rule_type_patterns[rule_type]
            if re.search(pattern, feedback_text, re.IGNORECASE)
        )
        confidence += min(pattern_matches * 0.1, 0.2)
        
        return min(confidence, 1.0)  # Cap at 1.0
    
    def _generate_reasoning(self, rule_type: str, constraint: str, confidence: float) -> str:
        """
        Generate human-readable reasoning for the extraction
        """
        confidence_level = "high" if confidence > 0.8 else "medium" if confidence > 0.6 else "low"
        
        reasoning = (
            f"Classified as '{rule_type}' rule with {confidence_level} confidence ({confidence:.2f}). "
            f"Extracted constraint: '{constraint}'. "
        )
        
        if confidence < 0.7:
            reasoning += "Note: Confidence is below threshold, manual review recommended."
        
        return reasoning


class SimplifiedExtractor:
    """
    Simplified version that uses predefined templates
    Useful when we don't have access to LLM APIs
    """
    
    def __init__(self):
        self.templates = {
            "statistics": {
                "type": "content_focus",
                "constraint": "Always cite numerical data and statistics from the source document",
                "keywords": ["statistic", "number", "data", "metric", "specific", "percentage"]
            },
            "brevity": {
                "type": "length",
                "constraint": "Keep the summary concise, maximum 3-4 sentences",
                "keywords": ["short", "brief", "concise", "too long"]
            },
            "detail": {
                "type": "detail_level",
                "constraint": "Provide comprehensive details and thorough explanation",
                "keywords": ["more detail", "thorough", "comprehensive", "in-depth"]
            },
            "accessibility": {
                "type": "content_focus",
                "constraint": "Emphasize accessibility challenges and solutions",
                "keywords": ["accessibility", "accessible", "barrier", "challenge"]
            }
        }
    
    def extract_from_feedback(self, feedback_text: str) -> Optional[Rule]:
        """
        Simple template-based extraction
        """
        feedback_lower = feedback_text.lower()
        
        # Find matching template
        for template_name, template in self.templates.items():
            if any(keyword in feedback_lower for keyword in template["keywords"]):
                return Rule(
                    id=f"rule_{template_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                    type=template["type"],
                    description=f"Template rule: {template_name}",
                    constraint=template["constraint"],
                    priority=3,
                    source_feedback=feedback_text
                )
        
        return None


# Helper function for quick testing
def quick_extract(feedback: str) -> dict:
    """
    Quick function to test extraction
    """
    extractor = RuleExtractor()
    feedback_input = FeedbackInput(
        feedback_text=feedback,
        agent_output="Sample output"
    )
    result = extractor.extract_rules(feedback_input)
    
    return {
        "rule": result.extracted_rules[0].model_dump(),
        "confidence": result.confidence,
        "reasoning": result.reasoning
    }