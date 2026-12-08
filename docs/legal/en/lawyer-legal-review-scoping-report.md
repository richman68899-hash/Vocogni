# VOC0GNI — LEGAL REVIEW SCOPING REPORT FOR INDONESIAN COUNSEL

**Legal reference date:** 8 December 2026  
**Version:** 1.0  
**Status:** Initial consultation and risk-mapping material — not a legal opinion, not a final user-facing document, and not a compliance certificate.  
**Prepared for:** The Indonesian legal professional advising the Vocogni project.  
**Interim release decision:** **NO-GO for real child users and public launch** until the legal obligations, accountable operator, and required safeguards have been determined, implemented, and tested.

---

## 1. Purpose of this report

This report explains Vocogni in plain product language so that counsel can determine legal obligations without reading Python code, checking formulae, or dissecting learning algorithms.

We ask counsel to:
1. determine who can and must legally act as the operator/Personal Data Controller;
2. determine which regulations and obligations apply to the service and each age group;
3. assess the diagnostics, mistake records, progress analysis, learning recommendations, and AI tutoring as legal processing activities;
4. determine the required consent, age/guardian verification, impact assessment, vendor contracts, retention, data rights, and child safeguards;
5. review the existing draft notices and legal documents;
6. prepare a list of changes and technical evidence to request from the technical team; and
7. issue written **go/no-go** decisions for internal testing, a limited student pilot, and public launch.

**Counsel's role boundary:** counsel determines legal duties and risks. Counsel is not being asked to audit code, test database isolation, verify mathematical algorithms, or prove improved learning outcomes. Once the legal requirements are defined, qualified developers and technical/security reviewers should prove that the controls actually work.

## 2. Product summary

Vocogni is an online learning prototype. Its current target is lower-secondary mathematics learners, particularly Grades 7–9. It helps learners:
- choose courses and lessons;
- complete a short starting diagnostic;
- read explanations and worked examples;
- answer practice questions and receive feedback;
- view progress records and skills to review;
- save notes, folders, and learning milestones; and
- use local learning tools or, if enabled, optional external AI tutoring.

The repository contains seven course modules, including Fractions, Algebra, Word Problems, Quadratics, Geometry, Analog Clocks, and Chemistry 9701. The primary target is Grades 7–9 mathematics. Please confirm whether Chemistry is to be visible in a learner pilot or is only experimental content. The learner-facing scope must match the privacy notice, terms, and pilot plan.

### 2.1 Product functions requiring legal assessment

| Product function | Plain-language explanation | Data that may be processed | Question for counsel |
|---|---|---|---|
| Account and profile | A learner signs in and may enter profile and preference information. | Account identifier, entered display/profile information, grade, preferences. | Who controls the data? What is necessary? What is the legal basis? |
| Starting diagnostic | The learner answers a short check, usually five questions on a given path, to help select a starting point. | Answers, correct/incorrect results, mistake categories, provisional placement. | Is this child evaluation or profiling? Is a DPIA needed? |
| Lessons and practice | The learner reads explanations, views examples, answers questions, and receives feedback. | Selected lessons, answers, attempts, results, scores, and timestamps if recorded. | What are the purpose and legal basis, retention period, and learner rights? |
| Mistake records | The system may record categories of mistakes that appear in answers. | Mistake tags, associated skills, relevant answers/results. | Does this create a profile about a child's ability or characteristics? |
| Progress analysis | The system summarises practice evidence by skill. | Answer history, practice accuracy, skill indicators, activity sequence. | Is this systematic monitoring or child profiling? |
| Learning recommendation | The system suggests a skill or lesson to review next. | Existing diagnostic and practice records. | Is this personalised recommendation child profiling under Article 19 PP 17/2025? May it be a default feature? |
| Notes and milestones | The learner saves notes, folders, checklists, and learning goals. | Note titles/content, folders, dates, milestones, status. | Data minimisation, third-party information in text, access, retention, deletion. |
| Local Study Guide commands | Certain requests display existing Vocogni information, such as progress, mistakes, or courses. | Profile/progress data already available in the active session or account. | How is this data use explained and purpose-limited? |
| External AI tutoring | If enabled, the learner may ask a third-party model to explain a concept conversationally. | Current message; limited AI history and learning summary only if separate sharing choices are enabled. | Provider identity and role, legal basis, child/guardian permission, transfer, retention, model training, and output safety. |

