# Vocogni

**Bahasa Indonesia:** [Baca README dalam Bahasa Indonesia](README.id.md) · **Interface language:** Choose English or Bahasa Indonesia before sign-in or in Settings → General. — Learning Prototype

Vocogni is an applied-learning prototype built around the loop:

**Diagnose → Understand → Practice → Apply / Transfer → Measure → Update**

The application uses Streamlit, Auth0 OIDC for authentication, and Supabase PostgreSQL for durable learner-state persistence. It remains a prototype and is not production-validated.

## Quick start

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\\Scripts\\activate

pip install -r requirements.txt
# Private operator preview only; keep the deployment access-restricted.
# Do not set this on a public learner-facing deployment.
export VOCogni_INTERNAL_PREVIEW=true
streamlit run app.py
```

Run from the project root (the folder containing `app.py`). On Windows PowerShell, set the private-preview flag with `$env:VOCogni_INTERNAL_PREVIEW = "true"` before starting Streamlit.

### Child-facing release gate

Normal learner access is **blocked by default**. The source does not yet implement a verified guardian-consent workflow or a monitored safeguarding contact, and the legal/operator review is not complete. The app therefore stops before authentication and before loading learner data unless the operator explicitly enables a private preview with `VOCogni_INTERNAL_PREVIEW=true`.

That flag is strictly for a restricted operator preview using synthetic accounts and data. It is **not** a public-launch switch, does not verify consent, does not establish legal compliance, and must not be set on a public deployment. Public child-facing access must remain disabled until the outstanding launch-readiness requirements have been completed and the release process has been reviewed by the responsible operator and qualified counsel.

## Optional LLM tutoring

The Study Guide now combines two modes:

- **Local commands:** profile/progress/mistake summaries, recommendations, course listing, and navigation. These run without an external model.
- **Optional AI tutoring:** open-ended subject explanations and conversational learning support through an OpenAI-compatible Chat Completions provider.

AI tutoring is off by default and requires (1) an explicit server-side feature toggle, (2) a separate operator acknowledgement that provider review is complete, and (3) a session-only learner opt-in inside the Study Guide. Missing or unreadable review configuration fails closed. It is not used by the answer checker, diagnostic scoring, progress persistence, or official mastery decisions.

### Configure a provider

The app accepts any provider that implements the OpenAI-compatible `POST /chat/completions` interface.

Set these environment variables on the server:

```bash
VOCogni_LLM_BASE_URL=https://YOUR_PROVIDER_BASE_URL/v1
VOCogni_LLM_MODEL=YOUR_MODEL_NAME
VOCogni_LLM_API_KEY=YOUR_SECRET_API_KEY
# Only after documenting provider retention, training, region, subprocessors,
# security, and child-safeguarding review:
VOCogni_ENABLE_EXTERNAL_AI_TUTORING=false
VOCogni_LLM_PROVIDER_REVIEWED=false
```

Or configure Streamlit secrets:

```toml
[llm]
base_url = "https://YOUR_PROVIDER_BASE_URL/v1"
model = "YOUR_MODEL_NAME"
api_key = "YOUR_SECRET_API_KEY"
enable_external_ai_tutoring = false
provider_review_completed = false
```

For local development, place the TOML in `.streamlit/secrets.toml` (do not commit that file). For hosted Streamlit, add the values in the app's Secrets settings. Never put provider keys in Python source, Git, browser-side code, or learner-visible configuration.

If no complete provider configuration is present, the feature toggle is off, or the separate provider-review acknowledgement is absent, the AI opt-in is disabled and local Study Guide commands continue to work. Set `VOCogni_ENABLE_EXTERNAL_AI_TUTORING=true` and `VOCogni_LLM_PROVIDER_REVIEWED=true` (or the matching `[llm]` secrets) only after recording the provider's retention, training use, subprocessors, security, data location, cross-border processing, and child-safeguarding review. This acknowledgement is an operator control, not proof of legal compliance or guardian consent. Provider-specific endpoint and model compatibility must be checked against the provider's documentation.

### What is sent to the provider

After the learner enables AI tutoring and submits an open-ended request, the server sends:
- the current message;
- up to eight messages from previous AI-tutoring turns, only when the separate saved chat-history choice is enabled; and
- a limited learning summary that may include grade level, preferred learning settings, course-level accuracy, and recorded mistake tags, only when the separate saved-learning-summary choice is enabled.

Both optional sharing preferences are off by default. The current message is still sent when the learner explicitly uses external AI tutoring. These preferences do not replace any legally required parent/guardian permission.

The code does not add the learner's name, email, account ID, saved notes, milestones, age, or country to that summary. A learner can still type private information into the chat, so the interface warns against doing so. Provider retention, training, subprocessors, and data location depend on the configured provider and its terms.

The session opt-in is not persisted. Local account-data commands do not need an external AI call.

## Architecture

- `app.py` — authentication, navigation, persistence coordination, and app routing.
- `vocogni_ai.py` — integrated Study Guide UI, session opt-in, provider configuration, and minimal learner context.
- `vocogni_assistant.py` — deterministic account-data commands and navigation.
- `ai_prototype/llm.py` — standard-library HTTP adapter for OpenAI-compatible providers.
- `ai_prototype/engine.py` — prompt orchestration, bounded history/context, and fallback.
- `ai_prototype/patterns.py` — explainable heuristic pattern recognition; not a trained model or validated diagnosis.
- `logic.py` — answer checking, progress aggregation, and rule-based learning logic.
- `state.py` — learner session state and durable persistence coordination.
- `sections/*.py` — learner-facing app sections.
- `flashcards.py` / `flashcard_scheduler.py` — private learner-owned flashcard content, personal review events, and deterministic due-card selection; personal-card results are excluded from verified mastery evidence.
- `sections/flashcards.py` — Flashcards dashboard, deck management, multi-panel card creation, recall and MCQ study flows.

## Important system boundaries

The LLM generates explanations and conversational text. It does not:
- mark answers correct or incorrect;
- alter verified answer keys or grading;
- create durable learner progress;
- independently declare mastery;
- confirm a recurring misconception; or
- automatically label every learner error.

The current pattern detector is a small, text-based heuristic, not a trained model. The learning-memory module stores aggregate skill and rubric evidence. Course lessons also record explicit exposures to concept explanations, worked examples, hints, answer feedback, and targeted repair cues. The Progress page links each recorded support to up to the next three verified answers for that skill. This is descriptive sequencing, not causal evidence that a support worked. Scheduled delayed-retention checks and validated learning-effectiveness measurements are not yet implemented.

## Privacy, safety, and deployment limits

- This prototype does not verify or record parent/guardian consent.
- The session opt-in does not replace legally required consent or a child-safety review.
- Provider privacy/retention/training terms must be reviewed before real learner data is sent.
- Do not use real learner data until data minimisation, provider review, access controls, retention/deletion, and applicable legal requirements have been addressed.
- The model may hallucinate or provide incorrect explanations. Check important answers with trusted course materials or a teacher.
- The app is not monitored live and does not provide emergency support.
- Legal notices remain drafts; public child-facing deployment should remain blocked pending appropriate review and safeguards.

See:
- `docs/legal/ai-use-and-safety.md`
- `docs/legal/privacy-notice.md`
- `docs/features/ai-learning-core-prototype.md`
- `docs/features/ai-learning-core-integration.md`

## Legal and privacy compliance

The legal framework is documented in [the Legal & Privacy Compliance Operating System](docs/legal/compliance-operating-system.md). It includes child access and guardian-authorisation procedures, a processing register, child-specific DPIA template, vendor/transfer review, rights requests, retention/deletion, incident response, and a pending operational control register.

The [launch-readiness checklist](docs/legal/launch-readiness.md) remains the release authority checklist. Run the documentation/evidence integrity audit with:

```bash
python scripts/audit_legal_system.py
python scripts/audit_legal_system.py --strict
```

The audit is not legal advice, does not verify real evidence, and can never authorise release. The privacy and terms notices remain drafts; public child-facing access stays blocked until an accountable adult operator, qualified Indonesian counsel, and independent security reviewer approve the exact implementation.

## Tests and beta verification

Install the project requirements, then run the **full** automated suite from the repository root:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m compileall -q -x '(^|[\\/])(\\.git|\\.venv|venv)([\\/]|$)' .
```

The AI prototype tests can also be run separately while working on that feature:

```bash
python -m unittest discover -s tests -p 'test_ai_prototype.py' -v
```

GitHub Actions runs the full test suite and a Python compilation check. Passing automated checks does **not** validate live Auth0 login/session behavior, Supabase account isolation, deployed persistence recovery, actual-device usability, question correctness, educational effectiveness, or legal compliance.

Before a learner pilot, complete the evidence-based [Stage 1 beta acceptance checklist](docs/testing/stage1-beta-acceptance.md), the [lesson diagnostics acceptance tests](docs/testing/lesson-diagnostics-acceptance.md), and the [legal and safety launch-readiness checklist](docs/legal/launch-readiness.md). Use synthetic accounts and data until the applicable privacy, consent, and learner-safeguarding gates are complete.

 
## Local developer workspace (full application, isolated data)

Use this entry point when developing the original Vocogni application without
Auth0, the hosted preview gate, or Supabase. It reuses the same Browse/Learn,
course and lesson flows, diagnostics, practice, Coach, Progress, Learning
Intelligence, Mastery Receipt, Notes, Profile, Settings, streak garden, and
local Study Guide UI as the main app.

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m streamlit run dev_app.py --server.address 127.0.0.1 --server.port 8501
```

On macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m streamlit run dev_app.py --server.address 127.0.0.1 --server.port 8501
```

Open `http://localhost:8501`. By default, the developer entry point refuses
requests whose Host header is not `localhost`, `127.0.0.1`, or `::1`.
Do not deploy `dev_app.py` to a hosted service.

#### Optional protected mobile preview (private LAN only)

This mode lets a phone on the same trusted private Wi-Fi network access the
developer workspace. It is disabled by default and is not an internet deployment.

1. Keep the computer and phone on the same trusted private Wi-Fi network.
2. Create a strong random token (at least 32 characters), for example:
   `python -c "import secrets; print(secrets.token_urlsafe(32))"`
3. Put it in the ignored local file `.streamlit/secrets.toml`:

   ```toml
   [mobile_dev]
   access_token = "PASTE_A_RANDOM_TOKEN_HERE"
   ```

4. Add your computer's LAN IP address to Streamlit's `server.allowedHosts`
   setting in your local `.streamlit/config.toml`, while retaining the
   existing theme and browser settings. For example:

   ```toml
   [server]
   enableCORS = true
   enableXsrfProtection = true
   allowedHosts = ["localhost", "127.0.0.1", "::1", "192.168.1.42"]
   ```

   Replace `192.168.1.42` with the computer's actual private Wi-Fi IP.
   Do not commit a machine-specific LAN address or secrets file.

5. Enable the preview only in the terminal session used to start Streamlit:

   Windows PowerShell:
   ```powershell
   $env:VOCogni_MOBILE_DEV_PREVIEW = "true"
   python -m streamlit run dev_app.py --server.address 0.0.0.0 --server.port 8501
   ```

   macOS/Linux:
   ```bash
   export VOCogni_MOBILE_DEV_PREVIEW=true
   python -m streamlit run dev_app.py --server.address 0.0.0.0 --server.port 8501
   ```

6. On the phone, open `http://COMPUTER_LAN_IP:8501` and enter the token.
7. Allow inbound TCP port 8501 only on the computer's private network profile
   and local subnet. Do not create router port forwarding, expose the port to
   the internet, disable CORS/XSRF, or use public Wi-Fi.

The access token is checked server-side and is never placed in the URL. The
mobile-preview flag is off by default; without it, non-loopback requests remain
blocked. Stop the server and unset the environment variable when finished.
Use synthetic data only. This preview is a developer convenience, not a
production security boundary or approval to process real learner data.

Local Developer Mode never calls Auth0 or Supabase. It stores the complete
learner-state bundle in the ignored file
`.vocogni_dev/learner_progress.json`. This includes any profile, notes, and
learning activity you enter locally, so keep the file on your own device and
do not commit or share it. The normal hosted `app.py` entry point and its
restricted preview / OIDC allowlist gate are unchanged.

The local workspace starts with a blank learner. Expand **Developer tools** and
select **Load synthetic sample learner** to populate the Progress page with
fictional, provenance-valid practice evidence for testing recommendations,
skill trends, the intervention timeline, Mastery Receipt, and other adaptive
features. Loading the sample replaces the existing local learner bundle.
External AI tutoring remains subject to its separate provider configuration,
operator gate, and in-session opt-in; local Study Guide commands work without it.

## Flashcards (initial release)

The private Flashcards section supports learner-owned Mathematics decks, front/back cards with supporting panels, single-answer MCQ variants, recall ratings, separate MCQ review scheduling, and basic activity analytics. It stores data in the existing learner-state JSON bundle. Personal card outcomes do not update verified course assessments or Mastery Receipts. AI generation, public sharing, image upload, matching/ordering, and written-answer grading are deferred. See [Flashcards v1 implementation notes](docs/features/flashcards-v1.md).
