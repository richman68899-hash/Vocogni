# Vocogni UI, UX, and Language Audit

**Scope:** Source-code review of the current `main` branch on December 10, 2026. This is not a pixel-level inspection of every rendered screen or device. Findings are separated into confirmed implementation defects and items requiring manual visual validation.

## Confirmed implementation defects

1. **Numeric questions can begin with zero and submit without an answer.** In `sections/course.py`, the numeric `st.number_input` used Streamlit's default zero and set `can_submit = True`. A learner could submit an untouched field as zero. **Implemented in this branch:** initialize the field with a blank `None` value and enable submission only after an explicit numeric value exists. An intentional zero remains valid.

2. **A deterministic local summary is labelled as AI.** The Progress panel is titled “AI progress summary”, but its renderer explicitly says it is locally generated, rule-based, and makes no LLM, provider, or network request. **Implemented in this branch:** rename it “Learning summary” and describe its actual local, rule-based mechanism.

3. **The Profile page contains a dead-end shop button.** The shopping-bag button opens a panel that says the shop is being prepared and earning/spending are not enabled. **Implemented in this branch:** remove the false interactive affordance, keep the balance read-only, and explain that the shop is unavailable in this preview.

4. **The autosave caption overpromises.** Server-side Streamlit callbacks can persist a change only after the browser sends it to the server. A refresh or disconnection before that event is received can lose the latest edit. **Implemented in this branch:** clarify the server-receipt boundary and tell learners to wait for the saved confirmation. This is not browser-local crash recovery or offline persistence.

5. **The Progress page hides the next-action panel by default.** The Overview is open, but Recommended next steps is collapsed. **Implemented in this branch:** place Recommended next steps immediately after Overview and open it by default for new layouts. Existing saved section preferences are retained.

6. **Interface English mixes US and UK spelling.** The learner-facing shell and controls mix “Practice” with “Practise”, “Personalize” with “Personalised”, and “color” with “colour”. Standardize the application interface on US English. Keep established Cambridge course content unchanged where British English is appropriate.

## Issues requiring further product or device review

7. **Profile data minimization.** The profile editor offers optional fields such as age, gender, and country alongside learning-related preferences. Review the purpose and necessity of every field before learner release; remove any field with no clear product purpose. This is a privacy-by-design recommendation, not a conclusion that the current code violates a law.

8. **Future-facing Settings destinations.** The baseline exposed Notifications, Socials, and Upgrade destinations even though these screens contained only placeholder messages. **Implemented in this branch:** remove those empty destinations from navigation and mention them as planned services in About Vocogni. Reintroduce them when the corresponding features are functional.

9. **Save behavior is not fully consistent.** Settings and some learning flows autosave, while Profile edits require an explicit Save Profile action. Either model can work, but every edit surface should communicate its save behavior consistently and use the same visible save-status vocabulary.

10. **Responsive behavior needs live browser verification.** Browse uses three course columns and four filter columns; Profile and Settings use two- and three-column layouts. The CSS contains several breakpoints, but source inspection alone cannot prove that Streamlit/BaseWeb renders cleanly at phone widths, landscape, or browser zoom. Manually test 360px and 390px phones, landscape, desktop 1280px/1440px, and 200% zoom.

11. **The CSS is difficult to maintain.** `styles.py` is large and uses many `!important` rules and selectors tied to Streamlit-generated DOM. That raises regression risk during framework upgrades. Refactor in stages into tokens, typography, layout, widgets, navigation, learning components, and responsive rules; prefer stable app-owned classes where possible.

12. **Translation catalogue size is not translation completeness.** The app correctly loads separate interface and course catalogues, and unknown text falls back to English. Dynamic messages, error states, component-owned strings, generated text, and third-party controls still require screen-by-screen English and Indonesian QA.

## Positive controls already present

- Space Grotesk is the default after the merged UI polish change.
- The sidebar logo has been reduced.
- Secondary buttons use transparent/ghost styling and visible focus treatment.
- The visual system includes light/dark themes, custom-accent contrast handling, text-size settings, and reduced-motion support.
- Answer drafts are separate from scored attempts.
- The localization layer preserves internal IDs and grading values.

## Acceptance criteria before a visual sign-off

- Empty numeric inputs cannot be submitted as zero; a real zero remains valid.
- Progress labels accurately describe the local summary.
- Unavailable features are not presented as active buttons.
- Autosave copy matches actual persistence guarantees.
- The first Progress view exposes a useful next action.
- Interface terminology is consistently US English; Cambridge course content retains its intended variety.
- English and Indonesian views have no unintended mixed-language strings across supported flows.
- No horizontal overflow, clipped labels, overlapping controls, or inaccessible hit targets at target viewports.
- Keyboard focus and accessible names are present and visible.
- Automated checks pass, followed by manual desktop/mobile review using synthetic learner data.

**Release boundary:** This audit is not legal approval, security certification, educational validation, or permission to use real learner data. Existing release gates remain in force.


## Follow-up findings — 14 December 2026

A second source inspection found two additional implementation defects not covered by the broader draft remediation in [PR #217](https://github.com/richman68899-hash/Vocogni/pull/217):

1. **Duplicate Word Problems diagnostic row.** The course-detail renderer called the diagnostic-row renderer once in a Word Problems special case and again in its generic diagnostic branch. This follow-up removes the special case so each configured course-entry diagnostic is rendered once.
2. **Conflicting effective content widths and undersized shared controls.** Historical CSS layers set the main content width to 1,160px, 1,120px, and finally 1,320px. The effective desktop width was therefore determined by a late override rather than a single layout rule. Several common controls also resolved to approximately 39px high. This follow-up adds a final 1,200px reading-canvas rule, 44px minimum targets for shared controls, 44px input heights, explicit focus treatment, and mobile column reflow.

The stylesheet still contains historical override layers. This change makes the final effective geometry deterministic; it does not claim to have completed a full stylesheet refactor. Manual browser verification remains required at phone, tablet, desktop, and 200% zoom sizes.
