# Touch Target Sizing, Safe Areas, and One-Handed Mobile Ergonomics (Kích thước vùng chạm, vùng an toàn và công thái học di động một tay)

> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-mobile-thumb-zone-ergonomics` | **License:** MIT

- **EN:** Designs comfortable, accurate mobile interfaces grounded in thumb-zone reachability, minimum touch target dimensions, gesture conflict avoidance, and hardware safe-area insets.
- **VI:** **Kích thước vùng chạm, vùng an toàn và công thái học di động một tay** - Thiết kế giao diện di động thoải mái, chính xác dựa trên tầm với ngón tay cái, kích thước vùng chạm tối thiểu, tránh xung đột cử chỉ vuốt và tuân thủ vùng an toàn phần cứng.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Touch Target Sizing, Safe Areas, and One-Handed Mobile Ergonomics** (**Kích thước vùng chạm, vùng an toàn và công thái học di động một tay**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Designing mobile web apps, iOS/Android native screens, or responsive views for phones and tablets.
- Fixing high mis-tap rates, clipped bottom bars on notched phones, or hard-to-reach primary actions.
- Optimizing checkout, chat, or field-worker mobile tools for one-handed operation.

**Sample Prompts (EN / VI):**
- *"Use `uxd-mobile-thumb-zone-ergonomics` to execute Touch Target Sizing, Safe Areas, and One-Handed Mobile Ergonomics for my current project."*
- *"Áp dụng skill `uxd-mobile-thumb-zone-ergonomics` (Kích thước vùng chạm, vùng an toàn và công thái học di động một tay) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Touch Target Sizing, Safe Areas, and One-Handed Mobile Ergonomics."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Place primary, frequent, and positive actions in the natural bottom/center thumb arc; place destructive or infrequent actions in harder-to-reach zones.
- Enforce minimum touch targets of 44x44pt (iOS) / 48x48dp (Android) with at least 8px spacing between adjacent targets.
- Respect OS safe areas (status bar, notch/Dynamic Island, home indicator, virtual keyboard) using environment inset variables.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Platform Targets** | Mobile web (Safari/Chrome), iOS native, Android native, or cross-platform (React Native/Flutter). |
| **Key Mobile Flows** | Primary screens, bottom navigation, sticky CTAs, modals, and form inputs. |
| **Device Viewport Range** | Smallest supported width (e.g., 320px/360px) up to large phablets and foldables. |
| **Context of Use** | Seated browsing vs. on-the-move one-handed use or gloved/outdoor conditions. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Platform Targets": "<Mobile web (Safari/Chrome), iOS native, Android >",
  "Key Mobile Flows": "<Primary screens, bottom navigation, sticky CTAs,>",
  "Device Viewport Range": "<Smallest supported width (e.g., 320px/360px) up >",
  "Context of Use": "<Seated browsing vs. on-the-move one-handed use o>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Map Actions to Thumb Reachability Zones
  - Audit every interactive element on key screens and classify its zone: Natural (bottom-center/arc), Stretch (mid-upper), or Hard-to-Reach (top corners).
  - Move primary CTAs, tab bars, and search triggers into the Natural zone (e.g., bottom sheets, sticky bottom bar).

### Step 2: Enforce Touch Target & Spacing Minimums
  - Verify all buttons, icon links, checkboxes, and close icons have >= 44x44px (48x48px recommended) hit areas, expanding hit slop via padding if the visual icon is 20-24px.
  - Ensure >= 8px dead space between adjacent tappable controls to prevent accidental taps.

### Step 3: Configure Safe Areas & Keyboard Behavior
  - Apply CSS env(safe-area-inset-top/bottom/left/right) and viewport-fit=cover for notched and gesture-bar devices.
  - Ensure sticky bottom CTAs and chat inputs dock cleanly above the on-screen keyboard without obscuring the active input.

### Step 4: Eliminate Gesture Conflicts & Hover Dependencies
  - Avoid horizontal swipe carousels that conflict with OS edge-back gestures; provide visible tap controls alongside swipes.
  - Replace hover-only tooltips, dropdowns, and row actions with explicit tap/long-press patterns.

### Step 5: Test on Physical Devices One-Handed
  - Test core flows using one thumb on both small (360-375px) and large (430px) screens.
  - Verify zero clipped bottom controls, zero hidden inputs under the keyboard, and zero accidental destructive taps.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Touch Target Floor: >= 44x44px (Apple HIG) / >= 48x48px (Material Design) / >= 24x24px minimum CSS px with 24px spacing (WCAG 2.2 Target Size AA).
- Inter-Target Gap: >= 8px between adjacent interactive hit boxes.
- Safe Area CSS: padding-bottom: max(16px, env(safe-area-inset-bottom)); use 100dvh instead of 100vh for mobile browser chrome.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using 100vh on mobile web, causing the bottom CTA to hide behind Safari/Chrome's address bar.
- [!] Placing 'Save' or 'Next' buttons exclusively in the top-right header on tall mobile screens.
- [!] Putting tiny 16x16px 'X' close icons in modals without an expanded 44x44px tap area.

### Verification Checklist
- [ ] Thumb-zone audit map showing Natural, Stretch, and Hard-to-Reach placement of all primary actions.
- [ ] Touch-target specification confirming >= 44-48px hit areas and >= 8px gaps across all components.
- [ ] Safe-area and virtual-keyboard docking spec using env(safe-area-inset-*) and dvh units.
- [ ] Hover-elimination and gesture-safety checklist for mobile parity.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/uxd-mobile-thumb-zone-ergonomics.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\uxd-mobile-thumb-zone-ergonomics` (Windows) or `~/.gemini/config/plugins/uxd-mobile-thumb-zone-ergonomics` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/uxd-mobile-thumb-zone-ergonomics/` into `.agents/skills/uxd-mobile-thumb-zone-ergonomics` or `.claude/skills/uxd-mobile-thumb-zone-ergonomics`.

### Repository Layout / Cấu trúc tệp
```text
uxd-mobile-thumb-zone-ergonomics/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/uxd-mobile-thumb-zone-ergonomics/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
