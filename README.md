# LLM-Powered Prompt Router

An intelligent router that classifies user intent and delegates requests to specialized expert AI personas.

## Expert Persona Design: Writing Coach
The Writing Coach is designed as a teacher that highlights mistakes instead of just fixing them for you. By refusing to rewrite your text, it forces the AI to explain 'why' a change is needed so you can become a better writer.

## Classifier Prompt Development
I focused on making the classifier strictly follow a JSON format so the code could always read it without errors. I included a confidence score to ensure the system asks for clarification whenever a message is too vague to categorize accurately.

## Setup
1. **Install Dependencies**:
   ```bash
   pip install openai python-dotenv
   ```
2. **Configuration**:
   Rename `.env.example` to `.env` and add your `OPENAI_API_KEY` or `XAI_API_KEY`.
3. **Run Tests**:
   ```bash
   python test_router.py
   ```

## Features
- **Classify then Respond**: Two-step architecture for better accuracy.
- **Manual Override**: Prefix messages with `@code`, `@data`, `@writing`, or `@career` to bypass the classifier.
- **Provider Agnostic**: Supports OpenAI and xAI Grok.
- **Observability**: Logs all requests to `route_log.jsonl`.
- **Docker Support**: Containerized for easy deployment.

## Docker Usage
1. **Ensure `.env` exists**: Make sure your API keys are set.
2. **Build and Run**:
   ```bash
   docker-compose up
   ```
   The container will run the test suite and output logs to the shared volume.
