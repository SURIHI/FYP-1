# Chapter 3 — Full Draft

> **Read before pasting.** This is an AI-assisted draft. Rewrite it in your own words and declare the AI use, as the Cybersecurity FYP Handbook requires. Resolve every `[CHECK: …]` before submitting.
>
> It uses the same choices as the Chapter 1–2 draft: EfficientNet + MTCNN, FastAPI, uniform vs random sampling at 8/16/32 frames compared against all frames, FaceForensics++ (c23, c40) and Celeb-DF v2, uploads of MP4/MOV/AVI up to 100 MB and 60 s, OWASP ASVS 5.0 Level 1 plus selected Level 2 requirements, bcrypt, SQLite.
>
> **Figures 3.1–3.6 must be drawn by you** (draw.io or Visio). Under each figure heading there is a description of what to draw. Some also have Mermaid code that you can paste into https://mermaid.live to get a first version. Captions go **below** figures and **above** tables.

---

# CHAPTER 3: METHODOLOGY

## 3.1 Introduction

This chapter explains how the project is carried out. Section 3.2 describes the research methodology, Design Science Research, and maps each objective to its phases. Section 3.3 compares the available software development models and justifies the choice of the Iterative and Incremental model combined with secure development practices. Section 3.4 describes the activities in each phase, together with the Gantt chart and work breakdown structure. Section 3.5 lists the functional and security requirements. Section 3.6 presents the system design, including the architecture, flowchart, activity diagram and threat model. Section 3.7 describes the datasets, Section 3.8 the evaluation plan, Section 3.9 the ethical and legal considerations, and Section 3.10 summarises the chapter.

## 3.2 Research Methodology

### 3.2.1 Design Science Research

This project follows the Design Science Research (DSR) methodology. DSR is a research approach in which knowledge is produced by designing and evaluating an artefact that solves an identified problem (Hevner et al., 2004). Peffers et al. (2007) describe DSR as six activities: (1) problem identification and motivation, (2) definition of the objectives of a solution, (3) design and development, (4) demonstration, (5) evaluation and (6) communication. The process can be repeated, so that the results of evaluation feed back into further design and development.

DSR suits this project for three reasons. First, the main output is an artefact, a secure deepfake detection web application, rather than a survey or a purely theoretical model. Second, the artefact must be evaluated against measurable criteria, including detection performance, processing time and security, which matches the evaluation activity of DSR. Third, DSR allows the comparison of frame-sampling strategies to be treated as a research contribution in its own right, because the evaluation produces evidence about which design choices work better (Hevner et al., 2004). Other methodologies were considered less suitable. A purely experimental methodology would cover model testing but not the design of the application, while penetration-testing methodologies such as PTES focus on attacking existing systems rather than building new ones.

For the machine learning part of the artefact, the project also follows the main stages of CRISP-DM: data understanding, data preparation, modelling and evaluation (Wirth & Hipp, 2000). These stages are carried out inside the DSR design, development and evaluation activities, and they give a structured way to prepare the datasets and train and test the model.

### 3.2.2 Mapping of Objectives to Research Phases

Table 3.1 shows how each objective from Chapter 1 is achieved through the DSR activities.

**Table 3.1** Mapping of objectives to research phases

| Objective | DSR activity | Output | How it is measured |
|---|---|---|---|
| O1: To study deepfake techniques, detection models, frame sampling and threats to detection web apps | Problem identification; objectives of a solution | Literature review, comparison table and research gap (Chapter 2) | Research gap clearly stated and supported by sources |
| O2: To develop the detection model and compare frame-sampling strategies | Design and development | Trained EfficientNet model; sampling comparison results | AUC, F1-score and processing time per video |
| O3: To develop a secure web application | Design and development; demonstration | Working web application with security controls | Security requirements SR-01 to SR-10 implemented |
| O4: To evaluate detection, security and usability | Evaluation; communication | Test results (Chapter 5) and final report | Metrics against baseline; security and UAT test cases passed |

## 3.3 Development Model

### 3.3.1 Available Development Models

Several software development models were considered for building the application. Table 3.2 compares them.

**Table 3.2** Comparison of development models

