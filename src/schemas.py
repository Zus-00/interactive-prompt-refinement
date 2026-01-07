"""
Data schemas for rule-based prompt refinement
"""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field
from datetime import datetime


class Rule(BaseModel):
    """
    Represents a single constraint rule extracted from user feedback
    """
    id: str = Field(..., description="Unique identifier for the rule")
    type: Literal[
        "content_focus",      # What to emphasize
        "content_exclude",    # What to avoid
        "style_tone",         # How to write
        "format_structure",   # How to organize
        "length",             # How long/short
        "detail_level"        # How detailed
    ] = Field(..., description="Category of the rule")
    
    description: str = Field(..., description="Human-readable rule description")
    constraint: str = Field(..., description="Specific instruction for the LLM")
    priority: int = Field(default=1, ge=1, le=5, description="Rule importance (1-5)")
    created_at: datetime = Field(default_factory=datetime.now)
    source_feedback: Optional[str] = Field(None, description="Original user feedback")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "rule_001",
                "type": "content_focus",
                "description": "Include specific statistics",
                "constraint": "Always cite numerical data from source document",
                "priority": 3,
                "source_feedback": "I need more specific numbers in the summary"
            }
        }


class RuleSet(BaseModel):
    """
    Collection of rules for a specific task/domain
    """
    name: str = Field(..., description="Name of this ruleset")
    description: str = Field(..., description="What this ruleset is for")
    rules: List[Rule] = Field(default_factory=list)
    version: str = Field(default="1.0.0")
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    def add_rule(self, rule: Rule):
        """Add a new rule to the set"""
        self.rules.append(rule)
        self.updated_at = datetime.now()
    
    def get_rules_by_type(self, rule_type: str) -> List[Rule]:
        """Get all rules of a specific type"""
        return [r for r in self.rules if r.type == rule_type]
    
    def to_prompt_section(self) -> str:
        """Convert rules to text for adding to LLM prompt"""
        if not self.rules:
            return ""
        
        prompt_text = "\n**Guidelines:**\n"
        for rule in sorted(self.rules, key=lambda x: x.priority, reverse=True):
            prompt_text += f"- {rule.constraint}\n"
        
        return prompt_text


class FeedbackInput(BaseModel):
    """
    User feedback about agent output
    """
    feedback_text: str = Field(..., description="What the user said")
    agent_output: str = Field(..., description="The output being critiqued")
    timestamp: datetime = Field(default_factory=datetime.now)


class ExtractionResult(BaseModel):
    """
    Result of extracting rules from feedback
    """
    extracted_rules: List[Rule]
    confidence: float = Field(..., ge=0.0, le=1.0)
    reasoning: str = Field(..., description="Why these rules were extracted")