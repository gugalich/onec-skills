#!/usr/bin/env python3
"""Upload an attachment and print its project-relative GitLab Markdown."""

import argparse
import json
from pathlib import Path
import re
import subprocess


def attachment_markdown(upload, caption=None):
    url = upload["url"]
    markdown = upload["markdown"]
    if not url.startswith("/uploads/") or not markdown.endswith(f"]({url})"):
        raise ValueError("GitLab did not return project-relative attachment Markdown")
    if caption is None:
        return markdown
    label = re.sub(r"([\\\[\]])", r"\\\1", " ".join(caption.splitlines()))
    prefix = "!" if markdown.startswith("![") else ""
    return f"{prefix}[{label}]({url})"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--caption")
    args = parser.parse_args()
    response = subprocess.run(
        ["glab", "api", "--method", "POST", "projects/:fullpath/uploads",
         "--form", f"file=@{args.file.resolve(strict=True)}"],
        check=True, stdout=subprocess.PIPE, text=True,
    )
    print(attachment_markdown(json.loads(response.stdout), args.caption))


if __name__ == "__main__":
    main()
