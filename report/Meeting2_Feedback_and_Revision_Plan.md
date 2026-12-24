# Meeting 2 – Supervisor Feedback on Chapter 1–2 Draft and Revision Plan

Source files:
- `transcribed_Meeting 2 fyp.pdf` (an auto-transcript, mostly in Malay)
- `FYP1_REPORTdraft - Aiman_Sulhi-1.pdf` (28 pages)
- Shariff (2018) PhD thesis, which is the model for writing style

The transcript was produced automatically, so some words are garbled. The points below are my reading of what the lecturer meant. Confirm any point you are unsure of with your own notes from the meeting.

---

## Part A – The lecturer's comments, translated and mapped to the draft

### A1. Paragraph flow between paragraphs (1.2 Background, and the whole report)
**What was said:** Your paragraphs read as separate stories, even though they are related. A report should read like a storybook. The opening sentence of each paragraph should link back to the closing sentence of the one before it. The example given was the compression paragraph followed by the generalisation paragraph: the second one should open with something like *"Other than compression, another issue is generalisation…"*. A long linking sentence is not needed, as long as the connection is visible.
**What was praised:** Each paragraph tells only one story. The lecturer said even Master's and PhD students often get this wrong.
**Where:** 1.2, the paragraph that starts "Despite these results…", is followed by "A second unresolved issue is generalisation…". Also check every paragraph change in Chapters 1 and 2.
**Also:** One sentence was described as ambiguous, near "Models that use the different datasets… compression". The sentence "Because adversarial perturbations can also survive compression, the gap … has security implications" is about compression, but the next paragraph moves to generalisation with no link. Either rewrite that closing sentence so it wraps up the compression point, or move it.

### A2. Paragraph length rule
- **Never** write a one-sentence paragraph.
- **Minimum** is 3 sentences: an opening, a sentence on the topic, and a closing.
- **Best** is 5 sentences: an opening, then 3 sentences on the topic, then a closing that summarises.
  - The 3 middle sentences can give an argument, compare with other work, or show that other authors agree or differ. Their job is to show your knowledge.
- **Maximum** is 7 sentences, and 7 already feels like too many.

**Where:** The one-line "paragraphs" are mostly in Chapter 1:
- 1.4.2: "The objectives of this project are:"
- 1.5.1 and 1.5.3: the one-line lead-ins
- 1.7: "This report is organised into six chapters."

Lead-in lines before a list are acceptable, but no body paragraph may be a single sentence.

### A3. Objectives (1.4.2)
**What was said:** Objectives 2 (develop the model) and 3 (develop the web app) are both development objectives, and the lecturer would normally merge them. Keeping them separate is acceptable because Objective 3 says the model is *integrated* into the app.
**Action:** No change is required. You can keep the four objectives.

### A4. Split 1.5.2 Functions and Features into system functions and security features ⚠ important
**What was said:** Everything in 1.5.2 at the moment is a feature of the website. None of it is a security feature. Your objectives say you will build and test security, and the system has User and Administrator roles, so the scope must say **which security features the system has**. Examples are authentication, authorisation or role-based access, the login page, and API security.
**Why it matters:** Chapter 3 will contain a **misuse case diagram** with threats and the security features that counter them. If those features never appear in the scope, the report contradicts itself: things appear in Chapter 3 that were never introduced in Chapter 1.
**Chapter 2 must match too:** The literature review should also discuss what kind of security such a system should have.
**Action:**
- Split 1.5.2 into two subsections:
  - **1.5.2 System Functions**: the current list.
  - **1.5.3 Security Features**, covering:
    - authentication (registration, login and logout, bcrypt password hashing, session token)
    - authorisation (User and Administrator roles, checks on every API call so users see only their own results)
    - secure file upload
    - rate limiting and job limits
    - input validation and safe error messages
    - data protection (deletion after processing, HTTPS)
    - security logging
- Make sure every misuse case in Chapter 3 maps to one of these features.
- Rename the old 1.5.4 "Security Element", or merge it into the new 1.5.3.

### A5. Security testing is not a feature
**What was said:** "Security testing with OWASP ZAP and manual tests…" is listed under the Security Element. Testing describes *how you test* the system. It is not a feature *inside* the system, so it belongs in the testing part of Chapter 3 or Chapter 5.
**Action:** Remove that line from 1.5.4. It is already covered in Chapter 3 under Evaluation and Testing, so check that it appears there.

### A6. Bullets versus paragraphs in the scope
**What was said:** Some of the short lines should be turned into a paragraph, and some can stay as bullets. In the transcript, "Yang ni boleh jadikan dia ayat paragraph" is about one item and "Ni stay bullet" is about another.
**Action (my best guess):**
- Turn the lead-in to the Security Element into a proper paragraph that says where the controls come from (ASVS, API Top 10, STRIDE) and why.
- Keep the list of controls as bullets.

