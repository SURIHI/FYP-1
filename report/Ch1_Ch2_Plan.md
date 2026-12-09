# Chapter 1 & 2 Plan — Deepfake Video Detection Web App

Follows Dr. Shafiza's *Outline of FYP Report*. Due to supervisor in **Week 9 (14–20 Dec 2026)**.
Citations in **APA**. Figure captions go **below** the figure and table captions **above** the table, and every one is mentioned in the text. Paragraph pattern: 1 intro sentence + ~3 topic sentences + 1 concluding sentence.
Paper details are in [Chapter2_Literature_Shortlist.md](Chapter2_Literature_Shortlist.md). ⚠️ = check the venue before citing.

**Who writes what:** split the sections between you and Abdullah. Both of you should read the whole chapter before submitting.

| Section | Owner | Draft done | Reviewed by partner |
|---|---|---|---|
| Ch1 | | ☐ | ☐ |
| Ch2.2–2.3 | | ☐ | ☐ |
| Ch2.4–2.6 | | ☐ | ☐ |
| Ch2.7–2.10 | | ☐ | ☐ |

---

## Decisions to make first (before writing)

- [ ] **Title.** The current title says "AI-Generated Video", but the datasets only contain face-manipulation deepfakes. Either narrow the title to deepfake (facial manipulation) video detection, or add a fully synthetic video dataset to the scope. Confirm the choice with Dr. Shafiza.
- [ ] **Work split.** The model becomes joint work, as Dr. Shafiza asked. Decide who leads which part.
- [ ] **Security element.** List the controls you will build (see Ch1 Scope below).
- [ ] **Baseline and metrics.** Decide what you compare against and the numbers that count as success. These are needed for the Ch1 objectives.

---

# CHAPTER 1: INTRODUCTION  (target 8–12 pages)

### Introductory paragraph(s)
- [ ] 1–2 paragraphs on the general field: generative AI makes realistic fake video easy to produce.
- [ ] End with one sentence stating what this project will accomplish.
- Possible sources: Nguyen et al. (2022); Amerini et al. (2025); Alrawahneh et al. (2026)

### 1.1 Background  (2–4 pages, **2–3 citations per paragraph**)
Suggested paragraph flow, each leading toward the gap:
1. [ ] Rise of deepfakes and how they are made. *Nguyen et al. (2022); Rössler et al. (2019); a 2024 survey (Theme H)*
2. [ ] Deepfakes as a cybersecurity threat: social engineering, identity and corporate fraud. *Arup case (Fortune, 2024); Amerini et al. (2025); Malaysian statistics (still needed)*
3. [ ] Detection research so far: CNN and temporal models reach high accuracy on benchmarks. *Afchar et al. (2018); Li & Lyu (2019); Yan et al. (2023, DeepfakeBench); Alrawahneh et al. (2026)*
4. [ ] Unresolved issue 1: accuracy drops on compressed social-media video. *Theme C papers; Dolhansky et al. (2020)*
5. [ ] Unresolved issue 2: models generalise poorly to unseen datasets. *Li et al. (2020, Celeb-DF); Theme B papers; Alrawahneh et al. (2026)*
6. [ ] Unresolved issue 3: processing every frame is costly; frame selection is under-studied. *Serackis et al. (2026); Alrawahneh et al. (2026): 205 ms per 30 frames on a T4*
7. [ ] Unresolved issue 4: detection tools are deployed as web apps, but their own security (uploads, API, adversarial input) is rarely addressed. *Hussain et al. (2021); OWASP File Upload Cheat Sheet; Theme G systems*
- [ ] The last paragraph leads into the problem statement.

### 1.2 Problem Statement
- [ ] Summarise 1.1 in one or two paragraphs.
- [ ] End with **one clear problem sentence**.
- [ ] Remove "real-time" (your scope covers pre-recorded uploads only).

### 1.3 Purpose of the Project
- [ ] **Aim** (long-term goal, one sentence).
- [ ] **Objectives** (3–4, each measurable and provable in Ch5):
  - [ ] To study … (deepfake techniques, detection models, frame-sampling methods, threats to detection web apps)
  - [ ] To develop … (secure web app + detection model + frame sampling)
  - [ ] To test / evaluate … (name the metrics, e.g. AUC, F1, inference time per video, compared against [baseline]; security tests against OWASP risks)
- [ ] Check each objective: is there a metric? Is there a baseline? Can Ch5 prove it?

