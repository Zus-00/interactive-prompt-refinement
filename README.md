# Interactive Prompt Refinement

**Capstone Project - DA637E**  
**Students:** Zahi Faradji, Sirajulhaq Wahaj  
**Supervisors:** Alberto Biscalchin, Arezoo Sarkheyli-Hägele  
**Institution:** Malmö University, Sweden  
**Date:** January 2025

## Abstract

This project implements a proof-of-concept system for rule-based prompt refinement in Large Language Model (LLM) agents. The system converts natural language feedback into structured constraints that dynamically enhance agent prompts, enabling iterative improvement through user interaction. Developed as a contribution to the K2 "Large Language Models in Travel Behaviour" research initiative, this work addresses research questions RQ2 and RQ4 regarding iterative agent improvement and dynamic prompt adaptation mechanisms.

**Key Results:** The system achieves 81% average confidence in rule extraction, demonstrates +48% content improvement in A/B testing, and successfully coordinates multiple rules simultaneously.

---

## Research Context

This work contributes to the K2 research project at Malmö University, which investigates multi-agent LLM systems for analyzing elderly travel behavior and urban mobility patterns. Specifically, this project addresses:

- **RQ2:** How can LLM agents be improved through iterative user feedback mechanisms?
- **RQ4:** What technical approaches enable dynamic prompt adaptation in multi-agent systems?

---

## System Overview

### Architecture

The system implements a complete feedback-to-refinement pipeline:

```
Natural Language Feedback → Pattern-Based Classification → 
Structured Rule Extraction → Dynamic Prompt Enhancement → 
Improved Agent Output
```

### Core Components

1. **Rule Extraction Engine** (`src/rule_extraction.py`) - Pattern-matching system with confidence scoring
2. **Agent System** (`src/agent.py`) - PolicySummarizerAgent with dynamic prompt enhancement
3. **Evaluation Framework** (`src/evaluation.py`) - A/B testing with quantitative metrics
4. **Data Schemas** (`src/schemas.py`) - Pydantic models for type-safe data representation

### Key Capabilities

- Automated rule extraction from natural language feedback (70-95% confidence)
- Dynamic prompt enhancement with rule integration
- Multi-rule coordination with priority-based ordering
- Comprehensive A/B testing framework
- Complete reproducibility documentation

---

## Installation

### Prerequisites

- Python 3.12 or higher
- Conda (recommended) or venv
- Git

### Setup Instructions

```bash
# Clone repository
git clone https://github.com/YOUR-USERNAME/interactive-prompt-refinement.git
cd interactive-prompt-refinement

# Create environment
conda create -n prompt-refinement python=3.12
conda activate prompt-refinement

# Install dependencies
pip install -r requirements.txt
pip install -e .

# Verify installation
python src/test_setup.py
```

Expected output: All dependencies verified successfully.

---

## Running Experiments

### Experiment 1: Rule Extraction Validation

```bash
python src/test_extractor.py
```

**Purpose:** Validate pattern-based rule extraction system  
**Expected:** 5 test cases executed, 81% average confidence, <100ms processing time  
**Output:** Terminal display with confidence scores and extracted rules

### Experiment 2: A/B Testing Evaluation

```bash
python src/run_evaluation.py
```

**Purpose:** Measure quantifiable improvements when rules are applied  
**Expected:** 3 A/B tests completed with comparison metrics  
**Output:** `results/ab_test_results.json` and formatted terminal tables

### Interactive Demonstration

```bash
python src/demo_interactive.py
```

**Purpose:** Demonstrate complete feedback loop  
**Process:** Initial summary → User feedback → Rule extraction → Improved summary

---

## Experimental Results

### Rule Extraction Performance

| Metric | Value |
|--------|-------|
| Average Confidence | 81% |
| Confidence Range | 70-95% |
| Processing Speed | <100ms per feedback |
| Success Rate | 100% (all cases ≥70% threshold) |

### A/B Test Results

| Test Scenario | Rules Applied | Improvement Observed |
|---------------|---------------|---------------------|
| Statistics Enhancement | 1 | +10 words (+48%), 3 data points added |
| Length Constraint | 1 | No change (baseline compliant) |
| Combined Rules | 2 | +10 words (+48%), both constraints satisfied |

**Key Findings:**
- System produces measurable, quantifiable output changes
- Rules coordinate successfully without conflicts
- System avoids unnecessary modifications when baseline is compliant
- Proof-of-concept validates core hypothesis