Check this against your own notes.

### A7. 1.7 Overview of the Report
**What was said:** By the time readers reach 1.7, they have already read Chapter 1, so do not describe Chapter 1 again. Start with wording such as *"Aside from this chapter, the following chapters…"* or *"The remainder of this report is organised as follows:"*.
**Action:**
- Delete the "Chapter 1 introduces…" item.
- Reword the opening sentence.

Shariff's thesis does exactly this: "The remainder of the thesis is organised as follows:" followed by Chapters 2–7 as bullets.

### A8. 2.1 Introduction: acceptable as it is.

### A9. 2.2.1 Definition ⚠ rewrite
**What was said:**
- The section is a single paragraph.
- It also does not define anything. In the draft, it is a near-copy of the 2.1 chapter introduction.
- It should review how *different papers* define deepfakes. For example: Paper A defines it as X; Paper B agrees but adds Y; Paper C says something different; Paper D combines several of these.
- Then state **your own working definition** for this report, based on those definitions.
**Action:** Rewrite 2.2.1 using the Shariff 2.1.1 pattern described in Part B below.

### A10. 2.2.2 Types of Deepfakes ⚠ rewrite
**What was said:** The draft jumps straight to "There are usually four types…" with no story before it. It reads like an exam answer. Build the story first:
- Based on the definition just given, researchers have described several types of deepfake.
- Say *who* proposed *which* categorisation, and *on what basis* types are told apart: by technique, by deep learning model, or by what is changed.
- *Then* list the types.
- For each type, explain what it is, why it appeared and its history (who introduced it, roughly when), and how deep learning changed it.

At the moment the section only states facts. For example, face swapping gets a single line and nothing more. The lecturer's comments on this section:
- "There's no background story, there's no critical thinking."
- "We can see you know it, but you haven't combined the information to reach this conclusion."
- "It's stating, not explaining."

### A11. 2.2.3 Generation Techniques, and Chapter 2 in general ⚠
**What was said:** The draft says there are "three families of generative models". The lecturer asked how you know there are only three, because each claim rests on a single paper. That does not show a *review* of the literature. Many paragraphs read like a list of facts: fact one, fact two, fact three. A final year project report is a research review, and the lecturer wants to see your process of evaluating the literature.
**Action:**
- For every claim that sets up a category, cite **two or more sources** and say whether they agree or differ.
- Add your own evaluative sentence, such as "This suggests…", "However, unlike…" or "Both studies agree that…".

### A12. Logical order: threat → exploitation → impact → mitigation → detection ⚠ restructure
**What was said:** 2.3 presents deepfakes as a cybersecurity threat, then 2.4 jumps straight to detection techniques without saying why. A security write-up normally goes:
1. what the threat is
2. how it is exploited
3. its impact
4. how it can be mitigated, where **detection is one of the mitigations**
5. *then* the detection techniques.

The lecturer suggested adding subsections under 2.3, for example:
- 2.3.1 How Deepfakes Are Exploited
- 2.3.2 Impact
- 2.3.3 Mitigation, which leads into 2.4

There was also a remark that a separate "types of threat" section is not needed, because the report has already established that the deepfake is the threat.
**Action:** Use the new 2.3 structure in Part C.

---

## Part B – Writing patterns to copy from Shariff (2018)

| # | Pattern | Example from the thesis | How to apply it |
|---|---|---|---|
| 1 | **Each chapter and major section opens with a roadmap** | "In Section 2.1, we will provide background knowledge… Section 2.2 will discuss… This is then followed by…" | 2.1 already does this. Do not repeat it inside 2.2.1. |
| 2 | **A definition built from several sources, ending with the author's own position** | 2.1.1 gives a dictionary definition, then Fogg (2003), then Mayer et al. (1995) on trust, then Wang & Emurian (2005), then how Tseng & Fogg (1999) *distinguish* credibility from trust. It ends: "**In this research, we adopted the notion of credibility by Tseng and Fogg [1999]…**" | 2.2.1 should follow the same route: several definitions, how they compare, and "In this project, a deepfake is defined as…" |
| 3 | **Openings that link to the previous paragraph** | "**The next** credibility factor is…"; "**Other than** information structures, the design…"; "**Continuing on from** the previous study…" | Use openings such as "Other than compression…", "Apart from accuracy…", "Building on these definitions…" |
| 4 | **Comparison inside the paragraph** | "The source credibility features are, **however, different** on social media…"; "**In contrast**, a social media author's information…" | Compare papers within a paragraph instead of giving each paper its own paragraph. |
| 5 | **Grouping citations to show agreement** | "…as shown in previous studies [Armstrong and McAdams, 2009; Fogg et al., 2001; Lucassen et al., 2013; …]" | Show that a point is widely agreed by citing several sources together, for example (Nguyen et al., 2022; Mirsky & Lee, 2021; Tolosana et al., 2020). |
| 6 | **Critique after summarising a study** | "However, the study does not identify and analyse the overall cognitive heuristic cues…" | After describing a paper, add one sentence on what it did not do. This is how the gap is built step by step. |
| 7 | **A closing sentence that summarises the paragraph's point** | "These findings show that credibility perception not only focuses on information but also on the trust relationship…" | End each paragraph with "These studies show…" or "Therefore,…". |
| 8 | **A summary table of the literature** | Tables 2.1–2.3, which compare user studies, statistical methods and ML algorithms | You already have Tables 2.1–2.3. Refer to them in the text and comment on them. |
| 9 | **A short research gap section** | "Most research has not paid sufficient attention to this issue." followed by a recommendation | Your 2.9.1 is already close to this. |
| 10 | **"We" or "this project" for the author's decisions** | "We chose…", "In this study, the laboratory setting is used as we aimed to…" | Use "this project" or "we" when stating *your* choice and the reason for it. |

