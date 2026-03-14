from router import process_message

TEST_MESSAGES = [
    "how do i sort a list of objects in python?",
    "explain this sql query for me",
    "This paragraph sounds awkward, can you help me fix it?",
    "I'm preparing for a job interview, any tips?",
    "what's the average of these numbers: 12, 45, 23, 67, 34",
    "Help me make this better.",
    "I need to write a function that takes a user id and returns their profile, but also i need help with my resume.",
    "hey",
    "Can you write me a poem about clouds?",
    "Rewrite this sentence to be more professional.",
    "I'm not sure what to do with my career.",
    "what is a pivot table",
    "fxi thsi bug pls: for i in range(10) print(i)",
    "How do I structure a cover letter?",
    "My boss says my writing is too verbose."
]

def run_tests():
    print("Starting LLM-Powered Prompt Router Tests...\n")
    for i, msg in enumerate(TEST_MESSAGES, 1):
        print(f"--- Test Case {i} ---")
        print(f"User: {msg}")
        # We don't print the intent here because it's internal to process_message
        # but the logging will capture it.
        response = process_message(msg)
        print(f"Assistant: {response}\n")
    print("Tests completed. Check route_log.jsonl for details.")

if __name__ == "__main__":
    run_tests()