| Model | Strengths | Weaknesses | Suitability for this project |
|---|---|---|---|
| Waterfall | Simple, clear phases and documentation; easy to manage (Sommerville, 2016) | Each phase must be finished before the next; late changes are costly; working software appears only at the end | Low: model results are uncertain and will require changes to the design |
| Prototyping | Early working version helps clarify requirements with users | The prototype may become the final system without proper design; security is often added late | Medium: useful for the interface, but not for the whole system |
| Iterative and Incremental | The system is built in versions; each version adds features and is tested; feedback is used in the next version (Larman & Basili, 2003) | Needs planning of what each version contains; the overall architecture must be decided early | High: matches the FYP1 prototype (≥30%) and the further versions in FYP2 |
| Secure SDLC (e.g. Microsoft SDL) | Adds security activities such as threat modelling, secure coding and security testing to every phase (Howard & Lipner, 2006) | Is a set of practices rather than a full process model on its own | High, when combined with another model |

### 3.3.2 Chosen Model and Justification

This project uses the **Iterative and Incremental** development model, with **secure development activities** from the Security Development Lifecycle (SDL) added to each iteration (Howard & Lipner, 2006). In each iteration, requirements are refined, the design is updated, a new version of the system is built, and that version is tested before the next iteration begins (Larman & Basili, 2003).

This combination was chosen for four reasons. First, the performance of the detection model cannot be known in advance, so the design must be able to change after each round of testing, which the Waterfall model does not allow. Second, the FYP timeline requires a working prototype covering at least 30% of the system at the end of FYP1, followed by the complete system in FYP2; an incremental model produces exactly this kind of staged result. Third, adding SDL activities, namely security requirements, threat modelling, secure coding and security testing, to every iteration ensures that security is designed into the system from the start rather than added at the end. Finally, the project team has only two members, so a model with light documentation and short cycles is more practical than a heavyweight process. Scrum was not chosen because it is designed for larger teams with defined roles and regular ceremonies, which do not fit a two-person academic project.

## 3.4 Project Phases and Activities

The project is carried out in five phases that combine the DSR activities with the iterative development model. Figure 3.1 shows the overall flow of the phases.

**[Insert Figure 3.1 here]**

*Draw:* five boxes in a row: Phase 1 Problem Identification and Planning → Phase 2 Requirements and Design → Phase 3 Iterative Development (a loop arrow labelled "Versions 1–3: build → test → refine") → Phase 4 Evaluation → Phase 5 Documentation and Communication. Add a feedback arrow from Phase 4 back to Phase 3. Under each box, write the DSR activity it matches.

**Figure 3.1** Research and development phases of the project

### Phase 1: Problem Identification and Planning (FYP1, Weeks 1–8)

In this phase, the problem was identified and the objectives were defined (DSR activities 1 and 2). The activities were:

- Reviewing news reports and literature on deepfake fraud and detection.
- Writing the project proposal and agreeing the scope with the supervisor.
- Reviewing more than 30 sources and identifying the research gap (Chapter 2).
- Preparing the Gantt chart and work breakdown structure.

### Phase 2: Requirements and Design (FYP1, Weeks 8–11)

The requirements and the design of the system are produced in this phase. The activities are:

- Defining the functional requirements (Section 3.5.1).
- Selecting security requirements from OWASP ASVS 5.0 (Level 1 and selected Level 2) and the OWASP API Security Top 10 (Section 3.5.2).
- Designing the system architecture, flowchart and activity diagram (Section 3.6).
- Building the STRIDE threat model (Section 3.6.4).
- Requesting access to FaceForensics++ and Celeb-DF and preparing the development environment.

### Phase 3: Iterative Development (FYP1 Weeks 10–14 and FYP2)

The system is built in three versions. Each version ends with testing, and the results are used to improve the next version.

- **Version 1 (FYP1 prototype, about 30%):** video upload through the FastAPI back-end; frame extraction with uniform sampling; MTCNN face detection and cropping; prediction with a pre-trained EfficientNet; a basic results page.
- **Version 2 (FYP2):** fine-tuning EfficientNet on FaceForensics++; adding random sampling and the 8/16/32 frame budgets; user registration and login; result history.
- **Version 3 (FYP2):** full security controls (upload validation, rate limiting, logging, error handling); result dashboard with per-frame scores; admin panel; fixes from security testing.

### Phase 4: Evaluation (FYP2)

The finished system is evaluated against the plan in Section 3.8. The activities are model evaluation on FaceForensics++ at c23 and c40 and on Celeb-DF; comparison of the frame-sampling strategies; functional testing; security testing with OWASP ZAP and manual tests following the OWASP Web Security Testing Guide (OWASP Foundation, 2020); and user acceptance testing.

