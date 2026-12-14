# Vocogni UI, UX, and Language Audit

**Re-audit date:** 14 December 2026  
**Repository:** `richman68899-hash/Vocogni`  
**Scope:** Source review of the current `main` branch plus targeted fixes on `ux-language-layout-quality`. This is not a pixel-level inspection of every rendered screen or device.

## Confirmed findings addressed in this branch

1. **Word Problems displayed its course-entry diagnostic twice.** `render_course_detail()` had a Word Problems special case and then a second generic diagnostic render. Removed the redundant special case; the diagnostic now has one render call.
2. **Interface copy mixed US and UK English.** The shell used US forms such as “Practice” and “Personalize” alongside “Practise”, “Personalised”, “colour”, “organise”, and “maths” in interface strings. Standardized interface and product-control copy on US English. British English remains in authored Cambridge-style lesson explanations where appropriate.
3. **Localization keys did not consistently match source copy.** The interface catalogue contained obsolete UK-spelling keys alongside current US-spelling keys, so some current settings copy could fall back to English in Bahasa Indonesia. Removed obsolete variants, aligned settings/onboarding source strings with the catalogue, and added translations for dynamic interface phrases.
4. **The effective CSS layout width was contradictory.** Earlier style layers set the main content width to 1,160px and 1,120px, while later rules changed it to 1,320px. Added one final responsive layout contract with a 1,200px maximum reading canvas, consistent gutters, and mobile reflow.
5. **Touch targets were smaller than intended.** Several button rules resolved to approximately 39px high and the Study Guide close control to 40px. The final style contract sets standard controls and the close control to 44px, while preserving visible keyboard focus.
6. **Secondary-button visibility depended too heavily on theme surfaces.** The final style contract keeps secondary actions visually quiet and transparent, with a clear hover surface and keyboard focus indicator.

## Confirmed issues that remain outside this implementation

1. **The CSS architecture is still oversized and layered.** `styles.py` contains historical overrides and repeated component declarations. The final contract resolves effective layout and control geometry, but a full token/component refactor should be a separate change with screenshot regression coverage.
2. **Translation completeness is not proven by catalogue size.** The interface catalogue contains hundreds of entries and the course catalogue contains over a thousand. Dynamic errors, generated explanations, and third-party widget-owned labels still need a systematic screen-by-screen bilingual review.
3. **The UI is built on Streamlit/BaseWeb DOM selectors.** Some selectors depend on framework-generated test IDs and structure. A Streamlit upgrade may change these selectors; keep browser smoke tests in the release process.
4. **Autosave is server-receipt based.** A browser can only save a change after the widget event reaches the server. A refresh or disconnection before receipt can still lose the latest keystroke. Do not describe this as offline or browser-local crash recovery.
5. **Profile and learner-data fields need product-purpose review.** Keep only fields necessary for the learning experience and review child-data minimization before any real learner pilot.
6. **Manual responsive and accessibility validation remains required.** Test at 360px and 390px phone widths, phone landscape, tablet, 1280px/1440px desktop, and 200% browser zoom. Verify keyboard navigation, focus visibility, screen-reader names, no clipped text, no horizontal overflow, and target sizes.

## Design rules for future UI work

- One clear primary action per screen; secondary actions should remain discoverable but visually quiet.
- Use consistent page headings, short explanatory introductions, and predictable spacing.
- Prefer readable line lengths (roughly 60–75 characters for instructional prose) over stretching lesson text across the full desktop canvas.
- Do not rely on color alone for correctness, progress, locked state, or errors.
- Keep labels action-oriented and specific; avoid vague “Submit” where “Check answer” or “Save note” is clearer.
- Use the same save-state vocabulary everywhere: saving, saved, and save failed. A success state must only appear after persistence confirms success.
- Keep English interface copy in US English. Preserve the language variety of established course-source material when pedagogically appropriate.
- Do not label deterministic summaries as AI-generated, or present unavailable features as active controls.
- Do not imply that recorded exposures, practice scores, or short-term trends prove understanding, mastery, or learning gains.

## Acceptance criteria before visual sign-off

- Word Problems shows one course-entry diagnostic row.
- Interface strings use consistent US English; Bahasa Indonesia translations match the exact current source strings.
- No horizontal overflow, clipped labels, overlapping controls, or unreadable surfaces at target viewport sizes.
- Standard buttons and icon controls have usable hit areas and visible keyboard focus.
- Light and dark themes maintain readable contrast for body text, labels, status, and controls.
- Save messages reflect actual persistence results and do not promise offline recovery.
- Manual desktop/mobile review is completed using synthetic learner data.

**Release boundary:** This audit is not legal approval, security certification, educational validation, or permission to use real learner data. Existing privacy, consent, safeguarding, provider-review, and launch-readiness gates remain in force.
