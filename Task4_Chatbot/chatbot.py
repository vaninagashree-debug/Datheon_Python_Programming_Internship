"""
chatbot.py - Rule-based interactive terminal assistant (Task 4)

Features: JSON dataset loading, input normalization, keyword/regex/fuzzy
matching, multi-intent answers, conversation state, fallback replies,
clean exit commands (bye / exit / quit), and error handling.
Usage: py chatbot.py [optional_path_to_faq.json]
"""

import difflib
import json
import re
import sys
from pathlib import Path

BOT_NAME = "Datheon Assistant"
DEFAULT_DATASET = "sample_faq.json"

# Built-in data, used when the JSON file is missing or broken
BUILTIN_DATA = {
    "greetings": ["hello", "hi", "hey", "good morning", "good afternoon"],
    "faqs": [
        {
            "question": "What are your hours of operation?",
            "answer": "We operate Monday through Friday from 9:00 AM to 6:00 PM IST.",
        },
        {
            "question": "How do I submit my internship project?",
            "answer": "You can submit your public GitHub repository link through your Student Workspace.",
        },
        {
            "question": "When will I receive my certificate?",
            "answer": "Certificates are reviewed and issued within 3-5 business days after your code review.",
        },
    ],
}

EXIT_PATTERN = re.compile(r"^\s*(bye|exit|quit|goodbye|see you)\s*[.!]*\s*$", re.I)
THANKS_PATTERN = re.compile(r"\b(thanks|thank you|thx|cheers)\b", re.I)
HELP_PATTERN = re.compile(r"\b(help|what can you do|options|menu)\b", re.I)
IDENTITY_PATTERN = re.compile(r"\b(who are you|your name|are you a (bot|human))\b", re.I)

STOPWORDS = {
    "a", "an", "the", "is", "are", "am", "do", "does", "did", "i", "my", "me",
    "you", "your", "we", "our", "to", "of", "for", "in", "on", "at", "it",
    "can", "could", "would", "will", "shall", "how", "what", "when", "where",
    "which", "who", "please", "tell", "about", "get", "and", "or", "with",
    "be", "have", "has", "any", "there", "this", "that", "from", "after",
}

SYNONYMS = {
    "timing": "hours", "timings": "hours", "time": "hours", "open": "hours",
    "opening": "hours", "schedule": "hours", "operation": "hours",
    "upload": "submit", "send": "submit", "turn": "submit", "submission": "submit",
    "certification": "certificate", "cert": "certificate",
    "receive": "certificate", "repo": "project",
    "repository": "project", "github": "project",
}

MATCH_THRESHOLD = 0.34


def load_dataset(path):
    """Load the JSON dataset; fall back to built-in data on any problem."""
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if not isinstance(data, dict):
            raise ValueError("top-level JSON must be an object")
        greetings = [str(g).lower() for g in data.get("greetings", [])]
        faqs = [
            {"question": str(f["question"]), "answer": str(f["answer"])}
            for f in data.get("faqs", [])
            if isinstance(f, dict) and "question" in f and "answer" in f
        ]
        return {
            "greetings": greetings or BUILTIN_DATA["greetings"],
            "faqs": faqs or BUILTIN_DATA["faqs"],
        }
    except FileNotFoundError:
        print(f"[info] '{path}' not found. Using built-in FAQ data.")
    except (json.JSONDecodeError, ValueError, KeyError) as exc:
        print(f"[warning] Could not parse '{path}': {exc}. Using built-in FAQ data.")
    except OSError as exc:
        print(f"[warning] Could not read '{path}': {exc}. Using built-in FAQ data.")
    return {
        "greetings": list(BUILTIN_DATA["greetings"]),
        "faqs": [dict(f) for f in BUILTIN_DATA["faqs"]],
    }


