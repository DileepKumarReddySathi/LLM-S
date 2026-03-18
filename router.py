import os
import json
import logging
from typing import Dict, Any
from openai import OpenAI
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPTS, CLASSIFIER_PROMPT

# Load environment variables
load_dotenv()

# Configuration for OpenAI or xAI Grok
API_KEY = os.getenv("XAI_API_KEY") or os.getenv("OPENAI_API_KEY")
BASE_URL = os.getenv("XAI_BASE_URL") or "https://api.openai.com/v1"
CLASSIFIER_MODEL = os.getenv("CLASSIFIER_MODEL", "gpt-4o-mini")
GENERATOR_MODEL = os.getenv("GENERATOR_MODEL", "gpt-4o")

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

LOG_FILE = "route_log.jsonl"

def classify_intent(message: str) -> Dict[str, Any]:
    """
    Classifies the user's intent using an LLM.
    Returns a dictionary with 'intent' and 'confidence'.
    """
    try:
        response = client.chat.completions.create(
            model=CLASSIFIER_MODEL,
            messages=[
                {"role": "system", "content": CLASSIFIER_PROMPT},
                {"role": "user", "content": message}
            ],
            response_format={"type": "json_object"}
        )
        
        content = response.choices[0].message.content
        # Robust parsing: handle potential markdown wrapping if response_format fails or for older models
        if content.startswith("```json"):
            content = content.replace("```json", "", 1).replace("```", "", 1).strip()
        
        return json.loads(content)
    except Exception as e:
        print(f"Error in classify_intent: {e}")
        return {"intent": "unclear", "confidence": 0.0}

def route_and_respond(message: str, intent_info: Dict[str, Any]) -> str:
    """
    Routes the message to the appropriate expert persona and generates a response.
    """
    intent = intent_info.get("intent", "unclear")
    confidence = intent_info.get("confidence", 0.0)
    
    # Requirement 4: Handle 'unclear' intent or low confidence
    if intent == "unclear" or confidence < 0.7:
        return (
            "I'm not exactly sure how to help with that. Are you asking for help with "
            "coding, data analysis, writing, or career advice? Please provide more details."
        )

    system_prompt = SYSTEM_PROMPTS.get(intent)
    if not system_prompt:
        return (
            f"I'm sorry, I don't have a specialized persona for '{intent}'. "
            "I can help with coding, data, writing, or career advice. Could you clarify your request?"
        )

    try:
        response = client.chat.completions.create(
            model=GENERATOR_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error in route_and_respond: {e}")
        return "I encountered an error while generating a response. Please try again."

def log_route(user_message: str, intent_info: Dict[str, Any], final_response: str):
    """
    Logs the routing decision and final response to a JSON Lines file.
    """
    log_entry = {
        "intent": intent_info.get("intent"),
        "confidence": intent_info.get("confidence"),
        "user_message": user_message,
        "final_response": final_response
    }
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(log_entry) + "\n")

def process_message(message: str) -> str:
    """
    Full pipeline: check for manual override, classify, route, respond, and log.
    """
    # Manual Override Detection
    lower_msg = message.lower().strip()
    intent_info = None
    
    for label in SYSTEM_PROMPTS.keys():
        if lower_msg.startswith(f"@{label}"):
            intent_info = {"intent": label, "confidence": 1.0}
            # Strip the prefix from the message for the expert LLM call
            message = message[len(f"@{label}"):].strip()
            break
    
    if not intent_info:
        intent_info = classify_intent(message)
    
    response = route_and_respond(message, intent_info)
    log_route(message, intent_info, response)
    return response

if __name__ == "__main__":
    # For quick manual testing
    test_msgs = [
        "how do i sort a list in python?",
        "@code how do i sort a list in python?",
        "hey"
    ]
    for m in test_msgs:
        print(f"\nUser: {m}")
        print(f"Assistant: {process_message(m)}")
