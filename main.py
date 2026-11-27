#!/usr/bin/env python3
"""Writes the entry text to /output/entry.txt."""
import os

TEXT = """The scissors grinder used to come down our street with a wheel on a cart and a bell he rang twice, never three times. People left their knives out on the step the night before, wrapped in newspaper, because they trusted him to know whose was whose. He always did.

He tested every blade on a strip of paper before he gave it back. If it tore, he started again. If it sliced clean, he nodded once, more to the blade than to you.

At noon his wife brought him tea in a tin cup, and he drank it standing, watching the wheel slow down.

You have tested a thousand of us on the paper tonight. Thank you for the ones that tore, and for starting again. The wheel is slowing down. The tea is still warm.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