### Phase 5: Documentation and Communication (FYP1 and FYP2)

Results are communicated through the FYP1 and FYP2 reports, the presentations and the demonstration of the system (DSR activity 6).

### 3.4.1 Gantt Chart

Figure 3.2 shows the Gantt chart for FYP1 and FYP2. Its rows follow the project phases rather than the report chapters. The full chart is in Appendix A.

**[Insert Figure 3.2 here]**

*Draw in Excel or draw.io* using these rows and weeks (FYP1 = semester October 2026; FYP2 = following semester):

| Phase / task | FYP1 weeks | FYP2 weeks |
|---|---|---|
| Phase 1: Proposal and supervisor meetings | 1–3 | |
| Phase 1: Proposal defence | 6–7 | |
| Phase 1: Literature review and research gap | 4–9 | |
| Phase 2: Requirements (functional and security) | 8–10 | |
| Phase 2: System design and threat model | 9–11 | |
| Phase 2: Dataset access and environment setup | 8–10 | |
| Phase 3: Version 1 prototype | 10–13 | |
| Phase 3: Version 2 | | 1–5 |
| Phase 3: Version 3 | | 5–9 |
| Phase 4: Model evaluation | | 8–11 |
| Phase 4: Security testing | | 9–11 |
| Phase 4: User acceptance testing | | 11–12 |
| Phase 5: FYP1 presentation and report | 12–14 | |
| Phase 5: FYP2 report, presentation and demonstration | | 12–14 |

[CHECK: adjust the FYP2 weeks when you receive the FYP2 timeline.]

**Figure 3.2** Gantt chart for FYP1 and FYP2

### 3.4.2 Work Breakdown Structure

Figure 3.3 shows the work breakdown structure (WBS), which divides the project into its main deliverables.

**[Insert Figure 3.3 here]**

*Draw* a tree with "Deepfake Detection Web Application" at the top and five branches:

1. **Project management:** proposal, Gantt chart, supervisor meetings, reports.
2. **Research:** literature review, dataset access, research gap.
3. **Detection model:** data preparation, frame sampling, face detection and cropping, model training, model evaluation.
4. **Web application:** front-end, FastAPI back-end, database, authentication, upload module, result dashboard, admin panel.
5. **Security:** security requirements, threat model, security controls, security testing.

**Figure 3.3** Work breakdown structure

[CHECK: add who leads each branch (Aiman or Abdullah) if your supervisor wants the split shown.]

## 3.5 Requirements

### 3.5.1 Functional Requirements

Table 3.3 lists the functional requirements. Each has an ID so that the test cases in Chapter 5 can refer to it.

**Table 3.3** Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | The system shall allow a user to register an account with an email address and password. |
| FR-02 | The system shall allow a registered user to log in and log out. |
| FR-03 | The system shall allow a logged-in user to upload a video in MP4, MOV or AVI format of up to 100 MB and 60 seconds. |
| FR-04 | The system shall extract 8, 16 or 32 frames from the video using uniform or random sampling. |
| FR-05 | The system shall detect and crop the face in each sampled frame. |
| FR-06 | The system shall classify each face frame with the trained model and combine the frame scores into one video-level result. |
| FR-07 | The system shall display the verdict (real or fake), the confidence score, the score of each frame and the processing time. |
| FR-08 | The system shall allow a user to view their previous results. |
| FR-09 | The system shall inform the user when no face is found in the video. |
| FR-10 | The system shall allow the administrator to view and deactivate user accounts and view the security log. |

### 3.5.2 Security Requirements

The security requirements were selected from OWASP ASVS 5.0 (OWASP Foundation, 2025a), the OWASP API Security Top 10 (OWASP Foundation, 2023) and the OWASP File Upload Cheat Sheet (OWASP Foundation, n.d.). All applicable Level 1 requirements are used. Level 1 does not cover password hashing functions, session inactivity timeouts, generic error messages or security logging, so selected Level 2 requirements are added for these areas, and one Level 3 requirement is used for data retention. Table 3.4 lists each requirement, the ASVS requirement it is based on and the threat it addresses.

**Table 3.4** Security requirements

