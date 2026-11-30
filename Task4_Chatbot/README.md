# Task 4: Rule-Based Interactive Terminal Chatbot

A terminal chatbot that answers FAQs using keyword matching, regex and fuzzy matching.

## Features
- Loads greetings and FAQs from `sample_faq.json`
- Input normalization (lowercase, punctuation and whitespace cleanup)
- Multi-intent matching (answers several questions in one message)
- Conversation state: greeting -> assisting -> exit
- Fallback replies for unrecognized queries
- Exit with `bye`, `exit` or `quit`
- Handles a missing or invalid JSON file, Ctrl+C and Ctrl+D

## How to Run
    python chatbot.py
    python chatbot.py custom_faq.json   # optional custom dataset

## Example
    You: hi
    Datheon Assistant: Hello! How can I help you today?
    You: what are your timings and when will I get my certificate?
    Datheon Assistant:
    - We operate Monday through Friday from 9:00 AM to 6:00 PM IST.
    - Certificates are reviewed and issued within 3-5 business days after your code review.
    You: bye
    Datheon Assistant: Goodbye! Have a great day.

## Tools
Python 3, `re`, `json`, `difflib`