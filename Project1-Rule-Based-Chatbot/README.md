# Project 1: Rule-Based AI Chatbot 🤖

## Description
A rule-based chatbot built using Python dictionary lookups (O(1) efficiency)
instead of if-else ladders (O(n)). Implements the IPO model with input
sanitization, a knowledge base, and a continuous loop with an exit strategy.

## How to Run
```bash
python chatbot.py
```

## Key Concepts
- Input sanitization with `.lower().strip()`
- Dictionary-based O(1) lookup vs if-elif O(n) anti-pattern
- Infinite loop with clean break command
- AI Guardrails (White Box / Deterministic logic)

## Technologies Used
- Python (No external libraries required)

## Sample Conversation
```
You: hello
Bot: Hi there! Welcome to DecodeLabs AI Assistant!

You: what is ai
Bot: AI is the simulation of human intelligence by machines.

You: exit
Bot: Goodbye! Session ended.
```