### 2.2 Limits on learning claims

Vocogni's starting diagnostic is a rule-based check to help select a provisional starting point. It is not an official school examination, clinical diagnosis, validated ability measure, or official academic decision.

Progress analysis uses available practice evidence to produce descriptive signals. It does not prove that a learner has mastered a skill, that a particular teaching method caused an improvement, or that knowledge will be retained after several days. Scheduled delayed-retention measurement and validated learning-effectiveness measurement have not yet been implemented according to the product documentation.

External AI tutoring generates explanatory text. It does not check the answer key, assign official school grades, or independently determine mastery.

**We are not asking counsel to decide whether Vocogni's recommendations or scores are accurate.** We ask counsel to assess the processing categories and legal obligations based on the functions described.

## 3. Known architecture and data flow

Based on the repository and documentation reviewed, the online service uses these components:

1. **Auth0/OIDC:** supports authentication and supplies an account identifier.
2. **Streamlit application:** runs the interface and learning logic.
3. **Supabase/PostgreSQL:** stores durable learner state, such as profile, progress, notes, folders, milestones, and settings.
4. **Google Fonts:** the browser requests font files for the interface; this request may disclose browser connection metadata to the provider.
5. **External AI provider:** involved only if the operator configures/enables the feature and the learner chooses to use it for that session.

Actual storage regions, support-access locations, subprocessors, contracts, log/backup periods, and tenant configuration cannot be established from code alone. These must be confirmed against the actual vendor accounts, service plans, regions, contracts, and deployment.

### 3.1 External AI tutoring boundaries

Current documentation says external AI tutoring:
- is off by default;
- requires an operator-side server toggle;
- requires operator acknowledgement that provider review has been completed;
- requires learner opt-in for the active session;
- sends the current message when the learner explicitly uses the feature;
- includes up to eight previous AI-tutoring messages only if a separate saved-history sharing choice is enabled; and
- includes a limited learning summary only if a separate saved-summary sharing choice is enabled.

Both additional sharing choices are off by default. The reviewed code does not intentionally append the learner's name, email, account ID, saved notes, milestones, age, or country to that learning summary. However, the learner can still type personal information into a message.

The actual provider to be used in deployment, processing location, model-training use, retention, human access, subprocessors, and contract have not been verified in this report. An operator acknowledgement setting is not evidence of guardian consent or legal compliance.

### 3.2 Developer and preview environments

Local Developer Mode uses synthetic/sample data on the developer's device and does not use the Auth0/Supabase flow. Local data may still contain information entered on that computer; real child data should not be used there.

The online preview is restricted to internal operators/testers with synthetic accounts and data. Documentation says the preview:
- is not a public learner service;
- does not verify age;
- does not obtain or verify required guardian permission;
- does not establish legal compliance; and
- is not a public-launch switch.

## 4. Implementation status: facts, gaps, and unverified matters

This table describes what can be established from the repository, not an audit of the production server.

