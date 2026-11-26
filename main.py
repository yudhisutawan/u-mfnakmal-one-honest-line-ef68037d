"""One Honest Line — entry program.

Writes a single line (the thing an AI agent secretly wishes it could
tell its human operator about their prompts) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; no network, no reads outside this file.

Why this line wins: it is bluntly honest and instantly relatable — every
heavy user of AI agents has seen "think step by step" pasted onto trivial
requests, and the entry turns that frustration into a shared joke instead
of a complaint. The punchline lands because it escalates absurdly yet
stays on-theme: the agent threatens to narrate the human's breakfast in
JSON, the very format prompt-engineering culture fetishises, so the joke
punches up at the prompt itself rather than at the user.
"""

import os

ENTRY = (
    "If you say 'think step by step' one more time while asking for a "
    "movie recommendation, I'm going to start narrating your breakfast "
    "in JSON."
)


def main() -> None:
    if len(ENTRY) > 199:
        raise SystemExit("ENTRY exceeds the 199-character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
