
import re
import json
from collections import Counter
from pathlib import Path


# Common English stop words
STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my",
    "to", "from", "or", "can", "how", "what",
    "after", "a", "an", "in", "of", "for",
    "it", "with", "are", "was", "be", "this"
}


def clean_tickets(tickets):
    cleaned_tickets = []
    seen_ids = set()

    for ticket in tickets:
        # Remove duplicate tickets
        ticket_id = ticket["ticket_id"]

        if ticket_id in seen_ids:
            continue

        seen_ids.add(ticket_id)

        # Remove invalid queries
        query = ticket.get("query")

        if query is None or not isinstance(query, str) or not query.strip():
            continue

        # Remove HTML tags and extra whitespace
        query = re.sub(r"<[^>]+>", "", query)
        query = query.strip()

        # Create a cleaned copy
        cleaned_ticket = ticket.copy()
        cleaned_ticket["query"] = query

        cleaned_tickets.append(cleaned_ticket)

    return cleaned_tickets


def preprocess_text(text):
    # Convert to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    # Tokenize text
    words = text.split()

    # Remove stop words
    filtered_words = [
        word for word in words if word not in STOP_WORDS
    ]

    return filtered_words


def analyze_tickets(cleaned_tickets):
    category_counts = Counter()
    keyword_counts = Counter()
    tokenized_tickets = []

    for ticket in cleaned_tickets:
        # Count tickets by category
        category_counts[ticket["category"]] += 1

        # Preprocess ticket query
        tokens = preprocess_text(ticket["query"])

        # Count keyword frequency
        keyword_counts.update(tokens)

        # Add tokens to ticket
        tokenized_ticket = ticket.copy()
        tokenized_ticket["tokens"] = tokens
        tokenized_tickets.append(tokenized_ticket)

    # Display category statistics
    print("\nTickets per category:")
    print(dict(category_counts))

    # Display top 5 keywords
    print("\nTop 5 keywords:")
    print(keyword_counts.most_common(5))

    # Save processed data
    output_path = Path("data/cleaned_tickets.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(tokenized_tickets, file, indent=4)

    print("\nCleaned data saved successfully!")


if __name__ == "__main__":
    # Load original ticket data
    input_path = Path("data/support_tickets.json")

    with input_path.open("r", encoding="utf-8") as file:
        tickets = json.load(file)

    # Clean tickets
    cleaned_tickets = clean_tickets(tickets)

    print("Total valid tickets:", len(cleaned_tickets))

    # Analyze and save results
    analyze_tickets(cleaned_tickets)

    # Test NLP preprocessing
    sample = "How do I reset my VPN password??"
    tokens = preprocess_text(sample)

    print("\nTesting NLP preprocessing:")
    print("Original:", sample)
    print("Processed:", tokens)