---

## Project Structure

```
interactive-prompt-refinement/
├── src/                          # Source code
│   ├── schemas.py                # Data models (Pydantic)
│   ├── config.py                 # Configuration management
│   ├── rule_extraction.py        # Pattern-based rule extraction
│   ├── agent.py                  # LLM agent with dynamic prompts
│   ├── evaluation.py             # A/B testing framework
│   ├── demo_interactive.py       # Interactive demonstration
│   ├── test_extractor.py         # Rule extraction tests
│   └── run_evaluation.py         # Evaluation runner
├── data/                         # Input data
│   └── sample_policy.txt         # Test policy document
├── results/                      # Experimental outputs
│   └── ab_test_results.json      # A/B test data
├── docs/                         # Documentation
│   ├── EXPERIMENTAL_PROTOCOL.md  # Complete experimental protocol
│   ├── architecture.md           # System architecture details
│   └── progress_log.md           # Development timeline
├── tests/                        # Unit tests
├── requirements.txt              # Python dependencies
├── setup.py                      # Package configuration
└── README.md                     # This file
```

---

## Technical Stack

- **Python:** 3.12.12
- **Pydantic:** 2.5.0 (data validation and schemas)
- **Rich:** 13.7.0 (terminal formatting)
- **NumPy:** 1.26.0 (numerical operations)
- **Pandas:** 2.1.3 (data processing)
- **Pytest:** 7.4.3 (testing framework)

Complete dependency list: `requirements.txt`

---

## Documentation

### Complete Experimental Protocol

See `docs/EXPERIMENTAL_PROTOCOL.md` for comprehensive documentation including:
- Detailed experimental setup and environment
- Complete test case specifications
- Expected vs. actual results
- Reproducibility instructions
- Statistical analysis
- Known limitations

### System Architecture

See `docs/architecture.md` for technical details including:
- Component descriptions
- Data flow diagrams
- Design decisions and trade-offs
- Integration strategies
- Future enhancements

---

## Reproducibility

All experiments are fully reproducible:

- **Installation:** Complete setup instructions provided
- **Input Data:** Synthetic policy document included or embedded in code
- **Expected Outputs:** Specified for each experiment
- **Source Code:** All code available and documented
- **Results:** Preserved in `results/ab_test_results.json`

**Verification:** Follow instructions in `docs/EXPERIMENTAL_PROTOCOL.md`

---

## Known Limitations

### Technical Limitations

- Pattern-based extraction limited to predefined rule types
- Mock LLM responses used (not real API calls)
- Single-agent focus (no multi-agent coordination)
- In-memory rule storage (no persistence)

### Methodological Limitations

- Small evaluation dataset (5 test cases, 1 policy document)
- No human expert evaluation conducted
- No statistical significance testing (proof-of-concept scope)
- Limited to policy document domain

**Rationale:** Limitations are appropriate for capstone project scope and proof-of-concept objectives.

---

## Future Work

### Short-term Enhancements

- Real LLM API integration (OpenAI, Anthropic)
- Expanded test dataset (10+ policy documents)
- Human expert evaluation study
- Persistent rule storage (database)

### Long-term Extensions

- Datapizza framework integration for K2 project
- Multi-agent orchestration capabilities
- LLM-based rule extraction for flexibility
- Cross-domain validation and transfer learning

---

## Citation

If you use this work, please cite:

```
Faradji, Z., & Wahaj, S. (2025). Interactive Prompt Refinement: 
A Proof-of-Concept System for Dynamic LLM Agent Improvement. 
Capstone Project DA637E, Malmö University, Sweden.
```

**DOI:** [To be assigned via Zenodo]

---

## License

This project is released for academic and research purposes as part of the DA637E Capstone Project at Malmö University.

---

## Contact

**Students:**  
- Zahi Faradji
- Sirajulhaq Wahaj

**Supervisors:**  
- Alberto Biscalchin (alberto.biscalchin@mau.se)
- Arezoo Sarkheyli-Hägele

**Institution:** Malmö University, Department of Computer Science  
**Course:** DA637E - Capstone Project in Applied Data Science

---

## Acknowledgments

- Alberto Biscalchin and Arezoo Sarkheyli-Hägele for supervision and guidance
- K2 Research Project on Large Language Models in Travel Behaviour
- Malmö University Computer Science Department

---

**Status:** Proof-of-Concept Complete  
**Last Updated:** January 2025  
**Reproducibility:** Fully Documented