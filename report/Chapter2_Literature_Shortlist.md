# Chapter 2 Literature Shortlist — Deepfake Video Detection Web App

Compiled 7 Dec 2026. **Read each paper before you cite it.** Summaries come from abstracts and search snippets, not full reads.
Status key: ✅ venue confirmed · ⚠️ preprint or venue not yet confirmed (check the link and look for a peer-reviewed version before citing)

Fill the "Read? / Use in" columns as you go. Copy the useful ones into Zotero.

---

## Fixes to your existing proposal references

| # | What the proposal says | Corrected | Link |
|---|---|---|---|
| 2 | Li, X., et al. (2020), CVPR | **Li, Y., & Lyu, S. (2019).** Exposing DeepFake videos by detecting face warping artifacts. *IEEE/CVF CVPR Workshops (CVPRW)*. ✅ | https://arxiv.org/abs/1811.00656 |
| 4 | Nguyen et al. (2019), IEEE Access | **Nguyen, T. T., et al. (2022).** Deep learning for deepfakes creation and detection: A survey. *Computer Vision and Image Understanding, 223*, 103525. ✅ | https://dro.deakin.edu.au/articles/journal_contribution/Deep_learning_for_deepfakes_creation_and_detection_A_survey/21131347 |
| 6 | Amerini et al. (2025): row text copied from DFDC | The citation is fine, but rewrite the findings after reading. It is a review of deepfake media forensics status and challenges. | https://doi.org/10.3390/jimaging11030073 |

---

## Theme A — Datasets and benchmarks (Ch 2.2 / 2.7, and your Ch 3 dataset justification)

| Paper | Status | One-line summary | Link | Read? | Use in |
|---|---|---|---|---|---|
| Li, Y., Yang, X., Sun, P., Qi, H., & Lyu, S. (2020). Celeb-DF: A large-scale challenging dataset for DeepFake forensics. *CVPR 2020*, 3207–3216. | ✅ | 5,639 high-quality deepfake videos from 59 celebrities; most detectors that score near-perfectly on older datasets drop sharply here. Access requires a request form. | https://openaccess.thecvf.com/content_CVPR_2020/html/Li_Celeb-DF_A_Large-Scale_Challenging_Dataset_for_DeepFake_Forensics_CVPR_2020_paper.html | | |
| Yan, Z., Zhang, Y., Yuan, X., Lyu, S., & Wu, B. (2023). DeepfakeBench: A comprehensive benchmark of deepfake detection. *NeurIPS 2023 (Datasets & Benchmarks)*. | ✅ | Unified benchmark: 15 detectors, 9 datasets, standard protocols. Simple backbones such as Xception and **EfficientNet-B4** perform competitively. Strong justification for your model choice, and the open code gives you a baseline. | https://arxiv.org/abs/2307.01426 · code: https://github.com/SCLBD/DeepfakeBench | | |

## Theme B — Cross-dataset generalisation (gap)

| Paper | Status | One-line summary | Link | Read? | Use in |
|---|---|---|---|---|---|
| On improving cross-dataset generalization of deepfake detectors (2022) | ⚠️ | Detectors trained on one dataset lose accuracy on others; proposes a fix. | https://arxiv.org/abs/2204.04285 | | |
| Real face foundation representation learning for generalized deepfake detection (2023) | ⚠️ | Trains on FF++ and tests on Celeb-DF/DFDC; learns from real faces to generalise. | https://arxiv.org/abs/2303.08439 | | |
| Deepfake detection that generalizes across benchmarks (LNCLIP-DF, 2025) | ⚠️ | Finds that paired real/fake training data reduces shortcut learning. | https://arxiv.org/abs/2508.06248 | | |
| CSTAN: A deepfake detection network with CST attention for superior generalization (2024, MDPI) | ⚠️ check journal | Reports stronger cross-dataset results on Celeb-DF v1/v2. | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11598783/ | | |
| Alrawahneh, A. A.-M., Sheikh Abdullah, S. N. H., Abdul Wahab, A. N., Taylor, S. K., Nik Ab. Rahim, N. R., & Kok, V. J. (2026). A novel temporal attention regularization loss for robust and explainable deepfake detection. *Discover Artificial Intelligence, 6*, 1399. (Springer, open access) | ✅ (added by you; full text read from PDF) | **Malaysian paper** (UKM, CyberSecurity Malaysia). ResNeXt50 + BiLSTM + multi-head attention trained with a new auxiliary loss (ASTAR) that keeps frame-to-frame attention stable unless the frames really change. Uses 30 frames per video (uniform or random sampling), 224×224, OpenCV. Intra-dataset AUC: FF++ 100%, DFDC 99.92%, Celeb-DF 99.97%. Cross-dataset (trained on FF++ only): **DFDC 93.83%, Celeb-DF 94.60% AUC**. Cost: 92.2M parameters, about 205 ms per 30-frame sequence on a Tesla T4. Limitations the authors state: no identity-disjoint split; single-source training; heavy model; edge or browser deployment left as future work. | https://doi.org/10.1007/s44163-026-01784-1 | ✅ | Ch 2.4 (temporal / spatio-temporal methods), comparison table, gap |