### 1.4 Scope  (answer all four of Dr. Shafiza's questions)
- [ ] **Target users:** e.g. organisations' staff, journalists, the general public verifying a video
- [ ] **Functions and features:** upload video → frame sampling → face detection and cropping → classification → score dashboard
- [ ] **Platform:** web app (FastAPI/Flask back-end, HTML/JS or React front-end); datasets FaceForensics++ / Celeb-DF; lab/local deployment
- [ ] **Security element** (Dr. Shafiza's required point), for example:
  - [ ] upload validation: allow-listed file types, content checks, size and duration limits, random filenames, storage outside the webroot (OWASP File Upload Cheat Sheet)
  - [ ] authentication and rate limiting on the API
  - [ ] input handling and error handling to OWASP Top 10
  - [ ] threat model (STRIDE)
  - [ ] (optional) basic adversarial-robustness check of the model
- [ ] **Out of scope:** live streams, audio deepfakes, edge or mobile deployment, enterprise scaling

### 1.5 Significance
- [ ] Why solving this matters (fraud, trust, national-level concern).
- [ ] Contribution to knowledge (frame-sampling accuracy-versus-cost evidence; a secure deployment pattern).
- [ ] Who benefits and how.

### 1.6 Overview of the Report
- [ ] 1–2 lines per chapter (Ch2–Ch6), each showing how it serves the aim.

---

# CHAPTER 2: LITERATURE REVIEW  (target 12–20 pages, 30–40 sources)
**Rule:** this chapter covers only previous work. Mention your own project only in the final paragraph of 2.9.

### Step 0 — Project pipeline → LR categories (lecturer's method)
The FYP1 class guideline says: draw your project pipeline (input → process → output), then make each stage a literature review category. Your pipeline:

```
Video upload ─► Frame sampling ─► Face detection & cropping ─► Deep learning classifier ─► Result (real/fake + score)
     │                                                                                           │
     └──────────────────────── Secure web application (auth, upload checks, rate limiting) ──────┘
```

| Pipeline stage | LR category | Section |
|---|---|---|
| (context) | Deepfakes: types, generation, threats | 2.2, 2.3 |
| Video upload (input data) | Datasets and evaluation metrics | 2.6 |
| Frame sampling | Frame selection and efficiency methods | 2.4.3 |
| Face detection & cropping | Face detection and pre-processing | 2.4.4 |
| Deep learning classifier | Spatial and temporal detection methods; challenges | 2.4.1–2.4.2, 2.5 |
| Result + whole system | Existing detection tools | 2.7.1 |
| Secure web application | Security risks of web apps and ML APIs | 2.7.2 |

### Step 0b — Extraction table (fill one row per paper BEFORE writing)
The lecturer's fields. Keep this in Excel or Word; the final comparison table in 2.9 is a trimmed version of it.

| Reference (APA) | Problem addressed | Method / approach | Dataset / environment | Features | Model / algorithm / tool | Metrics | Findings / results | Limitation / weakness | Future work |
|---|---|---|---|---|---|---|---|---|---|
| e.g. Alrawahneh et al. (2026) | Unstable temporal attention in video detectors | ResNeXt50 + BiLSTM + multi-head attention, with an extra ASTAR training loss | FF++, DFDC, Celeb-DF; 30 frames per video | Frame-level spatial features over time | PyTorch, OpenCV | Accuracy, AUC, latency, GPU memory | Cross-dataset AUC: 94.60% Celeb-DF, 93.83% DFDC (trained on FF++) | Single-source training; no identity-disjoint split; 92M parameters, 205 ms per sequence on a T4 | Lightweight or browser deployment; multi-source training |

Tips from the class guideline:
- Read the abstract, introduction and conclusion first.
- Find the problem by looking for "However…", "Although…", "There is a lack of…".
- The "Future work" section of each paper points to research gaps.
- Write **synthesis paragraphs** by theme ("In contrast, …", "Similarly, …", "Neither A nor B …"), not one paragraph per paper and not bullet points.

### 2.1 Introduction
- [ ] What the chapter covers, with a one-line brief of each section.

### 2.2 Deepfakes (most general topic)
- [ ] Definition
- [ ] Types: face swap, facial re-enactment, attribute editing, fully synthetic video
- [ ] Generation techniques: autoencoders, GANs, diffusion
- Sources: Nguyen et al. (2022); Rössler et al. (2019); surveys in Theme H

### 2.3 Deepfakes as a Cybersecurity Threat
- [ ] Social engineering, fraud, disinformation, identity theft
- [ ] Real cases (Arup, 2024) and the Malaysian context
- Sources: Amerini et al. (2025); Arup reporting; Malaysian figures in the shortlist (deepfake complaints 917 → 3,612; PDRM 454 cases)

### 2.4 Deepfake Detection Techniques
- [ ] **2.4.1 Spatial (frame-level) CNN methods:** Afchar et al. (2018, MesoNet); Li & Lyu (2019); EfficientNet / Xception results in Yan et al. (2023)
- [ ] **2.4.2 Temporal / spatio-temporal methods:** Alrawahneh et al. (2026); CAST (2025) ⚠️; 3D trajectories (2024) ⚠️
- [ ] **2.4.3 Frame sampling and efficiency:** Serackis et al. (2026) ⚠️; lightweight multi-feature fusion (2025) ⚠️; VRAG-DFD (2026) ⚠️ (dense versus sparse)
- [ ] **2.4.4 Face detection and pre-processing:** how studies detect, crop, align and resize faces (e.g. MTCNN, RetinaFace, dlib), and frame size (224×224 in Alrawahneh et al., 2026). Sources: Zhang et al. (2016, MTCNN); Deng et al. (2020, RetinaFace); Bazarevsky et al. (2019, BlazeFace) ⚠️; Le et al. (2023); Charitidis et al. (2020) ⚠️; Yan et al. (2023) crop margin 1.3. Also note what each paper in your extraction table used.
- Group by approach, not by author. Compare as you go ("Unlike A, B…, but neither…").

### 2.5 Challenges in Deepfake Detection
- [ ] **2.5.1 Compression and social-media processing:** Theme C papers; Dolhansky et al. (2020)
- [ ] **2.5.2 Cross-dataset generalisation:** Theme B papers; Li et al. (2020); Alrawahneh et al. (2026)
- [ ] **2.5.3 Adversarial attacks on detectors:** Hussain et al. (2021); Neekhara et al. ⚠️; metamorphic testing (2022) ⚠️

### 2.6 Datasets and Benchmarks
- [ ] FaceForensics++ (Rössler et al., 2019), Celeb-DF (Li et al., 2020), DFDC (Dolhansky et al., 2020), DeepfakeBench (Yan et al., 2023)
- [ ] Table: dataset, size, manipulation types, compression levels, access

### 2.7 Existing Detection Systems and Their Security
- [ ] **2.7.1 Existing web-based detection tools:** Fakeseeker (2026) ⚠️; DeepFakeGuard (2025) ⚠️; IJACSA EfficientNetB0 (2026) ⚠️; IJSSE hybrid (2025) ⚠️
- [ ] **2.7.2 Security risks of web apps and ML APIs:** OWASP File Upload Cheat Sheet; OWASP Top 10:2025; OWASP API Security Top 10 (2023); OWASP ASVS 5.0; NIST AI 100-2e2025

### 2.8 Technologies (optional; Dr. Shafiza's outline lists "Others")
- [ ] EfficientNet vs other backbones; OpenCV, face detectors (MTCNN, RetinaFace, etc.); FastAPI vs Flask. Briefly compare and say what others used.

### 2.9 Comparison Table and Research Gap
- [ ] **Comparison table** (table caption ABOVE). Columns: Study (year) | Method | Dataset | Frame sampling | Result | Deployed as app? | App security addressed? | Limitation
- [ ] **What has been done:** summary
- [ ] **What has not been covered:** e.g. few studies jointly evaluate frame-sampling cost and accuracy in a deployed tool; deployed tools rarely address their own security. Confirm after reading.
- [ ] **How this project fills the gap:** the **only** paragraph about your project

### 2.10 Summary
- [ ] Short wrap-up linking to Chapter 3

---

## Sources still to find
- [x] Malaysian deepfake and scam statistics (added: news reports of PDRM, KDN and KKD figures; find the original releases if possible)
- [x] OWASP Top 10:2025, OWASP ASVS 5.0, OWASP API Security Top 10 2023
- [x] ML threat source: NIST AI 100-2e2025 (adversarial ML taxonomy)
- [x] EfficientNet (Tan & Le, 2019, ICML)
- [x] Wang et al. (2024) reliability survey, *ACM Computing Surveys*
- [ ] Optional: 1–2 more 2024–2026 peer-reviewed papers on frame sampling or compression (most Theme C and D items are still preprints)

## Before submitting (quick check)
- [ ] Every paragraph in 1.1 has 2–3 citations
- [ ] Every citation is in the reference list, and the reverse; all in APA
- [ ] All figures and tables numbered, captioned (figure below, table above) and mentioned in the text
- [ ] Ch2 mentions your project only in 2.9
- [ ] Arial 12, 1.5 spacing, margins per the UniKL handbook
- [ ] Turnitin ≤ 30%
- [ ] AI-tool use declared, if your faculty requires it
