# Techkraft AI Intern Assignment

## Project Overview

This project demonstrates basic NLP preprocessing, API integration, data processing, and fundamental AI/RAG concepts.

## Project Tasks

### Part 1: NLP Ticket Cleaner
- Removes duplicate tickets.
- Filters invalid or empty queries.
- Removes HTML tags and extra whitespace.
- Converts text to lowercase and tokenizes it.
- Removes common English stop words.
- Analyzes ticket categories and keyword frequency.
- Saves processed data to `data/cleaned_tickets.json`.

### Part 2: API Client
- Fetches posts from JSONPlaceholder API.
- Processes the first five posts.
- Extracts document ID, title, content, and word count.
- Handles connection errors, timeouts, and HTTP errors.
- Provides fallback mock documents if the API request fails.

### Part 3: AI and RAG Concepts
- HR FAQ chatbot prompt design.
- RAG chunking and overlap strategy.
- Prompt injection example and defense mechanisms.

## Project Structure

```text
techkraft-ai-intern-assignment/
│
├── data/
│   ├── support_tickets.json
│   └── cleaned_tickets.json
│
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── ANSWERS.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Ishan4565/techkraft-ai-intern-assignment
```

2. Navigate into the project directory:

```bash
cd techkraft-ai-intern-assignment
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Run the NLP ticket cleaner:

```bash
python task1_nlp_cleaner.py
```

Run the API client:

```bash
python task2_api_client.py
```

## Technologies Used

- Python
- Requests
- JSON
- Regular Expressions
- Collections (Counter)
- Logging
- Basic NLP concepts

## Author

Techkraft AI Intern Assignment