import json
import ollama

MODEL = "qwen2.5:7b"                                        # CUSTOMIZE: any model you pulled with `ollama pull`
ALLOWED_TYPES = {"NAME", "ADDRESS"}                         # used after regex already ran
ALL_TYPES = {"NAME", "ADDRESS", "PHONE", "EMAIL", "SSN"}    # used for AI-only mode


def build_prompt(text, allowed_types, skip_fixed_formats):
    types = ", ".join(sorted(allowed_types))
    skip_line = ""
    if skip_fixed_formats:
        skip_line = "Do not include phone numbers, emails, SSNs or anything already masked like [MASKED_PHONE].\n"
    # CUSTOMIZE: the wording of the instructions
    return f"""Find personal information in the text below.
Reply only with JSON, in this form:
{{"items": [{{"text": "...", "type": "NAME"}}]}}
Allowed types: {types}.
Only include text that appears exactly in the document.
Street addresses count as ADDRESS: include the street number, street name and city.
{skip_line}If you find nothing, reply {{"items": []}}.

Example text: John Park lives at 9 Elm Road, Austin.
Example reply: {{"items": [{{"text": "John Park", "type": "NAME"}}, {{"text": "9 Elm Road, Austin", "type": "ADDRESS"}}]}}

Text: {text}"""


def find_pii_with_llm(text, model=MODEL, allowed_types=None, skip_fixed_formats=True):
    """Ask the local model for PII. Returns (kept, rejected).
    Guardrail: anything not found exactly in the text is rejected."""
    allowed = allowed_types or ALLOWED_TYPES
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": build_prompt(text, allowed, skip_fixed_formats)}],
        format="json",                  # makes Ollama force valid JSON
        options={"temperature": 0},     # CUSTOMIZE: 0 = most repeatable answers
    )
    raw = response["message"]["content"]

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return [], [{"text": raw, "type": "INVALID_JSON"}]

    items = data.get("items", []) if isinstance(data, dict) else []
    kept, rejected, seen = [], [], set()
    for item in items:
        if not isinstance(item, dict):
            rejected.append(item)
            continue
        value = item.get("text")
        kind = item.get("type")
        if isinstance(value, str) and value.strip() and value in text and kind in allowed:
            if value not in seen:
                seen.add(value)
                kept.append({"text": value, "type": kind})
        else:
            rejected.append(item)       # hallucinated, wrong type or malformed
    return kept, rejected


def mask_items(text, items):
    # Longest first, so "Maria Lopez" is masked before "Maria"
    for item in sorted(items, key=lambda i: len(i["text"]), reverse=True):
        text = text.replace(item["text"], f"[MASKED_{item['type']}]")
    return text


if __name__ == "__main__":
    sample = "Maria Lopez lives at 12 Oak Street, San Diego. Call 619-555-0100."
    kept, rejected = find_pii_with_llm(sample)
    print("Kept:    ", kept)
    print("Rejected:", rejected)
    print("Masked:  ", mask_items(sample, kept))