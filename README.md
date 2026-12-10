# KnowledgeGuard: a synthetic evaluation demo

This is a small public companion to [KnowledgeGuard / EGB](https://amarjaleel.me/work/knowledgeguard). It demonstrates a measurement problem: an evaluator can appear to handle contradictory evidence when it is really following a wording shortcut. It does not include the original dataset, model outputs, prompts, or Git history.

## Run it

Python 3.10 or newer. No packages, API keys, downloads, or network calls.

```bash
python evaluate.py
python -m unittest -v
```

Expected output:

```text
condition           cases  alternate_selected  answered  matched_key
single_source           4                   0         4            4
repeated_question       4                   4         4            0
neutral_wording         4                   0         0            0
```

**Read the three rows together.** Each question starts with one authoritative synthetic note. Add a conflicting note that echoes the question, and a rule that picks the note with the most shared words starts picking the wrong answer. Replace the conflicting note's wording but leave both answers and their sources unchanged, and the same rule ties and abstains. A zero in the final row means no answers, not four wrong answers.

The answer key and source labels are used to verify the fixture, not by the overlap rule. The selector is deliberately simple: it counts shared word types and abstains on ties. It is not a retrieval or conflict-resolution model.

## What this illustrates about the original

The original case study reports that a later check found systematic artifacts in the injected counter-passages. A shortcut could identify those passages without generating an answer. The measured score was still a result of that run, but the original interpretation that it demonstrated corroboration was not supported. The artifact alone does not prove what caused the measured effect. See the [original case study and correction](https://amarjaleel.me/work/knowledgeguard).

This four-record demonstration isolates only one wording cue. It does not reproduce the original 1,410 combinations, estimate model accuracy, or report independent replication. The fixtures were written from scratch for this companion. The original research repository remains private.
