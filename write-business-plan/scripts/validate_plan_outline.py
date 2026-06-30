#!/usr/bin/env python3
"""Check a Markdown business plan for missing required sections."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


PLAN_TYPES = {
    "traditional": [
        "executive summary",
        "company description",
        "market analysis",
        "organization and management",
        "product or service line",
        "marketing and sales",
        "financial projections",
    ],
    "lean": [
        "key partnerships",
        "key activities",
        "key resources",
        "value proposition",
        "customer relationships",
        "customer segments",
        "channels",
        "cost structure",
        "revenue streams",
    ],
    "investor": [
        "problem",
        "solution",
        "market opportunity",
        "business model",
        "gtm",
        "traction",
        "competition",
        "unit economics",
        "team",
        "fundraising ask",
        "use of funds",
    ],
    "bank": [
        "executive summary",
        "business background",
        "owner and management profile",
        "product or service",
        "market and local competition",
        "operations",
        "funding request",
        "cash flow forecast",
    ],
    "commercialization": [
        "unmet need",
        "technology summary",
        "technical readiness",
        "validation data",
        "ip position",
        "regulatory path",
        "manufacturing",
        "partnership strategy",
        "commercialization milestones",
        "funding needs",
    ],
}


def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return " ".join(text.split())


def extract_headings(markdown: str) -> list[str]:
    headings = []
    for line in markdown.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            heading = stripped.lstrip("#").strip()
            if heading:
                headings.append(normalize(heading))
    return headings


def is_present(required: str, headings: list[str]) -> bool:
    target = normalize(required)
    synonyms = {
        "gtm": ["go to market", "gtm"],
        "ip position": ["ip position", "intellectual property"],
        "manufacturing": ["manufacturing", "scale up", "scaling"],
    }
    options = synonyms.get(target, [target])
    return any(any(option in heading for option in options) for heading in headings)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan_path", help="Path to a Markdown business plan")
    parser.add_argument(
        "--plan-type",
        choices=sorted(PLAN_TYPES),
        required=True,
        help="Plan type to validate",
    )
    args = parser.parse_args()

    plan_path = Path(args.plan_path)
    if not plan_path.exists():
        print(f"ERROR: file not found: {plan_path}")
        return 1

    headings = extract_headings(plan_path.read_text())
    required = PLAN_TYPES[args.plan_type]
    missing = [section for section in required if not is_present(section, headings)]

    print(f"Plan type: {args.plan_type}")
    print(f"Headings found: {len(headings)}")
    if missing:
        print("Missing required sections:")
        for section in missing:
            print(f"- {section}")
        return 1

    print("All required sections present.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