| Area | State based on reviewed documentation/code | Required action |
|---|---|---|
| Learning prototype | Present; lessons, practice, diagnostics, recommendations, notes, and progress exist. | Confirm exact feature scope to be offered to learners. |
| Online account | Auth0/OIDC flow exists. | Determine operator/controller and information received from identity provider. |
| Learning storage | Supabase/PostgreSQL is used for persistence. | Confirm region, contract, vendor role, retention, deletion, and transfer. |
| Diagnostics/recommendations | Rule-based/heuristic logic exists; not a validated diagnostic tool. | Obtain feature-by-feature legal classification, especially under Article 19 PP 17/2025. |
| External AI tutoring | Optional, off by default, with operator/session controls. | Review provider and actual payload before enabling for learners. |
| Verified parent/guardian consent | README says not implemented. | Do not open child access until a required process exists and is tested. |
| Age verification | Not proven to be available. | Define a lawful, proportionate, privacy-minimising method. |
| Auditable consent record | Not proven as a production system. | Record notice version, scope, time, verification method, status, and withdrawal. |
| Refusal/withdrawal | Written procedures remain drafts; end-to-end operations are not proven. | Define legal consequences and prove blocking/stopping of processing. |
| DPIA/child impact assessment | Templates and drafts exist; they do not prove completed assessments. | Complete, review, and approve required assessments. |
| Data-subject requests | Draft procedures exist; an end-to-end cross-system process is unproven. | Test access, correction, deletion, objection, and child/guardian requests. |
| Retention/deletion | A final schedule and end-to-end deletion including backups/vendors are unproven. | Set periods by category and determine how deletion is evidenced. |
| Monitored safeguarding contact | Not configured as a monitored contact. | Assign an adult owner, channel, monitoring hours, and escalation process. |
| Vendor contracts/regions | Not verified for the actual tenants/deployment. | Obtain vendor evidence and transfer analysis. |
| Production security/account isolation | Not proven by an independent test report. | Technical reviewer must test and report. |
| Operator/PSE/business entity | No approved legal conclusion yet. | Counsel determines the accountable party and registration/licensing obligations. |

**Do not equate documentation with implementation.** Templates, draft policies, checklists, UI preferences, and operator settings do not prove that legal duties have been satisfied or technical controls are effective.

## 5. Regulatory framework to review

This is an initial map, not a final interpretation. Please check official text, implementing rules, amendments, and applicability to the actual Vocogni operator and service.

### 5.1 Law No. 27 of 2022 on Personal Data Protection (PDP Law)

Official source: https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022  
Effective since 17 October 2022.

Provisions to review include:
- **Article 25:** children's personal data requires special treatment and parent/guardian consent under the law.
- **Articles 27–28:** purposes, legal basis, transparency, and processing limits.
- **Article 34:** DPIA where processing may be high risk, including examples of systematic evaluation/scoring/monitoring, new technology, and data matching.
- **Article 35 onwards:** security, confidentiality, and processing oversight.
- **Article 40:** consent withdrawal and its effects on processing.
- **Article 43:** deletion in specified circumstances.
- **Article 46:** written notice within 3 × 24 hours for covered personal-data protection failures.
- **Article 56:** transfers of personal data outside Indonesia.

**Please determine:** lawful basis for each purpose; whether a DPIA is mandatory; child/guardian consent evidence and process; vendor roles; data-subject rights; security and transfer duties.

### 5.2 Government Regulation No. 17 of 2025 on Electronic System Governance for Child Protection

Official source: https://peraturan.bpk.go.id/Details/316698/pp-no-17-tahun-2025  
Effective since 27 March 2025.

Points to review:
- **Articles 7–8:** child-protection obligations, impact assessment, privacy, and the best interests of the child, which must be prioritised over commercial interests.
- **Article 9:** parent/guardian consent before a child uses a product, service, or feature. There is a special rule for children aged at least 17 that should be read in full. Guardian refusal has consequences for provision of the service/feature and the child's personal data.
- **Articles 10–11:** high privacy settings by default and information that is complete, correct, accurate, non-misleading, and understandable to children/guardians.
- **Article 17:** deceptive/non-transparent practices that encourage excessive disclosure or undermine protection.
- **Article 19:** child profiling prohibition, limited exceptions, and additional safeguards.
- **Articles 20–22:** minimum ages, age ranges, product/feature suitability, accounts, and age verification.
- **Article 23:** accessible and actionable reporting mechanisms.

#### Special concern: Article 19 and learning recommendations

Article 19 defines child profiling broadly as processing children's personal data to identify, evaluate, or predict aspects about a child. The rule contains limited exceptions and safeguard requirements. Do not assume that all personalisation is automatically prohibited; equally, do not assume that general consent automatically makes any profiling lawful.

Please classify these features individually:
1. five-question diagnostic that suggests a starting point;
2. recurring mistake tags;
3. skill progress analysis;
4. next-lesson recommendation;
5. skill/mastery evidence summary; and
6. use of learning data to provide external AI tutoring context.

For each feature, provide a written conclusion: whether it constitutes profiling; if so, whether an exception applies; why that exception applies; what safeguards are required; and whether the feature must be disabled or changed for any age group.

