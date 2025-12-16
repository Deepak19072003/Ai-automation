# AI Automation Replica

This project is a Python-based replica of the AI automation workflows demonstrated in the provided case studies. It replicates the core logic of:
1.  **AI Inbox Manager:** Classifies emails and drafts responses based on priority.
2.  **Social Media Agent:** Researches topics/URLs and generates multi-platform content.

## Core Functionality

- **Google Gemini 2.5 Flash:** Used as the reasoning engine for high speed and low latency.
- **Structured Output:** Enforces JSON schemas for reliable email classification.
- **Google Search Grounding:** Gives the LLM access to real-time data for content generation (replacing Tavily).
- **Local Persistence:** Simulates database/sheet storage by saving outputs to local JSON logs.

## Setup & Installation

1.  **Install Dependencies:**
    ```bash
    pip install google-genai
    ```

2.  **Set API Key:**
    ```bash
    # Windows (PowerShell)
    $env:GEMINI_API_KEY="your_api_key_here"
    ```

3.  **Run the Agent:**
    ```bash
    python ai_automator_replica.py
    ```

## Design Decisions

- **Why Python?** Chosen over n8n to demonstrate modular, version-controlled, and scalable logic implementation.
- **Why Gemini?** Provides native Google Search capabilities and large context windows suitable for analyzing long email threads or articles.