---

## Part C – Proposed new Chapter 2 structure (sections 2.2–2.4)

```
2.2 Deepfakes
    2.2.1 Definition            ← several sources compared, then this project's working definition
    2.2.2 Types of Deepfakes     ← who categorised them and on what basis, then each type with its history
    2.2.3 Deepfake Generation Techniques ← autoencoders → GANs → diffusion, as a history, citing several sources
2.3 Deepfakes as a Cybersecurity Threat
    2.3.1 How Deepfakes Are Exploited   (social engineering, CEO fraud, the Arup case, scams)
    2.3.2 Impact                        (Malaysia statistics, financial losses, the legal position)
    2.3.3 Mitigation Approaches         (law and policy, awareness, provenance and watermarking, automated detection)
                                        → closing sentence: "Of these, automated detection is the focus of this project…"
    2.3.4 Security of Detection Services (moved here from 2.7.2, or cross-referenced: the security features the
                                         system must have, which links to the misuse cases in Chapter 3)
2.4 Deepfake Detection Techniques   ← now follows on naturally from 2.3.3
```

Sources that would answer "who categorised the four types" (I can check each one before using it):
- Tolosana et al. (2020), *Information Fusion* 64. Groups face manipulation into four types: entire face synthesis, identity swap, attribute manipulation and expression swap.
- Mirsky & Lee (2021), *ACM Computing Surveys* 54(1). Uses reenactment, replacement, editing and synthesis.
- Nguyen et al. (2022) and Wang et al. (2024), which are already in your reference list.
- For definitions: Westerlund (2019), *Technology Innovation Management Review* 9(11), and Chesney & Citron (2019), *California Law Review* 107.

---

## Part D – Other problems found in the uploaded draft (not raised in the meeting)

1. **In-text citations do not match the reference list.** The body of this PDF still cites **(Fortune, 2024)**, **(Malay Mail, 2026a/b)**, **(Berita Harian, 2025)** and **(CyberSecurity Malaysia, 2025)**. The reference list instead contains Prakash (2024), Bernama (2024/2026a), Zahiid (2026) and so on, and has no Berita Harian or CyberSecurity Malaysia entries. These are the fixes made in our earlier session, applied only to the reference list. The corrected wording is in `FYP1_Report_Ch1-3.docx`.
2. **2.2.1 Definition** is a reworded copy of 2.1. See A9.
3. **2.2.3** repeats a sentence: "...cannot distinguish between.Generative Adversarial Networks (GANs) let the generator…" (the GAN definition appears twice).
4. **Phrasing that looks machine-paraphrased and is now inaccurate:**
   - 2.4: "category 2 relies on evidence from independent sources"
   - 2.4.2: "A shortcoming of temporal methods is that they … do not model a face"
   - 2.4.2: "the visual content of the ground plane"
   - 2.5.1: "Compression discards all the nuisance information"
   - 2.5.2: "also misled by about 5 percentage points"
   - 2.4.4: "In this section, MTCNN adopts…"
   - 2.4.4: "so that the model can learn the background if the box is too small" (the original meaning is the reverse)

   These sentences no longer say what the sources say. Revert them to the wording in the docx.
5. **2.7.1:** "The majority of them web-based" should be "most of them web-based". Also, Fakeseeker is a *desktop* tool, so it should not be grouped with the web tools without saying so.
6. **Table 2.1:** Celeb-DF v2 should read 890 real videos (590 + 300), not 590.
7. **The 2.3 legal sentence** says there is "no specific law as of early 2025". It needs the update on the Online Safety Act 2025 and the Cybercrimes Bill 2026, which is in the docx.
8. **Table/caption formatting:** the Table 2.3 caption is in lowercase ("comparison of…"), and the Table 2.2 caption says "technologies use" (should be "used").
