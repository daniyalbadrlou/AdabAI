# AdabAI

### Context-Aware AI Text Sanitization

AdabAI is a Python-based AI tool designed to detect
offensive, vulgar, and insulting expressions in Persian
text and replace them with contextually appropriate
alternatives.

Unlike traditional profanity filters, AdabAI uses an
LLM to understand context and generate suitable
replacements dynamically.

## Features

- Persian text normalization
- Context-aware offensive language detection
- AI-powered contextual rewriting
- Dynamic replacement generation
- Structured JSON output
- Command-line interface
- Input validation
- Automated tests

## Architecture

User Input
    |
    v
Text Normalizer
    |
    v
AdabAI Analyzer
    |
    v
Groq LLM Client
    |
    v
Output Validation
    |
    v
Sanitized Text

## Requirements

- Python 3.10+
- Groq API Key

## Installation

Clone the repository:

    git clone https://github.com/daniyalbadrlou/AdabAI.git

Enter the project directory:

    cd AdabAI

Create a virtual environment:

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

Create your environment file:

    copy .env.example .env

Add your Groq API key to .env.

## Usage

Interactive mode:

    python main.py

Direct text input:

    python main.py "Your Persian text here"

JSON output:

    python main.py "Your Persian text here" --json

## Testing

Run all tests:

    pytest -v

## Project Status

MVP development.

## License

MIT