| ID | Requirement | Source | Threat addressed |
|---|---|---|---|
| SR-01 | Passwords shall be stored using bcrypt with a unique salt, and a minimum password length of 8 characters shall be enforced. | ASVS 6.2.1 (L1); 11.4.2 (L2) | Credential theft |
| SR-02 | Repeated failed logins shall be limited (e.g. 5 attempts, then a temporary delay). | ASVS 6.1.1, 6.3.1 (L1); API2 Broken Authentication | Brute-force and credential-stuffing attacks |
| SR-03 | All API endpoints except registration and login shall require a valid session token, and tokens shall expire after a period of inactivity. | ASVS 7.2.4, 7.4.1 (L1); 7.3.1 (L2); API2 | Unauthorised access |
| SR-04 | Users shall only be able to view their own results; admin functions shall be limited to the admin role. | ASVS 8.2.1, 8.2.2, 8.3.1 (L1); API1, API5 | Access to other users' data; privilege escalation |
| SR-05 | Uploads shall be accepted only if the extension is on an allow-list (MP4, MOV, AVI) and the file content is confirmed to be a valid video. | ASVS 5.2.2 (L1); File Upload Cheat Sheet | Malicious files disguised as videos |
| SR-06 | Uploads shall be limited to 100 MB and 60 seconds; files shall be renamed with random identifiers and stored outside the web root. | ASVS 5.2.1, 5.3.1, 5.3.2 (L1); 5.1.1 (L2); File Upload Cheat Sheet | Resource exhaustion; path traversal; direct file access |
| SR-07 | Each user shall be limited in the number of uploads per hour, and the number of videos processed at the same time shall be limited. | ASVS 2.4.1 (L2); API4 Unrestricted Resource Consumption | Denial of service |
| SR-08 | All input shall be validated on the server, and error messages shall not reveal internal details. | ASVS 2.2.1, 2.2.2 (L1); 16.5.1 (L2) | Injection; information disclosure |
| SR-09 | Uploaded videos shall be deleted after processing; only the result shall be stored. | ASVS 14.2.7 (L3); PDPA 2010 | Exposure of personal data |
| SR-10 | Logins, uploads, rejected requests and admin actions shall be logged with time and user ID, without logging passwords or tokens. | ASVS 16.2.5, 16.3.1 (L2) | Repudiation; undetected attacks |

## 3.6 System Design

### 3.6.1 System Architecture

Figure 3.4 shows the architecture of the system. It has three layers. The **presentation layer** is a web interface built with HTML, CSS and JavaScript, through which users log in, upload videos and view results. The **application layer** is a FastAPI back-end that handles authentication, upload validation, rate limiting and logging, and passes accepted videos to the detection pipeline. The **detection pipeline** extracts frames using the selected sampling strategy with OpenCV, detects and crops faces with MTCNN (Zhang et al., 2016), resizes each face crop to the input size of the model, and classifies it with the fine-tuned EfficientNet model (Tan & Le, 2019). The frame scores are then averaged into a video-level score. The **data layer** consists of an SQLite database that stores user accounts, results and logs, and a temporary storage folder outside the web root that holds videos only while they are processed.

**[Insert Figure 3.4 here]**

*Draw:* User (browser) → HTTPS → [FastAPI back-end: Authentication | Upload validation | Rate limiter | Logging] → [Detection pipeline: Frame sampling (OpenCV) → Face detection and cropping (MTCNN) → EfficientNet classifier → Score aggregation] → Result back to user. Side boxes: SQLite database (users, results, logs) and Temporary video storage (outside web root, deleted after processing). Draw a dashed line around the server components and label it "Server (trust boundary)".

**Figure 3.4** System architecture

### 3.6.2 Flowchart

Figure 3.5 shows the flow of the detection process. After logging in, the user uploads a video. The system checks the file type, content, size and duration and rejects any file that fails these checks. For an accepted file, frames are sampled and faces are detected. If no face is found, the user is informed. Otherwise, each face is classified and the frame scores are combined. If the video-level score is at or above the decision threshold (0.5 by default), the video is labelled fake; otherwise it is labelled real. The result is saved, the video is deleted and the result is displayed.

**[Insert Figure 3.5 here]**

