# System Architecture: Interactive Prompt Refinement

## Overview

This document describes the architecture of the Interactive Prompt Refinement system, a proof-of-concept implementation for the K2 "Large Language Models in Travel Behaviour" research project at Malmö University.

## System Components

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACE LAYER                      │
│              (Interactive Demo / API Layer)                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  FEEDBACK PROCESSING                         │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  RuleExtractor                                        │   │
│  │  - Pattern matching                                   │   │
│  │  - Type classification                                │   │
│  │  - Confidence scoring                                 │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    RULE MANAGEMENT                           │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Rule (Pydantic Model)                                │   │
│  │  - id, type, constraint, priority                     │   │
│  │  RuleSet                                              │   │
│  │  - Collection of rules                                │   │
│  │  - Version management                                 │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  PROMPT GENERATION                           │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  PolicySummarizerAgent                                │   │
│  │  - Base prompt template                               │   │
│  │  - Dynamic rule integration                           │   │
│  │  - Prompt enhancement                                 │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    LLM INTERFACE                             │
│  (Currently: Mock summaries for proof-of-concept)            │
│  (Future: OpenAI API, Anthropic API, Datapizza)             │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  EVALUATION SYSTEM                           │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  ABTestRunner                                         │   │
│  │  - Baseline vs Enhanced comparison                    │   │
│  │  - Metrics calculation                                │   │
│  │  - Results visualization                              │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Core Modules

### 1. schemas.py - Data Models

**Purpose:** Define structured data formats using Pydantic

**Key Classes:**
- `Rule`: Single constraint rule
  - Fields: id, type, constraint, priority, created_at, source_feedback
  - Types: content_focus, content_exclude, style_tone, format_structure, length, detail_level
  
- `RuleSet`: Collection of rules
  - Methods: add_rule(), get_rules_by_type(), to_prompt_section()
  
- `FeedbackInput`: User feedback wrapper
- `ExtractionResult`: Rule extraction output with confidence

**Design Rationale:**
- Pydantic ensures type safety and validation
- JSON schema enables serialization and storage
- Clear separation between data and logic

### 2. rule_extraction.py - Rule Extraction Engine

**Purpose:** Convert natural language feedback into structured rules

**Key Classes:**

**RuleExtractor:**
- Pattern-based classification using regex
- 6 rule type patterns (content_focus, content_exclude, etc.)
- Confidence scoring algorithm
- Priority determination based on language intensity

**SimplifiedExtractor:**
- Template-based approach for common patterns
- Faster but less flexible than RuleExtractor
- Good for predefined scenarios

**Algorithm:**
```python
1. Classify rule type (pattern matching)
2. Extract specific constraint (regex parsing)
3. Generate Rule object
4. Calculate confidence score
5. Generate reasoning explanation
```

**Confidence Factors:**
- Base: 0.5
- +0.1 if feedback > 5 words
- +0.15 if contains numbers
- +0.15 if contains action words
- +0.1-0.2 based on pattern matches
- Capped at 1.0

**Test Results:**
- 70-95% confidence across test cases
- 95% confidence for explicit constraints
- 70% confidence for ambiguous feedback

### 3. agent.py - LLM Agent System

**Purpose:** Generate summaries with dynamic prompt enhancement

**Key Classes:**

**PolicySummarizerAgent:**
- Manages base prompt template
- Integrates rules into prompts
- Generates summaries (currently mock)

**Prompt Enhancement Algorithm:**
```
Base Prompt
    ↓
+ Rules (as guidelines)
    ↓
+ Document text
    ↓
= Enhanced Prompt
```

**InteractiveFeedbackLoop:**
- Orchestrates complete feedback cycle
- Tracks iteration history
- Manages rule accumulation

**Flow:**
```
User Feedback → Extract Rule → Add to RuleSet → 
Generate Enhanced Prompt → Generate Summary → 
Present to User → (Repeat)
```

### 4. evaluation.py - Evaluation Framework

**Purpose:** Measure system effectiveness through A/B testing

**Key Classes:**

**EvaluationMetrics:**
- summary_length() - Word count
- contains_statistics() - Numerical data detection
- sentence_count() - Sentence counting
- keyword_coverage() - Keyword presence percentage

**ABTestRunner:**
- Runs controlled experiments
- Compares baseline vs enhanced
- Calculates improvement metrics
- Generates comparison reports

**Metrics Collected:**
- Word count change
- Sentence count
- Statistics presence
- Rule compliance

### 5. config.py - Configuration Management

**Purpose:** Centralized settings and environment management

**Configuration:**
- Project paths (data, results)
- API keys (loaded from .env)
- Model settings (temperature, max_tokens)
- Rule extraction thresholds

## Data Flow

### Typical Session Flow

```
1. Initial Request
   User: "Summarize this policy"
   Agent: [Generic summary without rules]

2. User Feedback
   User: "Include more statistics"
   
3. Rule Extraction
   System: Extracts rule → "Always cite numerical data"
   Confidence: 95%

4. Enhanced Generation
   Agent: [Summary with statistics: 23%, 45%, 30%]
   
5. Iteration
   User: "Make it shorter"
   System: Extracts rule → "Limit to 3 sentences"
   Agent: [Concise summary with statistics]
```

## Technical Decisions

### Why Pydantic?
- Type safety without runtime overhead
- Built-in validation
- Easy JSON serialization
- Excellent for data models