def normalize(text):
    """Lowercase, strip, remove punctuation (keep ? , ;), collapse spaces."""
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s?,;]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def stem(word):
    """Very light stemming plus synonym mapping."""
    word = SYNONYMS.get(word, word)
    for suffix in ("ing", "ed", "es", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 4:
            word = word[: -len(suffix)]
            break
    return SYNONYMS.get(word, word)


def keywords(text):
    """Extract meaningful keywords using regex tokenization."""
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return {stem(t) for t in tokens if t not in STOPWORDS and len(t) > 1}


def split_intents(text):
    """Split one message into several sub-queries (multi-intent)."""
    parts = re.split(r"[?;,]|\band\b|\balso\b|\bplus\b|\bthen\b", text)
    return [p.strip() for p in parts if p and p.strip()]


class Chatbot:
    def __init__(self, dataset):
        self.greetings = dataset["greetings"]
        self.faqs = dataset["faqs"]
        for faq in self.faqs:
            faq["keywords"] = keywords(faq["question"])
            faq["norm"] = normalize(faq["question"])
        self.state = "START"  # START -> GREETED -> ASSISTING -> ENDED
        self.fallback_count = 0

    def is_greeting(self, text):
        for g in self.greetings:
            if re.fullmatch(rf"{re.escape(g)}( there| bot| assistant)?", text):
                return True
        words = text.split()
        first_words = {g.split()[0] for g in self.greetings}
        return bool(words) and len(words) <= 2 and words[0] in first_words

    def best_faq(self, segment):
        """Return (best_faq, confidence_score)."""
        seg_kw = keywords(segment)
        best, best_score = None, 0.0
        for faq in self.faqs:
            faq_kw = faq["keywords"]
            overlap = len(seg_kw & faq_kw)
            score = 0.0
            if overlap and faq_kw and seg_kw:
                recall = overlap / len(faq_kw)
                precision = overlap / len(seg_kw)
                score = 0.6 * recall + 0.4 * precision
            fuzzy = difflib.SequenceMatcher(None, segment, faq["norm"]).ratio()
            score = max(score, fuzzy * 0.9)
            if score > best_score:
                best, best_score = faq, score
        return best, best_score

    def single_intent(self, segment):
        if self.is_greeting(segment):
            if self.state == "START":
                self.state = "GREETED"
            return "Hello! How can I help you today?"
        if THANKS_PATTERN.search(segment):
            return "You're welcome! Anything else I can help with?"
        if IDENTITY_PATTERN.search(segment):
            return f"I'm {BOT_NAME}, a rule-based assistant that answers common questions."
        if HELP_PATTERN.search(segment):
            topics = "; ".join(f["question"] for f in self.faqs)
            return f"You can ask me things like: {topics} (type 'bye' to exit)"
        faq, score = self.best_faq(segment)
        if faq and score >= MATCH_THRESHOLD:
            return faq["answer"]
        return None

    def fallback(self):
        if self.fallback_count >= 2:
            return ("I'm still having trouble understanding. Type 'help' to see "
                    "example questions, or 'bye' to exit.")
        return "Sorry, I didn't understand that. Could you rephrase your question?"

    def respond(self, raw):
        text = normalize(raw)
        if not text:
            return "Please type a question, or say 'help' to see what I can do."

        if EXIT_PATTERN.match(text):
            self.state = "ENDED"
            return "Goodbye! Have a great day."

        answers = []
        for segment in split_intents(text):
            reply = self.single_intent(segment)
            if reply and reply not in answers:
                answers.append(reply)

        if not answers:
            self.fallback_count += 1
            return self.fallback()

        self.fallback_count = 0
        if self.state in ("START", "GREETED"):
            only_greeting = answers == ["Hello! How can I help you today?"]
            self.state = "GREETED" if only_greeting else "ASSISTING"

        if len(answers) > 1:
            return "\n".join(f"- {a}" for a in answers)
        return answers[0]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).with_name(DEFAULT_DATASET))
    bot = Chatbot(load_dataset(path))

    print(f"{BOT_NAME}: Hi! Ask me a question (type 'bye', 'exit' or 'quit' to leave).")
    while bot.state != "ENDED":
        try:
            user = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print(f"\n{BOT_NAME}: Goodbye!")
            break
        print(f"{BOT_NAME}: {bot.respond(user)}")


if __name__ == "__main__":
    main()