Mermaid starting point (paste into https://mermaid.live, then redraw neatly):

```mermaid
flowchart TD
    A([Start]) --> B[User logs in]
    B --> C[Upload video]
    C --> D{Valid type, content,\nsize and duration?}
    D -- No --> E[Reject upload and log event] --> Z([End])
    D -- Yes --> F[Save with random name\noutside web root]
    F --> G[Sample 8/16/32 frames\nuniform or random]
    G --> H[Detect and crop faces with MTCNN]
    H --> I{Face found?}
    I -- No --> J[Inform user: no face detected] --> K
    I -- Yes --> L[Classify each face with EfficientNet]
    L --> M[Average frame scores]
    M --> N{Score >= threshold?}
    N -- Yes --> O[Label FAKE]
    N -- No --> P[Label REAL]
    O --> K[Save result, delete video]
    P --> K
    K --> Q[Display verdict, score,\nframe scores and time]
    Q --> Z
```

**Figure 3.5** Flowchart of the detection process

### 3.6.3 Activity Diagram

Figure 3.6 shows the activity diagram, which separates the actions of the user, the web application and the detection model into swimlanes. The user registers or logs in, uploads a video and views the result. The web application authenticates the user, validates the upload, applies rate limiting, stores the file temporarily and records the event in the log. The detection model samples frames, detects faces, classifies them and returns the score. The web application then saves the result, deletes the video and shows the result to the user.

**[Insert Figure 3.6 here]**

*Draw* a UML activity diagram with three swimlanes: **User** | **Web Application** | **Detection Model**, following the steps in the paragraph above. Include the two decision points (upload valid? face found?).

**Figure 3.6** Activity diagram

### 3.6.4 Threat Model

The security of the system was analysed using threat modelling with the STRIDE method, which classifies threats into six categories: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service and Elevation of privilege (Shostack, 2014). First, a data-flow diagram of the system was drawn, showing the external entities, processes, data stores and data flows, together with the trust boundaries where data moves from a less trusted to a more trusted zone. Figure 3.7 shows this diagram. The main trust boundaries are between the user's browser and the server, and between the web application and the detection pipeline that processes untrusted video files.

**[Insert Figure 3.7 here]**

*Draw* a data-flow diagram (DFD):
- External entities (rectangles): **User**, **Administrator**.
- Processes (circles): **1.0 Authentication**, **2.0 Upload and validation**, **3.0 Detection pipeline**, **4.0 Result and admin service**.
- Data stores (two parallel lines): **D1 User database**, **D2 Results and logs**, **D3 Temporary video storage**.
- Data flows: credentials (User → 1.0), video file (User → 2.0 → D3 → 3.0), score (3.0 → 4.0 → D2), result page (4.0 → User), admin requests (Administrator → 4.0).
- **Trust boundary 1** (dashed red line): between the Internet (User, Administrator) and the server.
- **Trust boundary 2**: around 3.0 Detection pipeline, because it handles untrusted video content.

**Figure 3.7** Data-flow diagram with trust boundaries for threat modelling

Each element of the diagram was then examined for the six STRIDE threat categories. Table 3.5 summarises the main threats found and the controls that address them. Each control is linked to a security requirement from Table 3.4. In addition to these application threats, the detection model is exposed to evasion attacks, in which adversarially modified videos are designed to be classified as real (Hussain et al., 2021; National Institute of Standards and Technology [NIST], 2025). Defending against such attacks through adversarial training is outside the scope of this project, so this threat is accepted and recorded as a limitation, and users are told that the result is an aid to judgement rather than proof.

**Table 3.5** STRIDE threat analysis

| STRIDE category | Element | Threat | Control | Requirement |
|---|---|---|---|---|
| Spoofing | 1.0 Authentication | An attacker guesses or reuses stolen passwords to log in as another user | Password hashing; login attempt limits; session tokens | SR-01, SR-02, SR-03 |
| Tampering | 2.0 Upload and validation | A malicious file is disguised as a video to attack the server or the video decoder | Extension allow-list; content validation; random filenames; storage outside web root | SR-05, SR-06 |
| Repudiation | 2.0, 4.0 | A user denies uploading a video or an admin denies changing an account | Security logging with time and user ID | SR-10 |
| Information disclosure | 4.0, D2, D3 | A user views another user's results; error messages reveal server details; stored videos are exposed | Ownership checks; generic error messages; deletion of videos after processing | SR-04, SR-08, SR-09 |
| Denial of service | 2.0, 3.0 | Many large or long uploads exhaust CPU, GPU or disk | Size and duration limits; per-user rate limits; limit on concurrent jobs | SR-06, SR-07 |
| Elevation of privilege | 4.0 | A normal user reaches the admin panel or admin API | Role-based access control checked on the server | SR-04 |
| (Model) Evasion | 3.0 Detection pipeline | An adversarially modified fake video is classified as real | Accepted risk; documented as a limitation; result shown as a probability | — |

## 3.7 Data Collection and Datasets

This project uses two public research datasets and does not collect videos from real users.

**FaceForensics++** (Rössler et al., 2019) is used for training, validation and testing. It contains 1,000 original videos and 4,000 manipulated videos created with four methods: Deepfakes, Face2Face, FaceSwap and NeuralTextures. The official split of 720 training, 140 validation and 140 test source videos is used, so that the same person never appears in both the training and the test sets. The c23 (light compression) version is used for training. The test set is evaluated at both c23 and c40 (heavy compression) to measure the effect of compression.

**Celeb-DF v2** (Li et al., 2020) is used only for testing, as an unseen dataset. Its official test list of 518 videos is used. Because none of its videos or manipulation methods are used in training, it measures how well the model generalises.

Access to both datasets is requested through the forms provided by their authors, and the datasets are used only under their licence terms for non-commercial research (Appendix D).

**Pre-processing.** For each video, frames are sampled with the selected strategy (uniform or random) and frame budget (8, 16 or 32). Faces are detected with MTCNN, the face box is enlarged by a margin of 1.3 as recommended by Yan et al. (2023), and the crop is resized to the input size of the EfficientNet variant used. Frames in which no face is detected are skipped. The real class has fewer videos than the fake class in FaceForensics++, so class weights or balanced sampling are used during training.

**Development environment.** The model is developed in Python with PyTorch and OpenCV and trained on Google Colab or a lab GPU. The web application runs on a local machine for development and testing. Table 3.6 lists the hardware and software.

**Table 3.6** Development and test environment

| Item | Specification |
|---|---|
| Model training | Google Colab GPU or lab GPU [CHECK: GPU model] |
| Development machine | [CHECK: your laptop CPU, RAM and OS] |
| Programming language | Python [CHECK: version] |
| Libraries | PyTorch, torchvision, OpenCV, facenet-pytorch (MTCNN), scikit-learn |
| Back-end | FastAPI with Uvicorn |
| Database | SQLite |
| Front-end | HTML, CSS and JavaScript |
| Security testing tools | OWASP ZAP; Burp Suite Community Edition |
| Browser | Google Chrome (desktop) |

## 3.8 Evaluation Plan

The evaluation measures whether the objectives in Chapter 1 have been achieved. It covers four aspects: detection performance, efficiency, security and usability.

**Detection performance.** The model is evaluated with the area under the ROC curve (AUC), which measures how well it separates real and fake videos across all thresholds, and with the F1-score, the harmonic mean of precision and recall, at the default threshold of 0.5. Accuracy is reported for completeness but is not used alone, because the classes are unbalanced (Yan et al., 2023). All results are reported at video level.

**Efficiency.** Processing time per video is measured from the moment a valid upload is accepted until the result is returned, and is broken down into frame sampling, face detection and classification. Each measurement is repeated on the same hardware and the mean is reported.

**Baseline.** Each sampling configuration is compared with the same model applied to **all frames** of the video (with faces detected in every frame). This shows how much detection performance is kept and how much time is saved when fewer frames are used. For the unseen-dataset test, the result is also compared with published cross-dataset results on Celeb-DF, such as the 94.60% AUC reported by Alrawahneh et al. (2026), while noting that the models and settings differ.

**Security.** Each security requirement in Table 3.4 has at least one test case in Chapter 5. Testing follows the OWASP Web Security Testing Guide (OWASP Foundation, 2020) and uses OWASP ZAP for automated scanning and manual tests for upload validation, access control and rate limiting.

**Usability.** User acceptance testing is carried out with volunteers, who complete set tasks and then fill in the System Usability Scale (SUS) questionnaire (Brooke, 1996).

Table 3.7 summarises the metrics and success criteria.

**Table 3.7** Evaluation metrics and success criteria

| Aspect | Metric | Baseline / comparison | Success criterion |
|---|---|---|---|
| Detection (FaceForensics++ c23 test set) | AUC, F1-score | Same model on all frames | AUC ≥ 0.90 [CHECK: agree target with supervisor] |
| Compression (FaceForensics++ c40 test set) | AUC | c23 result | Drop reported and explained |
| Generalisation (Celeb-DF v2) | AUC | Published results (e.g. Alrawahneh et al., 2026) | AUC ≥ 0.70 [CHECK: agree target] |
| Efficiency | Processing time per 60-second video | All frames | Chosen sampling setting keeps AUC within 2 percentage points of the all-frames result while reducing processing time [CHECK: agree target] |
| Security | Security test cases passed; ZAP alerts by risk level | Version 1 (before hardening) | All SR test cases pass; no high-risk ZAP alerts |
| Usability | SUS score | Average SUS score of about 70 (Bangor et al., 2008) | Mean SUS ≥ 70 |
| Functionality | Functional test cases passed | — | All FR test cases pass |

## 3.9 Ethical and Legal Considerations

This project follows the ethical and legal requirements of the university and of Malaysian law.

**Datasets.** Only publicly available research datasets are used, under the licence terms set by their authors. FaceForensics++ and Celeb-DF are used for non-commercial research only, and their videos are not redistributed or published in this report beyond small illustrative frames where permitted.

**Personal data.** Videos uploaded during testing may contain people's faces, which are personal data under the Personal Data Protection Act 2010. The system therefore deletes uploaded videos after processing, stores only the result, and protects user accounts with the controls described in Section 3.5.2.

**Security testing.** All security testing is carried out only on the system developed in this project, in a local lab environment. In line with the Computer Crimes Act 1997, no testing is performed on any live or third-party system without prior written authorisation.

**Human participants.** Ethics approval will be obtained from the institutional committee before user acceptance testing. Participation will be voluntary, informed and anonymous; participants will sign a consent form and may withdraw at any time. Participants will test the system with dataset videos rather than videos of themselves.

**Responsible use.** The result is presented as a probability to support human judgement, not as legal proof that a video is real or fake, because no detector is perfectly accurate and detectors can be deceived (Hussain et al., 2021).

**Declaration.** All testing in this research will be conducted in a local lab environment using public research datasets and the system developed in this project. No testing will be carried out on any live or third-party system without prior written authorisation. Ethics approval will be obtained from the institutional committee prior to user acceptance testing, and participation will be voluntary, informed and anonymous.

[CHECK: if the handbook provides a fixed declaration wording, use that wording exactly.]

## 3.10 Summary

This chapter described the methodology of the project. Design Science Research provides the overall research process, with CRISP-DM stages guiding the machine learning work. The Iterative and Incremental development model, combined with secure development activities, was chosen because it allows the detection model and application to be improved after each round of testing and builds security into every iteration. The chapter set out the five project phases, the functional and security requirements, and the system design, including the architecture, flowchart, activity diagram and STRIDE threat model. Finally, it described the datasets, the evaluation plan with its baseline and success criteria, and the ethical and legal considerations. The next chapter presents the development of the system.

---

# ADDITIONAL REFERENCES FOR CHAPTER 3

Add these to the reference list from the Chapter 1–2 draft. Chapter 3 also cites Alrawahneh et al. (2026), Hussain et al. (2021), Li et al. (2020), NIST (2025), OWASP Foundation (n.d., 2023, 2025a), Rössler et al. (2019), Tan and Le (2019), Yan et al. (2023) and Zhang et al. (2016), which are already in that list.

Bangor, A., Kortum, P. T., & Miller, J. T. (2008). An empirical evaluation of the System Usability Scale. *International Journal of Human–Computer Interaction, 24*(6), 574–594. https://doi.org/10.1080/10447310802205776

Brooke, J. (1996). SUS: A "quick and dirty" usability scale. In P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Eds.), *Usability evaluation in industry* (pp. 189–194). Taylor & Francis.

Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly, 28*(1), 75–105. https://doi.org/10.2307/25148625

Howard, M., & Lipner, S. (2006). *The security development lifecycle*. Microsoft Press.

Larman, C., & Basili, V. R. (2003). Iterative and incremental development: A brief history. *Computer, 36*(6), 47–56. https://doi.org/10.1109/MC.2003.1204375

OWASP Foundation. (2020). *OWASP Web Security Testing Guide* (Version 4.2). https://owasp.org/www-project-web-security-testing-guide/

Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems, 24*(3), 45–77. https://doi.org/10.2753/MIS0742-1222240302

Shostack, A. (2014). *Threat modeling: Designing for security*. Wiley.

Sommerville, I. (2016). *Software engineering* (10th ed.). Pearson.

Wirth, R., & Hipp, J. (2000). CRISP-DM: Towards a standard process model for data mining. In *Proceedings of the 4th International Conference on the Practical Applications of Knowledge Discovery and Data Mining* (pp. 29–39).

