# Digital Twin Assistant

This repository contains a digital twin assistant built using the OpenAI Agents SDK and Gradio. The assistant acts as a digital version of a person, using their LinkedIn profile and summary as context to chat with visitors.

## Prerequisites

- Python 3.10+
- An API key for OpenRouter (or another supported API provider)

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Variables:**
   Copy `.env.example` to `.env` and fill in your API keys:
   ```bash
   cp .env.example .env
   ```

3. **Provide Context Data:**
   Make sure to provide your context files:
   - `summary.txt`: A text file containing a summary of the person you are representing.
   - `linkedin.pdf`: A PDF export of the person's LinkedIn profile.

## Running the Assistant

Execute the main script:
```bash
python assistant.py
```
This will launch a Gradio chat interface in your browser.
