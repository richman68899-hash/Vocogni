# Session Persistence V2 — Implementation Plan

Tracks #212. This document defines the implementation sequence and acceptance criteria. It does **not** claim that crash-resilient autosave is implemented.

## Current constraints found in the repository audit

- The current default navigation value is `Browse` (the Learn/course area); preserve this login landing behavior.
- Existing durable learner progress is persisted through the current persistence layer when the app marks state dirty and flushes it.
- Arbitrary Streamlit widget drafts are not automatically persisted.
- The lesson diagnostic uses a Streamlit form, so edits are not delivered to Python until submission.
- Streamlit session state is server-side and is not sufficient for recovery after browser, device, or server failure.
- Preserve the existing Auth0 OIDC login and separate Supabase persistence architecture.
- Preserve existing optimistic concurrency protections; do not replace them with last-write-wins behavior.

## Target behavior

1. Persist every supported learner input shape: text, textarea, single-choice/radio, checkbox/multi-select, dropdown, numeric input, and any additional interactive answer types used by lessons.
2. For checkbox groups, persist the complete selected-value set after both selection and deselection.
3. Save drafts locally in the browser first using IndexedDB (or an equivalent durable browser store), then synchronize to the authenticated learner's cloud record.
4. Restore drafts after refresh, tab/browser closure, network interruption, app restart, and server restart.
5. Keep the authenticated learner in the Learn area (`Browse`) on login while restoring their prior course, lesson, question, and draft state.
6. Scope drafts by authenticated learner, course, lesson, and question. Isolate local data on account switch and clear or safely detach account-specific local drafts on sign-out.
7. Show truthful persistence states: saving, saved locally, synced, offline/local-only, and sync error. Never display “saved” when data exists only in volatile server memory.
8. Reconcile local and cloud versions explicitly. Detect stale versions and conflicts; do not silently overwrite newer work.

## Proposed implementation sequence

### Phase 1 — Data contract and inventory
- Enumerate every learner-facing widget and its stable question/input identifier.
- Define a backward-compatible draft envelope containing schema version, learner scope, course/lesson/question identifiers, input type, value, revision, and timestamps.
- Keep existing progress, diagnostics, notes, and historical records readable.

### Phase 2 — Browser durability
- Implement a small browser-side persistence component backed by IndexedDB.
- Write drafts on every relevant input change with a short debounce; checkbox updates must write the full selected set.
- Ensure writes are durable before reporting local save completion.
- Refactor Streamlit forms or bridge their inputs to the browser component so unsubmitted typing is captured.

### Phase 3 — Cloud synchronization
- Synchronize local drafts to the existing persistence backend after authentication and whenever connectivity returns.
- Use revision/version checks and idempotent updates.
- Preserve the existing concurrency safeguards and avoid logging learner answer content or credentials.

### Phase 4 — Recovery and navigation
- Restore the most recent valid draft when a learner returns to a lesson.
- Keep the default post-login route in Learn (`Browse`); do not reset learner progress.
- Handle account switching so one learner cannot see another learner's local draft.

### Phase 5 — Verification
- Add automated tests for each input type, checkbox selection/deselection, legacy data compatibility, rapid updates, out-of-order sync, offline recovery, conflict detection, account isolation, and login routing.
- Add manual browser tests for refresh, tab close/reopen, browser restart, network loss/reconnect, and app/server restart.
- Verify persistence status messaging against actual local and cloud state.

## Acceptance criteria

- [ ] Typing an unfinished answer and forcing a refresh restores the latest draft.
- [ ] Closing and reopening the browser restores the latest draft.
- [ ] Every supported input type restores its exact value.
- [ ] Checkbox selections and deselections restore the complete set.
- [ ] Offline edits remain locally available and synchronize after reconnection.
- [ ] App/server restart does not discard locally durable drafts.
- [ ] Account switching does not expose another learner's drafts.
- [ ] Login continues to land in Learn (`Browse`) with previous progress intact.
- [ ] Existing progress, diagnostics, and notes remain backward-compatible.
- [ ] Automated tests pass and the manual recovery matrix is recorded.

## Privacy, security, and legal review gate

Because Vocogni serves school-age learners, review browser storage, data minimization, retention/deletion, account switching, authentication boundaries, security controls, and user/parent disclosures with the project's lawyer before release. Do not treat local browser storage as inherently private on a shared device. Do not store credentials or authentication tokens in the draft store.

## Scope boundary

This PR establishes the implementation contract and test plan only. The browser persistence component, cloud sync changes, and automated tests remain to be implemented in follow-up commits before this PR can be considered complete or merged.
