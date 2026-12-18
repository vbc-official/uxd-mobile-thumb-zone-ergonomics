import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
