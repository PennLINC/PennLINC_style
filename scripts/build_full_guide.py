"""Combine every guide page into one Markdown file for download.

Run from the repository root after editing any page:
    python3 scripts/build_full_guide.py
"""
import pathlib
import re

ORDER = [
    "general.md",
    "abstract.md",
    "introduction.md",
    "methods.md",
    "results.md",
    "discussion.md",
    "cover-letters.md",
    "coauthor-comments.md",
    "responding-to-reviews.md",
    "ai-policy.md",
]
OUT = pathlib.Path("downloads/PennLINC_Writing_Style_Guide.txt")

HEADER = """# PennLINC Writing Style Guide (full guide)

All pages of the PennLINC Writing Style Guide in one file, for reading offline or attaching to an AI tool as context.
Website: https://pennlinc.github.io/PennLINC_style/
License: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)

"""


def clean(text):
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)  # front matter
    text = re.sub(r"\n## Table of contents\n\{: \.no_toc \.text-delta \}\n\n1\. TOC\n\{:toc\}\n", "\n", text)
    text = re.sub(r"^\*\*Full guide download:\*\*.*\n", "", text, flags=re.M)  # link to this file
    text = re.sub(r"^\{:.*\}\s*$\n?", "", text, flags=re.M)  # kramdown attribute lines
    text = re.sub(r"\]\(\.\./([a-z-]+)/(#[a-z0-9-]+)?\)", r"](https://pennlinc.github.io/PennLINC_style/\1/\2)", text)
    text = re.sub(r"^(#+) ", r"#\1 ", text, flags=re.M)  # demote headings one level
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


parts = [clean(pathlib.Path(name).read_text()) for name in ORDER]
OUT.write_text(HEADER + "\n---\n\n".join(parts))
print(f"Wrote {OUT}")