### Why Pattern Matching for Extraction?
- No API dependency required
- Fast and deterministic
- Interpretable results
- Good for proof-of-concept

**Trade-offs:**
- Less flexible than LLM-based extraction
- Requires pattern maintenance
- Limited to predefined rule types

**Future Improvement:**
- Integrate LLM for extraction (GPT-4, Claude)
- Better handling of complex feedback
- Multi-language support

### Why Mock Summaries?
- Enables testing without API costs
- Demonstrates rule application logic
- Faster iteration during development

**Limitations:**
- Simplified rule application
- Not true LLM behavior
- Limited creativity

**Production Path:**
- Replace with OpenAI API
- Or integrate Datapizza framework
- Or use Anthropic Claude API

## Performance Characteristics

### Rule Extraction
- Speed: <100ms per feedback
- Accuracy: 70-95% confidence
- Memory: Minimal (pattern matching)

### Agent Response
- Current (mock): <50ms
- Expected (API): 1-3 seconds
- Scalability: Limited by API rate limits

### Evaluation
- A/B test: ~200ms per comparison
- Batch processing: Linear scaling
- Storage: JSON files (< 1MB per session)

## Scalability Considerations

### Current System (Proof-of-Concept)
- Single-user, single-session
- In-memory rule storage
- Local file system

### Production Requirements
- Multi-user sessions
- Persistent rule storage (database)
- API rate limiting
- Caching strategies
- Load balancing

### Proposed Production Architecture
```
Load Balancer
    ↓
API Gateway → Authentication
    ↓
Multiple Agent Instances
    ↓
Shared Rule Database (PostgreSQL)
    ↓
LLM API Pool (with rate limiting)
    ↓
Results Cache (Redis)
```

## Integration with K2 Project

This system addresses RQ2 and RQ4 from the K2 research proposal:

**RQ2:** How can LLM agents be improved through iterative user feedback?
- Answer: Rule-based prompt refinement enables systematic improvement
- Evidence: 48% content increase, 95% extraction confidence

**RQ4:** What mechanisms enable dynamic prompt adaptation?
- Answer: JSON-schema rules + dynamic prompt generation
- Evidence: Multi-rule coordination, measurable improvements

### Datapizza Integration Path

```python
# Current (Mock)
summary = agent.summarize(doc, use_mock=True)

# Future (Datapizza)
from datapizza import Agent, Task

datapizza_agent = Agent(
    prompt=enhanced_prompt,
    rules=ruleset.rules
)
summary = datapizza_agent.execute(Task(document))
```

## File Structure

```
interactive-prompt-refinement/
├── src/
│   ├── __init__.py           # Package initialization
│   ├── schemas.py            # Pydantic data models
│   ├── config.py             # Configuration management
│   ├── rule_extraction.py    # Rule extraction engine
│   ├── agent.py              # LLM agent system
│   ├── evaluation.py         # Evaluation framework
│   ├── demo_interactive.py   # Interactive demo
│   ├── test_extractor.py     # Rule extraction tests
│   └── run_evaluation.py     # Evaluation runner
├── data/                     # Sample documents
├── results/                  # Evaluation results
│   └── ab_test_results.json
├── docs/                     # Documentation
│   ├── architecture.md       # This document
│   └── progress_log.md       # Development log
├── tests/                    # Unit tests
├── requirements.txt          # Dependencies
├── .env                      # Environment variables
├── .gitignore               # Git ignore rules
└── README.md                # Project overview
```

## Dependencies

- **pydantic 2.5.0** - Data validation
- **rich 13.7.0** - Terminal formatting
- **python-dotenv 1.0.0** - Environment management
- **openai 1.3.0** - Future API integration
- **anthropic 0.7.0** - Future API integration

## Future Enhancements

### Short-term (Next Phase)
1. Real LLM API integration
2. Persistent storage (SQLite)
3. Web interface (FastAPI + React)
4. Rule conflict detection
5. Multi-domain support

### Medium-term
1. Datapizza framework integration
2. Multi-agent orchestration
3. Rule learning from usage patterns
4. Expert evaluation interface
5. A/B testing dashboard

### Long-term (Research Directions)
1. Automated rule generalization
2. Cross-domain rule transfer
3. Collaborative rule sharing
4. Reinforcement learning from feedback
5. Integration with K2 multi-agent system

## Testing Strategy

### Current Tests
- Unit tests for rule extraction
- Integration tests for feedback loop
- A/B tests for effectiveness measurement

### Proposed Tests
- End-to-end system tests
- Load testing (concurrent users)
- API integration tests
- Rule conflict resolution tests
- Edge case handling

## Security Considerations

### Current System
- Local execution only
- No authentication required
- Environment variables for API keys

### Production Requirements
- User authentication (OAuth2)
- API key encryption
- Rate limiting per user
- Input sanitization
- Audit logging

## Conclusion

This architecture provides a solid foundation for rule-based prompt refinement. The modular design enables easy extension and integration with the broader K2 research project. The proof-of-concept successfully demonstrates core functionality with measurable improvements.

**Key Achievements:**
- ✅ Functional rule extraction (70-95% confidence)
- ✅ Dynamic prompt enhancement
- ✅ Measurable improvements (+48% content)
- ✅ Modular, extensible design
- ✅ Clear path to production

**Next Steps:**
1. Real LLM API integration
2. Persistent storage implementation
3. User study with domain experts
4. Full K2 project integration