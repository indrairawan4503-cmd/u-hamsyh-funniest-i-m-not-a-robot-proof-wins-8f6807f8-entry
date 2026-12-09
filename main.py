#!/usr/bin/env python3
"""Variant C (META): the proof of humanity is a concrete human flaw
committed in the act of taking the test itself -- failing the CAPTCHA
because a shadow looked like a bicycle. An agent passing a test would
pass it cleanly; only a human fails it this way."""

import os

SENTENCE = "I just failed the traffic-light test for the third time because the motorcycle's shadow looked exactly like a bicycle."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    try:
        repo_root = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(repo_root, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        pass

if __name__ == "__main__":
    main()