## Theme C — Compression robustness (gap: social-media video)

| Paper | Status | One-line summary | Link | Read? | Use in |
|---|---|---|---|---|---|
| Compressed deepfake video detection based on 3D spatiotemporal trajectories (2024) | ⚠️ | Shows detection performance falls on compressed video; uses 3D facial landmark trajectories. | https://arxiv.org/abs/2404.18149 | | |
| Montibeller et al. (2025). Bridging the gap: Real-world video deepfake detection via social network compression emulation | ⚠️ workshop paper | Emulates social-network compression from a few uploaded samples to train more realistic detectors. Amerini (your ref 6) is on the same research network. | https://arxiv.org/abs/2508.08765 | | |
| Li et al. (2025). Pay less attention to deceptive artifacts: Robust detection of compressed deepfakes on online social networks | ⚠️ | Targets compression block artifacts; tested on 26 datasets. | https://arxiv.org/abs/2506.20548 | | |
| Perelli et al. (2026). MPEG-based compression augmentation… *Expert Systems with Applications* | ⚠️ confirm title, authors, volume | Compression-aware training augmentation with a compression-level prediction head. | https://iris.unica.it/retrieve/afa7e27d-f046-4915-b1a3-bf8a01a073ee/1-s2.0-S0957417426006743-main.pdf | | |

## Theme D — Frame sampling and efficiency (your main contribution angle)

| Paper | Status | One-line summary | Link | Read? | Use in |
|---|---|---|---|---|---|
| Serackis et al. (2026). Frame selection strategies for video deepfake detection: Benchmarking accuracy and runtime trade-offs. *Applied Sciences* (MDPI) | ⚠️ confirm the MDPI version is this paper | **Closest to your project.** Compares 12 frame-selection strategies with budgets of 2–32 frames across 4 detectors, measuring accuracy against runtime. Use it to design your sampling ablation and as a baseline. | https://www.mdpi.com/2076-3417/16/11/5364 · preprint: https://www.preprints.org/manuscript/202604.1520 | | |
| Lightweight deepfake detection based on multi-feature fusion (2025) | ⚠️ | Keyframes at 0.5 s intervals, skipping the first and last 10 frames. A simple, defensible sampling rule. | https://arxiv.org/abs/2502.11763 | | |
| CAST: Cross-attentive spatio-temporal feature fusion for deepfake detection (2025) | ⚠️ | Frame interval = native FPS ÷ target rate. | https://arxiv.org/abs/2506.21711 | | |
| VRAG-DFD (2026) | ⚠️ | Dense sampling beat sparse 8-frame sampling (AUC 77.6% → 81.4%), so sparse sampling can miss artifacts. Useful counter-evidence for your discussion. | https://arxiv.org/abs/2604.13660 | | |

## Theme D2 — Face detection and pre-processing (Ch 2.4.4)

