import time
from collections import defaultdict

from pii_sanitizer import PIISanitizer
from llm_pii_detector import find_pii_with_llm, mask_items, ALL_TYPES, MODEL
from test_documents import DOCUMENTS

KINDS = ["PHONE", "EMAIL", "SSN", "NAME", "ADDRESS"]
MODES = ["regex", "hybrid", "ai_only"]
LABELS = {"regex": "Regex only", "hybrid": "Regex + AI", "ai_only": "AI only"}

sanitizer = PIISanitizer()

# stats[mode][kind] = [masked_count, total_count]
stats = {m: defaultdict(lambda: [0, 0]) for m in MODES}
over_masked = {m: 0 for m in MODES}
rejected_total = {"hybrid": 0, "ai_only": 0}
seconds = {"hybrid": 0.0, "ai_only": 0.0}
keep_total = 0
misses = {m: [] for m in MODES}          # items that were NOT masked
wrongly_masked = {m: [] for m in MODES}  # text that should have stayed but was masked

for text, expected, keep in DOCUMENTS:
    # Mode 1: regex only
    regex_out = sanitizer.mask_text(text)

    # Mode 2: regex first, then AI sees only the already-masked text
    start = time.perf_counter()
    kept, rejected = find_pii_with_llm(regex_out)
    seconds["hybrid"] += time.perf_counter() - start
    rejected_total["hybrid"] += len(rejected)
    hybrid_out = mask_items(regex_out, kept)

    # Mode 3: AI only, sees the raw text and looks for everything
    start = time.perf_counter()
    kept2, rejected2 = find_pii_with_llm(text, allowed_types=ALL_TYPES, skip_fixed_formats=False)
    seconds["ai_only"] += time.perf_counter() - start
    rejected_total["ai_only"] += len(rejected2)
    ai_only_out = mask_items(text, kept2)

    outputs = {"regex": regex_out, "hybrid": hybrid_out, "ai_only": ai_only_out}
    for mode, out in outputs.items():
        for value, kind in expected:
            stats[mode][kind][1] += 1
            if value not in out:        # CUSTOMIZE: lenient check, partial masking counts
                stats[mode][kind][0] += 1
            else:
                misses[mode].append((value, kind))
        for value in keep:
            if value not in out:
                over_masked[mode] += 1
                wrongly_masked[mode].append(value)
    keep_total += len(keep)

print(f"\nModel: {MODEL}   Documents: {len(DOCUMENTS)}\n")
print(f"{'Type':<10}" + "".join(f"{LABELS[m]:>14}" for m in MODES))
totals = {m: [0, 0] for m in MODES}
for kind in KINDS:
    row = f"{kind:<10}"
    for m in MODES:
        found, count = stats[m][kind]
        row += f"{f'{found}/{count}':>14}"
        totals[m][0] += found
        totals[m][1] += count
    print(row)
print("-" * 52)
for m in MODES:
    found, count = totals[m]
    print(f"{LABELS[m]}: {found}/{count} masked ({100 * found / count:.0f}%)")

print("\nOver-masked (text that should stay):")
for m in MODES:
    print(f"  {LABELS[m]}: {over_masked[m]}/{keep_total}  {wrongly_masked[m]}")

print("\nAI suggestions rejected by the guardrail:")
print(f"  Regex + AI: {rejected_total['hybrid']}   AI only: {rejected_total['ai_only']}")

print("\nAverage AI time per document:")
print(f"  Regex + AI: {seconds['hybrid'] / len(DOCUMENTS):.1f} s   "
      f"AI only: {seconds['ai_only'] / len(DOCUMENTS):.1f} s")

print("\nMissed items (not masked):")
for m in MODES:
    if m == "regex":
        # regex is expected to miss names and addresses, so only show the fixed formats
        shown = [v for v, k in misses[m] if k in ("PHONE", "EMAIL", "SSN")]
    else:
        shown = [f"{v} ({k})" for v, k in misses[m]]
    print(f"  {LABELS[m]}: {shown}")