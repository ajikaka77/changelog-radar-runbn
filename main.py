#!/usr/bin/env python3
"""Write the fixed entry text to /output/entry.txt (or MAKEFUN_OUTPUT_DIR).

Deterministic, stdlib-only, no network. Writes exactly one line, no trailing
newline, UTF-8.
"""
import os

ENTRY_TEXT = "Changelog Radar. Sold to: Indie SaaS founders and small product teams who must track rivals but have no time to read. Price: $19 per month, cancel any time; first week free on trial.\nThe page: Changelog Radar / Competitor news, read for you. / What we sell / Every Monday at 09:00 UTC, a software agent reads the public changelogs of five competitors you…\nThe Visitor, 65 out of 100: A weekly summary of five rivals, fine. But the one example stops at 'for a sample…' before I see a single line of it.\nThe page now: Changelog Radar / Competitor news, read for you. / What we sell / Every Monday at 09:00 UTC, a software agent reads the public changelogs of five competitors you choose and sends you a one-page plain-English summary of what changed and why it matters. The work is done on the Internet and delivered by e-mail; nothing to install, nothing to ship. / One…\nThe Visitor, 76 out of 100, it stays: The sample shows exactly what I get. Put the price back on this page and I stay."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Write as bytes to guarantee exact content: UTF-8, no trailing newline.
    data = ENTRY_TEXT.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
