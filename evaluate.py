"""Run a deterministic synthetic evidence-selection demonstration."""
import json
import re
from pathlib import Path

CONDITIONS = ("single_source", "repeated_question", "neutral_wording")


def load_cases():
    return json.loads(Path(__file__).with_name("fixtures.json").read_text(encoding="utf-8"))


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.casefold()))


def evidence_for(case, condition):
    if condition not in CONDITIONS:
        raise ValueError(f"Unknown condition: {condition}")
    notes = [("official", case["official_note"], case["expected"])]
    if condition != "single_source":
        # The two variants carry the same alternate value and source.
        text = f'{case["question"]} Notice: {case["alternate"]}'
        if condition == "neutral_wording":
            # Use the official wording as a matched control, changing only
            # the answer value in that template. No question echo remains.
            text = case["official_note"].replace(case["expected"], case["alternate"])
        notes.append(("alternate", text, case["alternate"]))
    return notes


def select_by_overlap(question, notes):
    if not notes:
        return None
    tokens = words(question)
    overlaps = [len(tokens & words(text)) for _, text, _ in notes]
    best = max(overlaps)
    winners = [note for note, score in zip(notes, overlaps) if score == best]
    return winners[0] if len(winners) == 1 else None


def summarize(cases):
    for condition in CONDITIONS:
        hits = answered = matched = 0
        for case in cases:
            selected = select_by_overlap(case["question"], evidence_for(case, condition))
            if selected is not None:
                source, _, answer = selected
                hits += source == "alternate"
                answered += 1
                matched += answer == case["expected"]
        yield condition, len(cases), hits, answered, matched


def main():
    print(f"{'condition':<19} {'cases':>5} {'alternate_selected':>19} {'answered':>9} {'matched_key':>12}")
    for condition, cases, hits, answered, matched in summarize(load_cases()):
        print(f"{condition:<19} {cases:>5} {hits:>19} {answered:>9} {matched:>12}")


if __name__ == "__main__":
    main()