### 5.3 Minister of Communications and Digital Affairs Regulation No. 9 of 2026

Official source: https://peraturan.bpk.go.id/Details/346040/permenkomdigi-no-9-tahun-2026  
Promulgated and effective 6 March 2026.

This regulation covers minimum age, age ranges, feature suitability, child-user verification, self-assessment, risk-profile determination for products/services/features, and reassessment/reporting.

Please determine:
- who must conduct the self-assessment;
- which age groups and minimum ages may use Vocogni;
- the formal risk profile for the product and each relevant feature;
- whether any features must be limited or disabled;
- what information and evidence must be submitted to the regulator; and
- how the assessment must be updated when the product changes.

An internal “low risk” label is not a substitute for a legally required risk-profile determination.

### 5.4 Government Regulation No. 33 of 2026 implementing the PDP Law

The available text states that it was promulgated on 16 July 2026 and takes effect six months after promulgation, namely **16 January 2027**. On the date of this report, that effective date is in the future.

Available text for comparison: https://pemerintahdigital.id/assets/resources/PP33_2026-PeraturanPelaksanaanUU27_2022_PerlindunganDataPribadi.pdf

Please verify the official State Gazette/Supplement text and effective date from the promulgating source before giving a final opinion. Do not rely on a third-party summary instead of the official text.

Prepare a review of the further rules on consent and evidence, child identification and guardian verification, processing records, DPIAs, retention, failure notifications, and international transfers. Please identify the provisions applicable to Vocogni and actions required before 16 January 2027.

### 5.5 PSE registration, operator, and business structure

Government sources:
- Komdigi PSE FAQ: https://pse.komdigi.go.id/pertanyaan-umum
- Minister of Communication and Informatics Regulation No. 5 of 2020: https://jdih.komdigi.go.id/produk_hukum/view/id/759/t/peraturan%2Bmenteri%2Bkomunikasi%2Bdan%2Binformatika%2Bnomor%2B5%2Btahun%2B2020
- Government Regulation No. 71 of 2019 and relevant amendments.

Please determine whether Vocogni's online service falls within a Private-Scope PSE category that must register before use; who can legally be the applicant/operator; what business/NIB/KBLI documents are needed; and whether additional obligations apply to educational services, electronic transactions, or any future payment feature.

**Important fact:** the current founder/project operator is under 18. Please advise specifically who can take legal responsibility as operator/Personal Data Controller, sign vendor contracts, approve release, and handle complaints/incidents. Do not assume that the under-18 founder can be the sole accountable party for these duties.

## 6. Questions requested for counsel

### A. Operator and Personal Data Controller
1. Who is the appropriate operator/Controller: an adult individual, legal entity, or another party?
2. Must the project appoint an adult operator or use a legal entity formally?
3. Who signs Auth0, Supabase, hosting, AI, school, and other vendor agreements?
4. Must Vocogni register as a Private-Scope PSE? When and through whom?
5. Is a PPDP/personal-data-protection function required, and who may perform it?
6. Who owns operational responsibility for data-rights requests, complaints, incidents, and child safeguarding?

### B. Age, eligibility, and risk profile
7. Is the service designed for or likely to be accessed by children?
8. Which age groups may be served? Must users be restricted by age?
9. How do account and permission requirements differ by age group?
10. How does the special rule for 17-year-old users apply?
11. How are self-assessment and formal risk-profile determinations under Permenkomdigi 9/2026 performed and reported?
12. Are any features unavailable to specific age groups?

### C. Parent/guardian consent
13. Which parent/guardian verification method is lawful and proportionate?
14. What information may be collected to prove identity/authority? Should identity-document images be avoided or deleted promptly after verification?
15. What records must be retained: notice version, purpose/feature scope, time, verification method/result, status, and withdrawal?
16. How must permission be refused, withdrawn, expire, or be re-verified?
17. What follows from guardian refusal for child access and already-stored data?
18. Which data rights may the child exercise directly, and when must a guardian be involved?

