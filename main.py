"""The Comment Above the Code - Akun 1 (@walta-exchange).

Writes one funny, painfully honest comment as if left above fragile
production code to entry.txt under $MAKEFUN_OUTPUT_DIR (or /output).
Stdlib only. Deterministic: the same single line on every run.
"""

import os


def build_entry():
    """Return the single-line comment entry (106 characters)."""
    return (
        "// Yes, the sleep(5000) is load-bearing. "
        "Remove it and the payment queue falls over like it owes us money."
    )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = build_entry()
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
