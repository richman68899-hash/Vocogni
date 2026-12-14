# Vocogni UI, UX, and Language Audit

**Review date:** 10 December 2026  
**Repository:** `richman68899-hash/Vocogni`  
**Audited baseline:** `79163f8cf3faa7690cf6765f9335c420c595065e`  
**Review method:** static source review of shared styling, navigation, Profile, Settings, Browse, Progress, onboarding and copy, localization catalogs, and the embedded whiteboard component.

## Executive assessment

The main application already had a coherent visual direction: Space Grotesk, a restrained green accent, light/dark themes, and reusable theme tokens. The most visible inconsistencies were at the boundaries between screens and components: the whiteboard was effectively a separate design system, several settings and shop controls advertised unfinished features, the Progress overview presented too much information at once, and the English interface mixed US and UK spelling.

This review found and addressed the high-confidence issues listed below. It is a **source-level audit of the inspected surfaces**, not a claim that every screen has been visually validated at every viewport. High-visibility interface and Study Guide copy in the inspected modules uses US English; British spelling in Cambridge-aligned lesson prose and retained legacy localization keys is not automatically a defect.

## Confirmed findings

| Priority | Area | Observed problem | Remediation in this change |
|---|---|---|---|
| High | Whiteboard | The embedded component used Inter and a fixed light palette even when the main application used Space Grotesk or dark mode. | Pass the selected appearance into the component; align typography, chrome colors, focus states, and status colors with the application. The drawing paper itself stays white for legible writing. |
| High | Whiteboard | Tool and action buttons were roughly 35–37 CSS pixels on mobile. | Standardize the interactive toolbar controls to 44 × 44 CSS pixels, preserve horizontal scrolling, and add visible keyboard focus. |
| High | Profile | A shopping-bag button opened a “shop is being prepared” panel. It looked actionable but did not lead to a functioning shop. | Remove the unavailable shop entry point and placeholder. Keep the legacy Vocoins data field in the stored profile schema for backward compatibility. |
| High | Profile | The only Save Profile action appeared after all profile sections, potentially requiring a long scroll on a phone. | Move the save action next to the profile heading so it remains easy to find while editing. Use theme tokens rather than fixed green/gray colors. |
| High | Settings | Notifications, Socials, and Upgrade destinations led to “coming later” or empty placeholder content. | Remove those destinations until the features are real. Replace the ambiguous “Misc” destination with a focused About section. Group the remaining destinations by task. |
| High | Settings | Numerous AI controls could be mistaken for live model capabilities. Some are saved as preview preferences but do not activate a hosted model, web research, or image interpretation. | Clarify that the current Learning summary is local and rule-based, and that model/web/image preferences are previews rather than enabled capabilities. |
| High | Progress | The first overview showed nine equally weighted statistics across three rows. This made the most useful measures harder to scan. | Lead with four measures in two-column rows; move less frequently needed activity and diagnostic details behind an explicit disclosure. |
| High | Progress | A local rule-based summary was titled “AI progress summary,” which overstated how it was generated. | Rename it “Learning summary” and use accurate button and explanatory copy. |
| Medium | Progress | The empty state told learners to start a mathematics course although the catalog includes other subjects. | Use subject-neutral language. |
| Medium | Browse | The result count was dynamically assembled in English, while empty-result messages were missing from the Indonesian interface catalog. | Translate the count components and add Indonesian translations for the no-results heading and recovery instruction. |
| Medium | Language | High-visibility English copy mixed “practise,” “personalised,” “colour,” and “organise” with US English elsewhere. | Standardize the inspected learner-facing modules on US English (“practice,” “personalized,” “color,” and “organize”) and update affected Indonesian catalog keys. |
| Medium | Shared controls | The Study Guide close target was 40 pixels, and common Streamlit controls did not have a consistent mobile minimum height. | Increase the close target and apply a 44-pixel minimum height to the common mobile button, form, download, and link controls. |

## Code changes included

- Simplified the Progress overview without deleting the detailed metrics or diagnostic records.
- Kept diagnostic results distinct from practice accuracy and retained the explanatory warning that descriptive comparisons do not prove learning gain.
- Removed dead shopping and Settings destinations without deleting older saved profile fields.
- Made the whiteboard typography, theme, touch targets, focus treatment, and status colors consistent with the parent application.
- Updated learner-facing copy in the reviewed modules to US English.
- Added translations for the revised interface copy and new Browse/Progress messages.
- Added regression tests for the Profile save position, unavailable destinations, mobile targets, whiteboard theme/typography, localized Browse counts, and revised interface translations.
- Corrected two pre-existing test issues discovered during the audit: the Browse test referenced a helper without importing it, and the whiteboard regression test was outside its test class.

## Known limitations and work still requiring review

1. **Visual verification is still required.** A static code inspection cannot prove that every card, modal, form, chart, and navigation element looks correct in a real browser. Check at least 360px, 390px, 768px, 1024px, and 1440px widths, in both light and dark themes.
2. **The English and Indonesian copy has not received a full native-language editorial review.** The interface catalog contains hundreds of entries and the course catalog contains over a thousand. Updating the affected keys is not the same as reviewing every lesson for naturalness, subject terminology, and age-appropriate clarity.
3. **The main stylesheet still contains accumulated override layers.** Consolidating the entire stylesheet into a single design-token system is worthwhile, but it is a larger refactor with greater regression risk. It was not bundled into this focused remediation.
4. **Accessibility needs manual testing.** The change adds larger targets and focus indicators, but keyboard-only navigation, screen-reader announcements, browser zoom, and contrast should still be tested with real assistive technology.
5. **Educational content quality is outside this UI patch.** The existing course-quality and pilot-readiness audit issues remain separate release gates.
6. **This does not authorize a learner launch.** No consent, child-data processing, profiling, retention, external-AI sharing, safeguarding, or legal-release control has been changed or approved by this UI review. Keep the existing release restrictions and obtain the planned legal review before real learners use the product.

## Acceptance checklist for the manual review

- [ ] Browse: search, all filters, clear filters, no-results state, and result count work in English and Indonesian.
- [ ] Profile: edit each section, save near the heading, refresh, and verify persisted values.
- [ ] Settings: every visible category opens a real screen; no placeholder destinations remain.
- [ ] Progress: primary measures fit at narrow widths; additional details can be expanded; empty state works for every subject.
- [ ] Learning summary: label and explanation accurately describe deterministic local behavior.
- [ ] Whiteboard: light/dark theme, font, 44px toolbar targets, canvas, save status, and Indonesian labels work.
- [ ] Keyboard: every actionable control is reachable and has a visible focus indicator.
- [ ] CI: Python tests, diagnostics, and course-quality workflows are reviewed separately; passing UI tests do not imply course or release approval.
