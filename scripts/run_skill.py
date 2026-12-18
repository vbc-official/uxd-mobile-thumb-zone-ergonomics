#!/usr/bin/env python3
"""Python runner and input validator for uxd-mobile-thumb-zone-ergonomics."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "286",
  "slug": "uxd-mobile-thumb-zone-ergonomics",
  "title": "Touch Target Sizing, Safe Areas, and One-Handed Mobile Ergonomics",
  "description": "Designs comfortable, accurate mobile interfaces grounded in thumb-zone reachability, minimum touch target dimensions, gesture conflict avoidance, and hardware safe-area insets.",
  "category": "UI/UX & Design Systems",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Platform Targets",
      "detail": "Mobile web (Safari/Chrome), iOS native, Android native, or cross-platform (React Native/Flutter)."
    },
    {
      "field": "Key Mobile Flows",
      "detail": "Primary screens, bottom navigation, sticky CTAs, modals, and form inputs."
    },
    {
      "field": "Device Viewport Range",
      "detail": "Smallest supported width (e.g., 320px/360px) up to large phablets and foldables."
    },
    {
      "field": "Context of Use",
      "detail": "Seated browsing vs. on-the-move one-handed use or gloved/outdoor conditions."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Map Actions to Thumb Reachability Zones",
      "actions": [
        "Audit every interactive element on key screens and classify its zone: Natural (bottom-center/arc), Stretch (mid-upper), or Hard-to-Reach (top corners).",
        "Move primary CTAs, tab bars, and search triggers into the Natural zone (e.g., bottom sheets, sticky bottom bar)."
      ]
    },
    {
      "stepTitle": "Enforce Touch Target & Spacing Minimums",
      "actions": [
        "Verify all buttons, icon links, checkboxes, and close icons have >= 44x44px (48x48px recommended) hit areas, expanding hit slop via padding if the visual icon is 20-24px.",
        "Ensure >= 8px dead space between adjacent tappable controls to prevent accidental taps."
      ]
    },
    {
      "stepTitle": "Configure Safe Areas & Keyboard Behavior",
      "actions": [
        "Apply CSS env(safe-area-inset-top/bottom/left/right) and viewport-fit=cover for notched and gesture-bar devices.",
        "Ensure sticky bottom CTAs and chat inputs dock cleanly above the on-screen keyboard without obscuring the active input."
      ]
    },
    {
      "stepTitle": "Eliminate Gesture Conflicts & Hover Dependencies",
      "actions": [
        "Avoid horizontal swipe carousels that conflict with OS edge-back gestures; provide visible tap controls alongside swipes.",
        "Replace hover-only tooltips, dropdowns, and row actions with explicit tap/long-press patterns."
      ]
    },
    {
      "stepTitle": "Test on Physical Devices One-Handed",
      "actions": [
        "Test core flows using one thumb on both small (360-375px) and large (430px) screens.",
        "Verify zero clipped bottom controls, zero hidden inputs under the keyboard, and zero accidental destructive taps."
      ]
    }
  ],
  "rules": [
    "Touch Target Floor: >= 44x44px (Apple HIG) / >= 48x48px (Material Design) / >= 24x24px minimum CSS px with 24px spacing (WCAG 2.2 Target Size AA).",
    "Inter-Target Gap: >= 8px between adjacent interactive hit boxes.",
    "Safe Area CSS: padding-bottom: max(16px, env(safe-area-inset-bottom)); use 100dvh instead of 100vh for mobile browser chrome."
  ],
  "pitfalls": [
    "Using 100vh on mobile web, causing the bottom CTA to hide behind Safari/Chrome's address bar.",
    "Placing 'Save' or 'Next' buttons exclusively in the top-right header on tall mobile screens.",
    "Putting tiny 16x16px 'X' close icons in modals without an expanded 44x44px tap area."
  ],
  "checklist": [
    "Thumb-zone audit map showing Natural, Stretch, and Hard-to-Reach placement of all primary actions.",
    "Touch-target specification confirming >= 44-48px hit areas and >= 8px gaps across all components.",
    "Safe-area and virtual-keyboard docking spec using env(safe-area-inset-*) and dvh units.",
    "Hover-elimination and gesture-safety checklist for mobile parity."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
