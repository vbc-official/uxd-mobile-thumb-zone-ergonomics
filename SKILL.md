---
name: uxd-mobile-thumb-zone-ergonomics
description: >-
  Use when: Designing mobile web apps, iOS/Android native screens, or responsive views for phones and tablets. Designs comfortable, accurate mobile interfaces grounded in thumb-zone reachability, minimum touch target dimensions, gesture conflict avoidance, and hardware safe-area insets. Produces: Thumb-zone audit map showing Natural, Stretch, and Hard-to-Reach placement of all primary actions. | Kích hoạt khi cần: Kích thước vùng chạm, vùng an toàn và công thái học di động một tay - Thiết kế giao diện di động thoải mái, chính xác dựa trên tầm với ngón tay cái, kích thước vùng chạm tối thiểu, tránh xung đột cử chỉ vuốt và tuân thủ vùng an toàn phần cứng..
---

# Touch Target Sizing, Safe Areas, and One-Handed Mobile Ergonomics (Kích thước vùng chạm, vùng an toàn và công thái học di động một tay)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-mobile-thumb-zone-ergonomics`
> **VI Summary:** Thiết kế giao diện di động thoải mái, chính xác dựa trên tầm với ngón tay cái, kích thước vùng chạm tối thiểu, tránh xung đột cử chỉ vuốt và tuân thủ vùng an toàn phần cứng.

## 1. When to Use / Khi nào kích hoạt
- Designing mobile web apps, iOS/Android native screens, or responsive views for phones and tablets.
- Fixing high mis-tap rates, clipped bottom bars on notched phones, or hard-to-reach primary actions.
- Optimizing checkout, chat, or field-worker mobile tools for one-handed operation.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Place primary, frequent, and positive actions in the natural bottom/center thumb arc; place destructive or infrequent actions in harder-to-reach zones.
- Enforce minimum touch targets of 44x44pt (iOS) / 48x48dp (Android) with at least 8px spacing between adjacent targets.
- Respect OS safe areas (status bar, notch/Dynamic Island, home indicator, virtual keyboard) using environment inset variables.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Platform Targets** | Mobile web (Safari/Chrome), iOS native, Android native, or cross-platform (React Native/Flutter). |
| **Key Mobile Flows** | Primary screens, bottom navigation, sticky CTAs, modals, and form inputs. |
| **Device Viewport Range** | Smallest supported width (e.g., 320px/360px) up to large phablets and foldables. |
| **Context of Use** | Seated browsing vs. on-the-move one-handed use or gloved/outdoor conditions. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Touch Target Floor: >= 44x44px (Apple HIG) / >= 48x48px (Material Design) / >= 24x24px minimum CSS px with 24px spacing (WCAG 2.2 Target Size AA).
- Inter-Target Gap: >= 8px between adjacent interactive hit boxes.
- Safe Area CSS: padding-bottom: max(16px, env(safe-area-inset-bottom)); use 100dvh instead of 100vh for mobile browser chrome.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Using 100vh on mobile web, causing the bottom CTA to hide behind Safari/Chrome's address bar.
- [!] Placing 'Save' or 'Next' buttons exclusively in the top-right header on tall mobile screens.
- [!] Putting tiny 16x16px 'X' close icons in modals without an expanded 44x44px tap area.

### Verification Checklist
- [ ] Thumb-zone audit map showing Natural, Stretch, and Hard-to-Reach placement of all primary actions.
- [ ] Touch-target specification confirming >= 44-48px hit areas and >= 8px gaps across all components.
- [ ] Safe-area and virtual-keyboard docking spec using env(safe-area-inset-*) and dvh units.
- [ ] Hover-elimination and gesture-safety checklist for mobile parity.