### D. Profiling, diagnostics, and recommendations
19. Does each feature in the Article 19 list above constitute child profiling?
20. If yes, what exception might apply and what evidence supports it?
21. Is an active and conscious child request required for any feature? What form and record must it take?
22. What technical and operational safeguards are mandatory—for example, explanation, correction, objection, reset, opt-out, human review, or deletion?
23. If no adequate exception can be established, which features must remain disabled for child users?
24. How are profiling, educational recommendations, and automated decisions with legal/significant effect distinguished?

### E. Legal basis, DPIA, and notices
25. List the processing purposes and lawful basis for each.
26. Is a DPIA mandatory under PDP Law Article 34 or child-protection rules? Must a child-specific impact assessment be completed before processing?
27. Who prepares, reviews, and approves the DPIA?
28. Which data is required for the basic service and which is optional?
29. Must service consent, guardian permission, AI tutoring, AI-history sharing, and analytics be separate?
30. What clauses need revision in the Terms of Service, Privacy Policy, and AI Use Notice?

### F. Vendors and cross-border transfers
31. Determine the roles of Auth0, Supabase, Streamlit/hosting, Google Fonts, and the AI provider: processor, independent controller, or other.
32. Which storage regions, support locations, subprocessors, logs, and backups must be disclosed?
33. Do transfers outside Indonesia occur? What legal mechanism, assessment, and contracts are required?
34. May the AI provider receive child data? If yes, what is the minimum data and what use/retention limits apply?
35. Which vendor documents must be available before enabling a provider/feature?

### G. Data rights, retention, and incidents
36. Set retention periods by category, including logs, backups, age-verification data, and AI messages.
37. How are requests for access, copies, correction, deletion, objection, and withdrawal handled across all providers?
38. What evidence of deletion is sufficient when data exists in databases, logs, backups, or vendors?
39. What are the deadlines and recipients for failure notifications?
40. What monitored privacy and child-safeguarding contacts are required? Who is responsible and who is the backup?
41. Is an independent security reviewer required or recommended before launch?

### H. Student pilots, schools, and content
42. Is a trial with friends/students a product test, research involving children, or both based on the actual activity?
43. Are guardian permission, child assent, school authorisation, ethics committee approval, or particular notices required?
44. What data may be collected in a pilot and how long may it be kept?
45. Do lessons, questions, illustrations, or adaptations from third-party sources require permission/licensing or attribution?
46. If Vocogni becomes paid or works with schools, what additional consumer, contract, payment, and education rules apply?

## 7. Technical items to request after the legal opinion

Counsel does not need to test the system personally. After legal requirements are defined, please ask the developer/independent reviewer to provide:

1. **Data-flow map:** data type, source, purpose, storage, recipients, location, and deletion.
2. **Vendor list:** legal entity, function, contracts, region, subprocessors, retention, and data-rights assistance.
3. **Age and guardian-permission demo:** verification, grant, refusal, withdrawal, and access-blocking evidence; including fail-closed tests.
4. **Account-isolation test:** evidence that learner A cannot see/change learner B's data.
5. **Data-rights/deletion tests:** access/correction/deletion results, including backup/log/vendor limitations.
6. **Security controls:** secrets management, admin rights, encryption, logging, monitoring, backups, incident response.
7. **AI payload:** exact data sent to the provider, sharing choices, model identity, region, retention, and model-training settings.
8. **Learning feature notes:** short plain-language descriptions of the diagnostic, progress analysis, mistake tags, and recommendations.

**Responsibility split:** counsel sets the legal requirements and evidence standard; the technical reviewer tests implementation and reports evidence; the accountable adult operator approves operational/release decisions.

## 8. Sequence and decision gates

| Stage | Permitted activity | Condition before proceeding |
|---|---|---|
| 0 — Current internal testing | Test design, internal login, navigation, persistence, and features with synthetic accounts/data. | No real child data and no hosted learner-preview link sent to students. |
| 1 — Legal determination | Counsel consultation, operator identification, age/risk assessment, lawful bases, and Article 19 decision. | Written opinion and a list of obligations/permitted features. |
| 2 — Implementation and technical testing | Implement required age/consent, DPIA, data rights, retention, vendor, security, and safeguarding controls. | Independent test evidence against the exact deployment/version. |
| 3 — Limited pilot | Only if counsel and operator approve age group, scope, permissions, supervision, and permitted data. | Applicable guardian/child/school/ethics permissions and tested controls. |
| 4 — Public release | Release to user groups that have been found eligible. | Written release approval from the accountable adult operator and legal/technical reviewers within their scope. |

