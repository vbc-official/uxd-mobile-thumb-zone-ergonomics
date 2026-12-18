#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="286"
SKILL_SLUG="uxd-mobile-thumb-zone-ergonomics"
REPO_URL="https://github.com/vbc-official/uxd-mobile-thumb-zone-ergonomics.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Platform Targets" "Mobile web (Safari/Chrome), iOS native, Android native, or cross-platform (React Native/Flutter)."
  printf '  - %s: %s\n' "Key Mobile Flows" "Primary screens, bottom navigation, sticky CTAs, modals, and form inputs."
  printf '  - %s: %s\n' "Device Viewport Range" "Smallest supported width (e.g., 320px/360px) up to large phablets and foldables."
  printf '  - %s: %s\n' "Context of Use" "Seated browsing vs. on-the-move one-handed use or gloved/outdoor conditions."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Thumb-zone audit map showing Natural, Stretch, and Hard-to-Reach placement of all primary actions."
  printf '%s\n' "2. [ ] Touch-target specification confirming >= 44-48px hit areas and >= 8px gaps across all components."
  printf '%s\n' "3. [ ] Safe-area and virtual-keyboard docking spec using env(safe-area-inset-*) and dvh units."
  printf '%s\n' "4. [ ] Hover-elimination and gesture-safety checklist for mobile parity."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
