# AI Test Failure Triage Assistant

An AI-powered test failure triage assistant that analyzes regression failures, classifies root causes, enriches results using tools and knowledge retrieval, and generates structured recommendations.

## Features

* Local LLM execution using Ollama
* Structured JSON outputs
* Pydantic validation
* Dynamic tool selection
* Failure ownership mapping
* Runbook retrieval
* Knowledge retrieval (RAG-lite)
* Confidence scoring

## Architecture

```text
Failure Report
      ↓
FailureTriageAgent
      ↓
LLM Analysis
      ↓
Tool Selection
      ↓
Owner Lookup
      ↓
Runbook Lookup
      ↓
Known Issue Lookup
      ↓
Knowledge Retrieval
      ↓
FailureResult
```

## Tech Stack

* Python
* Ollama
* Qwen2.5
* Pydantic
* Pytest

## Sample Run

```bash
python main.py analyze failures/upgrade_failure.txt
```

## Concepts Demonstrated

* Structured Outputs
* Agent Architecture
* Tool Calling
* Dynamic Tool Selection
* Retrieval-Augmented Generation (RAG-lite)
* Schema Validation

## Future Enhancements

* Embeddings
* Vector Search
* Real RAG
* Jira Integration
* Grafana Integration
* Kubernetes Integration