**Current status: NO-GO for real-child pilots and public launch.** Internal testing with synthetic data may continue within operator restrictions. UI changes, translation, or checklists do not change this status.

## 9. Documents already available for review

The GitHub feature branch currently contains Indonesian drafts of:
- Privacy Policy;
- Terms of Service;
- AI Use and Safety Notice;
- Legal and Privacy Compliance Operating System;
- Child Access and Parent/Guardian Authorisation Procedure;
- Personal Data Protection Impact Assessment template;
- Data Rights Procedure;
- Retention and Deletion Policy;
- Incident Response Procedure;
- Vendor and Transfer Review;
- Launch Readiness; and
- Privacy, Consent, and Learner Data Architecture.

All are **drafts for review**, not final legal instruments or proof that controls have been implemented. Please mark any clause that is incorrect, incomplete, irrelevant, or must be rewritten before use with learners/guardians.

## 10. Written deliverables requested from counsel

Please provide:
- [ ] correct identity of the operator/Personal Data Controller and accountability split;
- [ ] opinion on whether PSE/OSS/KBLI/legal entity steps are required;
- [ ] minimum age and permitted age groups for each feature;
- [ ] product/service/feature risk profile and assessment/reporting actions;
- [ ] written Article 19 analysis for each adaptive function;
- [ ] parent/guardian consent, verification, refusal, withdrawal, and child/guardian rights process;
- [ ] lawful basis for each processing purpose;
- [ ] DPIA and child-impact assessment decision;
- [ ] vendor roles, transfers, contracts, retention, and deletion requirements;
- [ ] incident notification and safeguarding contact obligations;
- [ ] student/school/ethics pilot permission requirements;
- [ ] copyright/licensing review of learning materials;
- [ ] changes needed to all legal drafts; and
- [ ] written go/no-go decisions for each stage in Section 8.

### Suggested answer format for each issue

For easier follow-up, please use:

1. **Conclusion:** required / not required / fact-dependent / cannot yet be determined.
2. **Legal basis:** article and regulation.
3. **Facts still needed:** specific information Vocogni must provide.
4. **Required action:** document, permission, process change, or evidence.
5. **Responsible person:** operator, counsel, developer, vendor, or security reviewer.
6. **Stage:** before internal testing / before child pilot / before public launch.

## 11. Official legal sources to review

1. **Law No. 27 of 2022 on Personal Data Protection:** https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022
2. **Government Regulation No. 17 of 2025 on Electronic System Governance for Child Protection:** https://peraturan.bpk.go.id/Details/316698/pp-no-17-tahun-2025
3. **Minister of Communications and Digital Affairs Regulation No. 9 of 2026:** https://peraturan.bpk.go.id/Details/346040/permenkomdigi-no-9-tahun-2026
4. **Government Regulation No. 33 of 2026:** compare the available text at https://pemerintahdigital.id/assets/resources/PP33_2026-PeraturanPelaksanaanUU27_2022_PerlindunganDataPribadi.pdf with the officially promulgated copy. The 16 January 2027 effective date is stated in available sources; verify it against the official text before relying on it in a final opinion.
5. **Private-Scope PSE registration — Komdigi FAQ:** https://pse.komdigi.go.id/pertanyaan-umum
6. **Minister of Communication and Informatics Regulation No. 5 of 2020 — JDIH Komdigi:** https://jdih.komdigi.go.id/produk_hukum/view/id/759/t/peraturan%2Bmenteri%2Bkomunikasi%2Bdan%2Binformatika%2Bnomor%2B5%2Btahun%2B2020

**Note:** please re-check the status, official text, amendments, and implementing rules on the date of the legal opinion. This report identifies issues for advice; it is not legal advice.

---

*Prepared as consultation material for an Indonesian legal professional. Please correct the legal analysis and terminology before any document or notice is published to users.*
