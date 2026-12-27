"""Render a Traceify walkthrough as one offline HTML file."""

import argparse
import json
import re
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "walkthrough.html"
SECTION_GROUPS = ("flow", "changes", "decisions")


def require_text(item, key):
    value = item.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be a nonempty string")
    return value


def validate(document):
    if not isinstance(document, dict):
        raise ValueError("walkthrough must be a JSON object")
    for key in ("title", "summary", "scenario"):
        require_text(document, key)

    if "review" in document:
        review = document["review"]
        fields = {"scope", "rationale", "cost", "alternative", "evidence"}
        if not isinstance(review, dict) or not review or not set(review) <= fields:
            raise ValueError("review must contain supported review fields")
        for key in review:
            require_text(review, key)

    sections = {}
    for group in SECTION_GROUPS:
        entries = document.get(group, [])
        if not isinstance(entries, list) or (group == "flow" and not entries):
            raise ValueError(f"{group} must be a list, with at least one flow step")
        for entry in entries:
            if not isinstance(entry, dict):
                raise ValueError(f"{group} entries must be objects")
            section_id = require_text(entry, "id")
            if not re.fullmatch(r"[a-z][a-z0-9-]*", section_id) or section_id in sections:
                raise ValueError(f"invalid or duplicate section ID: {section_id}")
            sections[section_id] = entry
            for key in ("title", "summary"):
                require_text(entry, key)
            for key in ("actor", "caption", "detail", "before", "after", "rationale", "tradeoff", "code"):
                if key in entry:
                    require_text(entry, key)
            for key in ("sources", "related"):
                values = entry.get(key, [])
                if not isinstance(values, list) or any(
                    not isinstance(value, str) or not value.strip() for value in values
                ):
                    raise ValueError(f"{section_id}.{key} must be a list of nonempty strings")

    for section_id, entry in sections.items():
        for target in entry.get("related", []):
            if target not in sections or target == section_id:
                raise ValueError(f"{section_id} has an invalid related section: {target}")

    if document.get("level", "architecture") not in ("foundations", "architecture", "changes"):
        raise ValueError("level must be foundations, architecture or changes")
    diagrams = document.get("diagrams")
    if "diagrams" not in document:
        return
    if not isinstance(diagrams, list) or not diagrams:
        raise ValueError("diagrams must be a nonempty list")
    covered = set()
    for diagram in diagrams:
        if not isinstance(diagram, dict):
            raise ValueError("each diagram must be an object")
        require_text(diagram, "title")
        paths = diagram.get("paths")
        if not isinstance(paths, list) or not paths:
            raise ValueError("each diagram needs paths")
        if not isinstance(diagram.get("compare", False), bool) or (
            diagram.get("compare") and len(paths) != 2
        ):
            raise ValueError("compare requires two paths")
        for path in paths:
            if not isinstance(path, dict):
                raise ValueError("each path must be an object")
            require_text(path, "label")
            require_text(path, "outcome")
            steps = path.get("steps")
            if not isinstance(steps, list) or not steps or any(
                not isinstance(step, str) or step not in sections for step in steps
            ) or len(set(steps)) != len(steps):
                raise ValueError("path steps must be unique existing section IDs")
            if diagram.get("compare") and path is paths[1] and set(steps).intersection(paths[0]["steps"]):
                raise ValueError("use distinct IDs for before and after steps")
            covered.update(steps)
    if any(step["id"] not in covered for step in document["flow"]):
        raise ValueError("every flow step must appear in a diagram")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.output.suffix.lower() != ".html":
            raise ValueError("output must have an .html extension")
        if args.output.resolve() == args.input.resolve():
            raise ValueError("input and output must be different files")
        document = json.loads(args.input.read_text(encoding="utf-8"))
        validate(document)
        # Keep arbitrary source text from closing the JSON script element.
        payload = json.dumps(document, ensure_ascii=True).replace("<", r"\u003c")
        html = TEMPLATE.read_text(encoding="utf-8").replace("__TRACEIFY_DATA__", payload, 1)
        args.output.write_text(html, encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.exit(1, f"traceify: {error}\n")


if __name__ == "__main__":
    main()