| Paper | Status | One-line summary | Link | Read? | Use in |
|---|---|---|---|---|---|
| Zhang, K., Zhang, Z., Li, Z., & Qiao, Y. (2016). Joint face detection and alignment using multitask cascaded convolutional networks. *IEEE Signal Processing Letters, 23*(10), 1499–1503. https://doi.org/10.1109/LSP.2016.2603342 | ✅ | **MTCNN.** A three-stage CNN cascade that finds faces and five landmarks, coarse to fine, in real time. Widely used in deepfake pipelines, including the IJSSE system in Theme G. | https://arxiv.org/abs/1604.02878 | | 2.4.4, Ch3 tool choice |
| Deng, J., Guo, J., Ververas, E., Kotsia, I., & Zafeiriou, S. (2020). RetinaFace: Single-shot multi-level face localisation in the wild. *CVPR 2020*, 5202–5211. | ✅ | Single-stage detector that predicts face boxes, 5 landmarks and 3D points; state of the art on WIDER FACE hard (AP 91.4%). More accurate than MTCNN, but heavier. | https://openaccess.thecvf.com/content_CVPR_2020/papers/Deng_RetinaFace_Single-Shot_Multi-Level_Face_Localisation_in_the_Wild_CVPR_2020_paper.pdf | | 2.4.4 |
| Bazarevsky, V., et al. (2019). BlazeFace: Sub-millisecond neural face detection on mobile GPUs. *CVPR Workshops 2019*. | ⚠️ confirm full author list | Very fast, lightweight detector (MobileNet-style); the model behind MediaPipe Face Detector. The speed option if face detection becomes your bottleneck. | https://arxiv.org/abs/1907.05047 | | 2.4.4 (speed vs accuracy trade-off) |
| Le, B., Tariq, S., Abuadbba, A., Moore, K., & Woo, S. S. (2023). Why do facial deepfake detectors fail? *Proc. 2nd Workshop on Security Implications of Deepfakes and Cheapfakes (WDC '23), ACM ASIACCS 2023*. | ✅ | Pre-processing choices change detector accuracy: **resizing instead of cropping** lowers accuracy; also tests video compression. Directly supports why your cropping step matters. | https://arxiv.org/abs/2302.13156 | | 2.4.4, 2.5.1 |
| Charitidis, P., Kordopatis-Zilos, G., Papadopoulos, S., & Kompatsiaris, I. (2020). Investigating the impact of pre-processing and prediction aggregation on the DeepFake detection task. arXiv:2006.07084 | ⚠️ preprint only (no venue found) | False face detections create noisy training data, so removing them helps. Also compares how to combine frame scores into one video verdict (**mean, median, max**). Useful for how your app turns per-frame scores into a final result. | https://arxiv.org/abs/2006.07084 | | 2.4.4; Ch3 design decision |
| DeepfakeBench pre-processing appendix (Yan et al., 2023, already in Theme A) | ✅ | Recommends a **crop margin of 1.3**: too large and the model learns the background, too small and facial information is cut off. Gives a citable default for your cropping. | https://arxiv.org/abs/2307.01426 | | 2.4.4, Ch3 |

Synthesis angle for 2.4.4: detectors trade accuracy for speed (RetinaFace vs MTCNN vs BlazeFace); crop margin and crop-vs-resize affect detection results (Le et al., 2023; Yan et al., 2023); and false face detections add noise (Charitidis et al., 2020). Few studies report face-detection time as part of the total processing cost of a deployed tool. Check this while you read; it could strengthen your gap.

## Theme E — Attacks on detectors (security angle: threat model for the model)

| Paper | Status | One-line summary | Link | Read? | Use in |
|---|---|---|---|---|---|
| Hussain, S., Neekhara, P., Jere, M., Koushanfar, F., & McAuley, J. (2021). Adversarial deepfakes: Evaluating vulnerability of deepfake detectors to adversarial examples. *WACV 2021*. | ✅ | White-box and black-box attacks fool detectors, and the perturbations survive video compression. | https://cseweb.ucsd.edu/~jmcauley/pdfs/wacv21.pdf | | |
| Neekhara et al. Adversarial threats to DeepFake detection: A practical perspective (2021) | ⚠️ check CVPRW | Transferable and universal perturbations bypass the winning DFDC detectors. | https://arxiv.org/abs/2011.09957 | | |
| Metamorphic testing-based adversarial attack to fool deepfake detectors (2022) | ⚠️ | Detectors lack robustness to adversarial and cross-dataset conditions. | https://arxiv.org/abs/2204.08612 | | |

## Theme F — Application security (supervisor's requirement)

| Source | Status | Use | Link |
|---|---|---|---|
| OWASP File Upload Cheat Sheet | ✅ official standard | Upload controls: allow-list extensions plus content-type checks, size limits, random UUID filenames, store outside the webroot, require authentication. Directly gives you security requirements and test cases. | https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html |
| OWASP WSTG: Test upload of malicious files | ✅ | Test procedure for Chapter 5 security testing. | https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/10-Business_Logic_Testing/09-Test_Upload_of_Malicious_Files |
| OWASP Foundation. (2025). *OWASP Top 10:2025* | ✅ official, current edition | 8th edition, first major update since 2021. #1 Broken Access Control, #2 Security Misconfiguration, #3 Software Supply Chain Failures (new); also adds "Mishandling of Exceptional Conditions". Use it to structure your web-app security requirements and Ch5 security tests. Read the official page for the full ordered list. | https://owasp.org/Top10/2025/0x00_2025-Introduction/ |
| OWASP Foundation. (2023). *OWASP API Security Top 10 – 2023* | ✅ official | Your back-end is a REST API, so this list applies directly. Relevant items: API2 Broken Authentication, API4 **Unrestricted Resource Consumption** (large video uploads and rate limiting), API8 Security Misconfiguration. Copy the full list from the official page. | https://owasp.org/www-project-api-security/ |
| OWASP Foundation. (2025). *Application Security Verification Standard (ASVS) 5.0.0* | ✅ released 30 May 2025 | Checklist of verifiable security requirements in levels (L1–L3). Pick L1 or L2 requirements as your security requirements and test cases. This gives Ch3 the "recognised standard" the Cybersecurity handbook asks for. | https://owasp.org/www-project-application-security-verification-standard/ |
| National Institute of Standards and Technology. (2025). *Adversarial machine learning: A taxonomy and terminology of attacks and mitigations* (NIST AI 100-2e2025) | ✅ official, March 2025 | Taxonomy of attacks on ML: **evasion** (fooling the model; fits Theme E), **poisoning** (bad training data) and **privacy** attacks during deployment, plus mitigations. Use it to justify the model side of your threat model. | https://csrc.nist.gov/pubs/ai/100/2/e2025/final |

## Theme G — Similar systems (comparison table: "existing tools")

| Paper | Status | Note | Link |
|---|---|---|---|
| EfficientNetB0-based DeepFake image detection. *IJACSA, 17*(9), 2026 | ⚠️ confirm authors | Transfer-learned EfficientNetB0, FF++ and Celeb-DF, Flask REST API; 84.2% in one cross-dataset setting. Image-only, so your video pipeline differs. | https://thesai.org/Downloads/Volume17No9/Paper_103-EfficientNetB0_Based_DeepFake_Image_Detection.pdf |
| Fakeseeker. *Journal of Soft Computing and Data Mining, 7*(1), 2026 (UTHM, Malaysia) | ⚠️ | EfficientNet-B0/B1/B2 system with a reporting module. A Malaysian source helps. | https://publisher.uthm.edu.my/ojs/index.php/jscdm/article/download/23980/7964/119466 |
| Hybrid multimodal framework (EfficientNet + MTCNN + LSTM, web UI). *IJSSE, 15*(10), 2025 | ⚠️ | Temporal model plus web interface. | https://www.iieta.org/download/file/fid/191024 |
| DeepFakeGuard. *ICSIAIML 2025 proceedings* (Atlantis Press) | ⚠️ | EfficientNet-B0 website. | https://www.atlantis-press.com/proceedings/icsiaiml-25/126021230 |

Likely gap from this group: these systems report accuracy but say little about **securing the app itself** (uploads, API abuse, adversarial input) or about **frame-sampling cost**. Confirm this after reading them.

## Theme H — Surveys (Ch 2.2 background)

| Paper | Status | Link |
|---|---|---|
| Wang, T., Liao, X., Chow, K. P., Lin, X., & Wang, Y. (2024). Deepfake detection: A comprehensive survey from the reliability perspective. *ACM Computing Surveys, 57*(3). | ✅ | https://doi.org/10.1145/3699710 · free: https://arxiv.org/abs/2211.10881 · Covers three reliability challenges: transferability (= cross-dataset), interpretability and robustness, with real-case studies. A strong anchor for 2.5. |
| Tan, M., & Le, Q. V. (2019). EfficientNet: Rethinking model scaling for convolutional neural networks. *Proceedings of the 36th ICML, PMLR 97*, 6105–6114. | ✅ | https://proceedings.mlr.press/v97/tan19a.html · Original EfficientNet paper (compound scaling of depth, width and resolution). Cite it when you introduce your backbone in 2.8 or Ch3. |
| Deepfake video generation and detection survey, *Artificial Intelligence Review* (Springer, 2024) | ⚠️ confirm title and authors | https://link.springer.com/10.1007/s10462-024-10810-6 |
| Passive deepfake detection: A comprehensive survey across multi-modalities (2024) | ⚠️ | https://arxiv.org/abs/2411.17911 |

## Background evidence for Chapter 1.1 (news, not academic)

- Arup deepfake video-call fraud, Hong Kong, 2024: a finance employee transferred HK$200 million (about US$25.6 million) after a video call with deepfaked executives. Cite mainstream reporting: https://fortune.com/europe/2024/05/17/arup-deepfake-fraud-scam-victim-hong-kong-25-million-cfo/
### Malaysian context (Ch1.1 paragraph 2, Ch2.3)
These are **news reports quoting officials**. Cite them as news in APA (outlet, date, URL). If you can, also find the original PDRM, KDN or CyberSecurity Malaysia release.

| Fact | Who said it | Source |
|---|---|---|
| Online fraud: **66,204 cases in 2025**, up 87% from 35,368 in 2024; losses **RM2.97 billion** in 2025 (about RM1.57 billion in 2024) | Inspector-General of Police; Home Ministry | NST, Jun 2026: https://www.nst.com.my/amp/news/nation/2026/06/1463724/online-scam-cases-surge-87pct-year-says-igp · Malay Mail, 24 Jun 2026: https://www.malaymail.com/amp/news/malaysia/2026/06/24/online-scam-losses-surge-to-rm297b-in-2025-says-home-ministry-as-fraud-trend-worsens-across-malaysia/225000 |
| RM6.95 billion lost to online scams between 2023 and Aug 2026 | Home Ministry | Malay Mail, 17 Nov 2026: https://www.malaymail.com/news/malaysia/2026/11/17/malaysians-lost-rm695b-to-online-scams-since-2023-home-ministry-says/243564 |
| Deepfake content complaints: **917 (2024) → 3,612 (2025) → 7,967 (to 15 Jun 2026)**, more than eightfold | Deputy Communications Minister | Malay Mail, 30 Jun 2026: https://www.malaymail.com/amp/news/malaysia/2026/06/30/eightfold-surge-in-deepfakes-deputy-communications-minister-reveals-scale-of-malaysias-ai-war/225788 |
| **454 deepfake-tactic fraud cases** recorded by PDRM, Jan–Aug 2024, about RM2.72 million lost; financial fraud is the most common deepfake attack in Malaysia | PDRM figures; CyberSecurity Malaysia CEO | Berita Harian (Malay), Mar 2025: https://www.bharian.com.my/amp/berita/nasional/2025/03/1370651/bhplus |
| Malaysia had no specific law regulating deepfakes (as of Feb 2025) | Bernama | https://www.bernama.com/en/general/news.php?id=2538631 (check this link; newer laws may now exist) |

The deepfake complaints count and the PDRM 454-case figure are the most directly relevant numbers for your problem statement.

---

**Count so far:** about 38 candidates (31 academic papers and standards, plus news sources). After reading, aim to keep 30–40, with most academic sources from 2021 onwards.
