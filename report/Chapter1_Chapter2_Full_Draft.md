# Chapter 1 and Chapter 2 — Full Draft

> **Read before pasting.** This is an AI-assisted draft. The Cybersecurity FYP Handbook says AI-written text must not be submitted as your own and AI use must be declared. Rewrite each paragraph in your own words (this also keeps Turnitin under 30%) and declare the AI use in the appendix.
>
> **Every `[CHECK: …]` must be resolved before submission.** These mark preprints, missing author names, or numbers you must confirm in the original paper. Read every paper before you cite it.
>
> **Choices this draft assumes** (change them if you decide differently): the title is narrowed to *deepfake*; EfficientNet with MTCNN face detection; FastAPI back-end; uniform vs random sampling at 8, 16 and 32 frames, compared against using all frames; FaceForensics++ (c23 and c40) for training and testing, Celeb-DF v2 as unseen data; uploads of MP4/MOV/AVI files up to 100 MB and 60 seconds; OWASP ASVS 5.0 Level 1 plus selected Level 2 requirements.

---

# CHAPTER 1: INTRODUCTION

## 1.1 Introduction

Advances in generative artificial intelligence (AI) have made it possible to produce highly realistic videos of people saying or doing things they never said or did. These manipulated videos, commonly called deepfakes, can now be created with freely available software and modest computing resources, so producing them no longer requires specialist skills (Nguyen et al., 2022). Although the technology has legitimate uses in film production and entertainment, it is increasingly exploited for fraud, impersonation and the spread of disinformation (Amerini et al., 2025). As a result, the ability to verify whether a video is authentic has become a pressing concern for individuals, organisations and governments.

Research on deepfake detection has grown rapidly, and deep learning models now achieve very high accuracy on benchmark datasets (Rössler et al., 2019; Yan et al., 2023). However, these results do not always carry over to real-world conditions, where videos are compressed, come from unknown sources and must be analysed quickly. Furthermore, when a detector is offered to the public as a web application, the application itself can be attacked. This project develops a secure web application that detects deepfake videos using a deep learning model combined with an efficient frame-sampling strategy.

## 1.2 Background

The term "deepfake" combines "deep learning" and "fake" and refers to synthetic media in which a person's face or expression is replaced or altered using neural networks (Nguyen et al., 2022). Early deepfakes relied on autoencoders that learn to encode one person's face and decode it as another's, while later methods use generative adversarial networks (GANs) to produce sharper and more convincing results (Goodfellow et al., 2014; Nguyen et al., 2022). Alongside learning-based face swapping, graphics-based techniques such as Face2Face can transfer the facial expressions of one person onto another in real time (Thies et al., 2016). Large public datasets such as FaceForensics++ show that these manipulation methods produce videos that are difficult for humans to distinguish from genuine footage, particularly after compression (Rössler et al., 2019).

Deepfakes have become a serious cybersecurity threat because they enable social engineering at a scale and level of realism that was not previously possible. In 2024, an employee of the engineering firm Arup in Hong Kong transferred about US$25 million after attending a video call in which the company's senior executives were impersonated with deepfakes (Prakash, 2024). Malaysia is facing a similar trend: public complaints about deepfake content rose from 917 in 2024 to 3,612 in 2025, and reached 7,967 by mid-June 2026 (Bernama, 2026a). The Royal Malaysia Police were investigating 454 fraud cases involving deepfake technology between January and August 2024, with losses of about RM2.72 million (Bernama, 2024). These figures show that deepfakes are no longer a theoretical risk but an active tool for financial crime (Amerini et al., 2025).

In response, researchers have proposed many automated detection methods. Early convolutional neural network (CNN) models such as MesoNet analyse the mid-level texture of individual frames (Afchar et al., 2018), while other methods look for specific traces left by the generation process, such as the warping artefacts produced when a synthesised face is fitted onto a target video (Li & Lyu, 2019). Benchmark studies report that general-purpose CNN backbones such as Xception and EfficientNet perform competitively when trained on large datasets (Rössler et al., 2019; Yan et al., 2023). More recent spatio-temporal models combine frame features with sequence models to capture inconsistencies over time; for example, Alrawahneh et al. (2026) reported area under the curve (AUC) scores above 99% on three major datasets.

Despite these results, detection accuracy falls considerably when videos are compressed. Rössler et al. (2019) showed that detectors which are almost perfect on uncompressed video lose much of their accuracy on heavily compressed video, which is the form in which most deepfakes reach the public through social media. Le et al. (2023) similarly found that video compression and pre-processing choices strongly affect whether detectors succeed or fail. Because adversarial perturbations can also survive compression, the gap between laboratory and real-world performance has security implications (Hussain et al., 2021).

A second unresolved issue is generalisation to deepfakes created by unseen methods or taken from unseen sources. When the Celeb-DF dataset was released, most existing detectors that performed well on earlier datasets achieved AUC scores below 70% on it (Li et al., 2020). Wang et al. (2024) identify this "transferability" problem as one of the main reliability challenges in deepfake detection. Even a strong recent model trained only on FaceForensics++ dropped from near-perfect intra-dataset performance to about 94% AUC on Celeb-DF (Alrawahneh et al., 2026), and the authors note that single-source training limits their results.

A third issue is computational cost. A video contains thousands of frames, and analysing all of them is slow and expensive. The spatio-temporal model of Alrawahneh et al. (2026) has about 92 million parameters and needs around 205 ms of GPU time for each 30-frame sequence, and the authors list lightweight deployment as future work. Selecting a small number of representative frames can reduce this cost, but the effect of different frame-selection strategies on both accuracy and runtime has received little systematic study (Serackis et al., 2026; Yan et al., 2023).

Finally, detection tools that are offered as web applications introduce their own security risks. A service that accepts video uploads can be abused through malicious files or by exhausting server resources with large or repeated uploads (OWASP Foundation, n.d.; OWASP Foundation, 2023). The detection model itself can also be targeted, since carefully crafted perturbations can cause a fake video to be classified as real (Hussain et al., 2021; National Institute of Standards and Technology [NIST], 2025). Research on deepfake detection focuses mainly on model accuracy, and the security of the application through which the model is delivered receives far less attention. These unresolved issues lead to the problem addressed in this project.

## 1.3 Problem Statement

Deepfake videos are increasingly used to deceive people and organisations through impersonation, identity fraud and financial scams. In Malaysia, public complaints about deepfake content rose from 917 in 2024 to 3,612 in 2025 (Bernama, 2026a), and the police were investigating 454 fraud cases involving deepfake technology in the first eight months of 2024 alone (Bernama, 2024). Because manual inspection cannot keep pace with this volume, automated detection is needed (Amerini et al., 2025).

However, existing deep learning detectors face three practical limitations. First, their accuracy drops when videos are compressed, as happens when they are shared on social media platforms (Le et al., 2023; Rössler et al., 2019). Second, models trained on one dataset often perform poorly on deepfakes from unseen sources (Li et al., 2020; Wang et al., 2024). Third, video-level detection is computationally expensive: a recent spatio-temporal model requires about 205 ms of GPU time for each 30-frame sequence (Alrawahneh et al., 2026), and the effect of frame selection on this cost is still rarely studied (Serackis et al., 2026).

In addition, when detectors are deployed as web applications, the application itself becomes an attack surface. Unrestricted video uploads can exhaust server resources (OWASP Foundation, 2023), and adversarially modified videos can cause detectors to misclassify fakes as real (Hussain et al., 2021). Existing web-based detection tools focus mainly on accuracy and give little attention to these risks.

Therefore, users and organisations lack an accessible tool that can verify whether a video has been manipulated in a way that is efficient, reliable on unseen and compressed videos, and secure against attacks on the system itself.

## 1.4 Purpose of the Project

### 1.4.1 Aim

The aim of this project is to develop a secure web application that detects deepfake videos uploaded by users, using a deep learning model and an efficient frame-sampling strategy.

### 1.4.2 Objectives

The objectives of this project are:

1. To study deepfake manipulation techniques, deep learning detection models, frame-sampling strategies and security threats to web-based detection systems.
2. To develop a deepfake detection model by fine-tuning a pre-trained EfficientNet on face-cropped frames from FaceForensics++, and to compare uniform and random frame-sampling strategies at 8, 16 and 32 frames per video by detection performance and processing time.
3. To develop a secure web application that integrates the detection model, with security controls based on OWASP ASVS 5.0 (Level 1 and selected Level 2 requirements) and the OWASP API Security Top 10, including upload validation, authentication and rate limiting.
4. To evaluate the system's detection performance using AUC, F1-score and processing time per video on FaceForensics++ (at c23 and c40 compression) and on Celeb-DF as an unseen dataset, compared against processing all frames; its security through OWASP-based security testing; and its usability through user acceptance testing.

## 1.5 Scope

### 1.5.1 Target Users

The system is intended for two types of users:

- **General users:** staff of organisations, journalists, students and members of the public who need to check whether a video of a person has been manipulated before trusting or sharing it.
- **Administrator:** manages user accounts and reviews the security logs.

### 1.5.2 Functions and Features

- **User account:** users can register, log in and log out.
- **Video upload:** the system accepts MP4, MOV and AVI files of up to 100 MB and 60 seconds.
- **Frame sampling:** the system selects 8, 16 or 32 frames from each video using uniform or random sampling.
- **Face detection and cropping:** faces in the sampled frames are detected with MTCNN and cropped using OpenCV.
- **Classification:** a fine-tuned EfficientNet model labels the video as real or fake with a confidence score.
- **Result dashboard:** shows the overall verdict, the fake-probability score of each sampled frame and the processing time.
- **History:** users can view their past results.
- **Admin panel:** user management and the security log.

### 1.5.3 Platform and Data

Table 1.1 summarises the platform and data used in this project.

**Table 1.1** Platform and data scope

| Item | Scope |
|---|---|
| Model development | Python, PyTorch and OpenCV, trained on Google Colab or a lab GPU |
| Back-end | FastAPI REST API with an SQLite database |
| Front-end | Web interface (HTML, CSS and JavaScript), tested on desktop Google Chrome |
| Deployment | Local or lab machine (prototype only) |
| Training and testing data | FaceForensics++ (c23), four manipulation methods |
| Compression testing | FaceForensics++ at c23 and c40 |
| Unseen-data testing | Celeb-DF (v2), not used in training |

### 1.5.4 Security Element

Security requirements are taken from OWASP ASVS 5.0, using all applicable Level 1 requirements and selected Level 2 requirements (OWASP Foundation, 2025a), and the OWASP API Security Top 10 (OWASP Foundation, 2023), and threats are identified with a STRIDE threat model. The security controls are:

- **Authentication:** passwords are hashed with bcrypt, and API access requires a valid session token.
- **Secure file upload:** a file-type allow-list, checks on actual file content, size and duration limits, random server-side filenames and storage outside the web root (OWASP Foundation, n.d.).
- **Resource protection:** rate limiting per user and a limit on concurrent processing jobs, addressing OWASP API4: Unrestricted Resource Consumption.
- **Input validation and error handling** that does not expose internal details.
- **Data protection:** uploaded videos are deleted after processing, in line with the Personal Data Protection Act 2010; HTTPS is used in the test environment.
- **Logging** of login attempts, uploads and rejected requests.
- **Security testing** with OWASP ZAP and manual tests following the OWASP Web Security Testing Guide.

### 1.5.5 Out of Scope

- Live video streams, webcam feeds and video calls.
- Audio deepfakes (voice cloning) and image-only fakes.
- Fully AI-generated videos produced by text-to-video models.
- Mobile applications and edge or IoT deployment.
- Cloud production deployment, scaling and service-level guarantees.
- Defending the model against adversarial attacks through adversarial training.
- Collecting real users' videos: testing uses public datasets only, and user acceptance testing uses consenting volunteers.

## 1.6 Significance of the Project

This project addresses a problem of growing national and organisational concern. With deepfake complaints in Malaysia rising more than eightfold between 2024 and mid-2026 (Bernama, 2026a) and online fraud losses reaching RM2.97 billion in 2025 (Zahiid, 2026), an accessible way to check suspicious videos can help individuals and organisations avoid being deceived. By giving users a confidence score and frame-level evidence rather than only a yes-or-no answer, the system also supports more informed judgement about whether a video can be trusted.

The project also contributes evidence to the research field. By comparing frame-sampling strategies in terms of both detection performance and processing time, it shows how much accuracy is lost or kept when fewer frames are analysed, an issue that has received limited systematic study (Serackis et al., 2026). By testing the model on compressed video and on an unseen dataset, it reports how the detector is likely to perform beyond its training data.

Finally, the project demonstrates a secure deployment pattern for machine learning detection services. Applying OWASP ASVS, the OWASP API Security Top 10 and a STRIDE threat model to a deepfake detection application shows how such tools can be protected against malicious uploads, resource exhaustion and misuse. The main beneficiaries are members of the public, journalists and organisations that need to verify video content, as well as students and developers who build similar AI-based services.

## 1.7 Overview of the Report

This report is organised into six chapters.

- **Chapter 1** introduces the project, its background, problem statement, aim, objectives, scope and significance.
- **Chapter 2** reviews previous work on deepfakes, detection techniques, frame sampling, face pre-processing, datasets, existing detection systems and the security of web applications, and identifies the research gap.
- **Chapter 3** describes the research methodology and development model, the project phases, the system design, the threat model and the evaluation plan.
- **Chapter 4** presents the development of the system, version by version.
- **Chapter 5** reports the findings of the functional, security, model and user acceptance tests, and assesses whether each objective was achieved.
- **Chapter 6** concludes the report, states the limitations of the project and recommends future work.

---

# CHAPTER 2: LITERATURE REVIEW

## 2.1 Introduction

This chapter reviews previous research related to the detection of deepfake videos and the secure deployment of detection systems. Section 2.2 defines deepfakes and explains how they are generated, and Section 2.3 discusses their use as a cybersecurity threat. Section 2.4 reviews detection techniques, including spatial and temporal models, frame-sampling strategies and face pre-processing. Section 2.5 examines the main challenges in detection: compression, generalisation to unseen data and adversarial attacks. Section 2.6 describes the datasets and evaluation metrics used in the field. Section 2.7 reviews existing detection systems and the security risks of web applications and machine learning interfaces, and Section 2.8 compares the tools and technologies used in previous work. Section 2.9 compares related studies and identifies the research gap, and Section 2.10 summarises the chapter.

## 2.2 Deepfakes

### 2.2.1 Definition

A deepfake is an image, video or audio recording that has been synthesised or manipulated with deep learning so that it appears to show a real person saying or doing something they did not (Nguyen et al., 2022). The term first appeared in 2017, when an online user shared face-swapped videos created with an autoencoder-based tool, and it has since been used for a broad range of AI-manipulated media (Nguyen et al., 2022; Wang et al., 2024). In the research literature, video deepfakes usually refer to manipulations of the human face, because the face carries identity and expression and is therefore the most useful target for deception (Rössler et al., 2019).

### 2.2.2 Types of Deepfakes

Facial video manipulations are commonly grouped into four types. **Face swapping** replaces the face of a person in a target video with the face of another person while keeping the target's head movement and expression; the Deepfakes and FaceSwap methods in FaceForensics++ belong to this group (Rössler et al., 2019). **Facial re-enactment** keeps the target's identity but transfers the expressions or mouth movements of a source actor onto it, as in Face2Face (Thies et al., 2016) and NeuralTextures (Rössler et al., 2019). **Attribute editing** changes specific facial attributes such as age, hair or skin while keeping the identity (Nguyen et al., 2022). Finally, **entire face or video synthesis** generates faces or whole scenes that do not belong to any real person (Wang et al., 2024). Face swapping and re-enactment are the most common in fraud, because they allow an attacker to impersonate a specific, trusted person (Amerini et al., 2025).

### 2.2.3 Deepfake Generation Techniques

Three families of generative models underlie most deepfakes. The earliest face-swapping tools use **autoencoders**: a shared encoder learns a compact representation of faces, and two decoders, one for each person, reconstruct the faces; swapping the decoders transfers one person's face onto the other's expression and pose (Nguyen et al., 2022). **Generative adversarial networks (GANs)** train a generator and a discriminator in competition, so that the generator learns to produce images the discriminator cannot distinguish from real ones (Goodfellow et al., 2014). GAN-based methods produce sharper results than plain autoencoders and are widely used to refine swapped faces (Nguyen et al., 2022). More recently, **diffusion models**, which learn to reverse a gradual noising process, have produced images of even higher quality and now underpin many text-to-image and text-to-video systems (Ho et al., 2020; Wang et al., 2024). Each generation of methods leaves fewer visible artefacts, which makes detection progressively harder and means that a detector trained on older methods may not recognise newer ones (Wang et al., 2024).

## 2.3 Deepfakes as a Cybersecurity Threat

Deepfakes extend traditional social engineering by allowing attackers to imitate not only the name or email of a trusted person but also their face and voice. Amerini et al. (2025) note that deepfakes are now used for fraud, extortion, identity theft and political disinformation, and that the falling cost of generation makes these attacks accessible to ordinary criminals. The most widely reported corporate case occurred in 2024, when an employee of the engineering firm Arup in Hong Kong joined a video conference in which the chief financial officer and other colleagues were all deepfakes, and subsequently transferred about US$25 million to the attackers (Prakash, 2024). The case shows that a live video call, long treated as strong proof of identity, can no longer be trusted on its own.

Malaysia is experiencing the same threat. Public complaints about deepfake content rose from 917 in 2024 to 3,612 in 2025, and to 7,967 by 15 June 2026, more than an eightfold increase (Bernama, 2026a). The Royal Malaysia Police were investigating 454 fraud cases involving deepfake technology between January and August 2024, with losses of about RM2.72 million (Bernama, 2024). These cases sit within a wider rise in online fraud, which rose from 35,368 cases in 2024 to 66,204 cases in 2025, with losses of RM2.97 billion in 2025 (Zahiid, 2026). As of early 2025, Malaysia had no law that dealt specifically with deepfakes (Bernama, 2025). Since then, the Online Safety Act 2025 (Act 866) came into force on 1 January 2026 and requires licensed platforms to reduce harmful content, including AI-generated content. Parliament has also passed the Cybercrimes Bill 2026, which creates offences involving deepfakes (Bernama, 2026b), but in December 2026 it was not yet in force and was expected to be gazetted in the first quarter of 2027 (Bernama, 2026c). However, laws mainly act after harm has occurred, which places greater weight on technical measures such as automated detection.

Together, these studies and reports show that deepfakes have moved from a research curiosity to an active tool for financial crime. They also show that the main harm comes from impersonation of real, identifiable people, which is why face-based video detection remains a priority in the literature (Amerini et al., 2025; Wang et al., 2024).

## 2.4 Deepfake Detection Techniques

Deepfake detection methods can be grouped by the type of evidence they use. Spatial methods examine individual frames, temporal methods examine changes across frames, and both depend on how frames are selected and how faces are pre-processed. This section reviews each group in turn.

### 2.4.1 Spatial (Frame-Level) Methods

Spatial methods classify each frame independently and then combine the frame results into a video-level decision. Afchar et al. (2018) proposed MesoNet, a compact CNN with few parameters that focuses on the mesoscopic properties of images, the level of detail between fine noise and the overall image content. Its small size makes it fast, but its accuracy falls on high-quality and compressed fakes (Li et al., 2020). Li and Lyu (2019) took a more targeted approach: because early deepfake tools generate faces at a fixed resolution and then warp them to fit the target, the resulting resolution mismatch leaves warping artefacts that a CNN can learn to detect. This method can be trained without real deepfake examples, but it depends on an artefact that newer generators reduce.

In contrast to these specialised designs, later studies found that general-purpose image classification backbones work very well when trained on large datasets. Rössler et al. (2019) showed that XceptionNet (Chollet, 2017) outperformed hand-crafted and earlier learning-based detectors on FaceForensics++. Yan et al. (2023) confirmed this in DeepfakeBench, a unified benchmark of 15 detectors and nine datasets, where simple backbones such as Xception and EfficientNet-B4 were competitive with more complex, purpose-built detectors. EfficientNet is attractive in this context because its compound scaling of network depth, width and input resolution gives high accuracy with relatively few parameters (Tan & Le, 2019). However, frame-level methods ignore motion and timing, so they cannot detect inconsistencies that only appear across frames (Wang et al., 2024).

### 2.4.2 Temporal and Spatio-Temporal Methods

Temporal methods address this weakness by modelling how a face changes over a sequence of frames. A common design extracts spatial features from each frame with a CNN and passes them to a recurrent network or attention mechanism that learns the temporal pattern (Wang et al., 2024). Alrawahneh et al. (2026) followed this design, combining a ResNeXt50 feature extractor with a bidirectional LSTM and multi-head attention. They introduced an additional training loss, ASTAR, that keeps the model's attention stable from frame to frame unless the visual content actually changes, which improved both robustness and explainability. Using 30 frames per video, their model achieved AUC scores of 100% on FaceForensics++, 99.92% on DFDC and 99.97% on Celeb-DF in intra-dataset tests, and 93.83% on DFDC and 94.60% on Celeb-DF when trained on FaceForensics++ only.

These gains come at a cost. The model of Alrawahneh et al. (2026) has about 92.2 million parameters and needs about 205 ms per 30-frame sequence on an NVIDIA Tesla T4 GPU, and the authors identify lighter deployment, for example on edge devices or in a browser, as future work. Spatio-temporal methods therefore tend to improve accuracy and generalisation over frame-level methods, but they are heavier and slower, which matters for an application that must return results to users within a reasonable time (Wang et al., 2024).

### 2.4.3 Frame Sampling and Efficiency

Because a short video contains hundreds or thousands of frames, nearly all detectors analyse only a subset of them. The way this subset is chosen is usually treated as an implementation detail rather than a research question. Common choices include a fixed number of frames sampled uniformly across the video, a random sample, or the first N frames (Yan et al., 2023). Alrawahneh et al. (2026), for example, extracted 30 frames per video using uniform or random sampling, while DeepfakeBench uses a fixed number of frames per video for all detectors to allow fair comparison (Yan et al., 2023).

Serackis et al. (2026) are among the few to study frame selection directly. They kept four pre-trained detectors fixed (SBI, FSBI, GenConViT and GenD) and compared 12 frame-selection strategies, from simple temporal and quality-based rules to landmark-aware policies, at budgets of 2, 4, 8, 16 and 32 frames, measuring both accuracy and runtime. They concluded that the best strategy depends on the detector, so frame selection should not be treated as a universal pre-processing step chosen independently of the model. Han et al. (2026) similarly found that training their detector on all frames rather than eight sampled frames per video raised the average AUC from 77.61% to 81.41%, and argued that sparse sampling can miss short-lived artefacts, although dense sampling is far more computationally expensive. Taken together, these studies suggest that frame sampling affects both accuracy and cost, but few works report this trade-off for a complete, deployed detection pipeline.

### 2.4.4 Face Detection and Pre-processing

Most video detectors do not classify whole frames. Instead, they first locate the face, crop it and resize it to the input size of the classifier, so that the model focuses on the region where manipulation occurs (Rössler et al., 2019; Yan et al., 2023). The face detector used for this step involves a trade-off between accuracy and speed. MTCNN uses a cascade of three CNNs that refine face candidates from coarse to fine and also predicts five facial landmarks for alignment (Zhang et al., 2016). It is accurate, fast enough for many applications and widely used in deepfake pipelines. RetinaFace is a single-stage detector that predicts face boxes, five landmarks and dense 3D face information, and it achieved state-of-the-art accuracy on the hard subset of the WIDER FACE benchmark (Deng et al., 2020), but it is heavier than MTCNN. At the other extreme, BlazeFace is a very lightweight detector designed to run in under a millisecond on mobile GPUs, trading some accuracy for speed (Bazarevsky et al., 2019).

Pre-processing choices also affect detection results. Le et al. (2023) found that resizing whole frames instead of cropping the face lowered detector accuracy. Yan et al. (2023) recommend enlarging the detected face box by a margin of 1.3 before cropping, because too large a crop lets the model learn the background, while too small a crop removes useful facial information. Charitidis et al. (2020) showed that false face detections add noise to training data, and compared ways of combining frame-level scores into a single video verdict, such as taking the mean, median or maximum. Alrawahneh et al. (2026) resized face frames to 224 × 224 pixels using OpenCV. These studies show that face detection, cropping and score aggregation are design decisions that change both accuracy and processing time, yet they are rarely evaluated as part of the total cost of a deployed tool.

## 2.5 Challenges in Deepfake Detection

### 2.5.1 Compression and Social-Media Processing

Deepfakes usually reach their audience through social media and messaging platforms, which compress videos to reduce file size. Compression removes the fine details that many detectors rely on. Rössler et al. (2019) released FaceForensics++ at three quality levels, raw, light compression (c23) and heavy compression (c40), and showed that the binary detection accuracy of XceptionNet fell from 99.26% on raw video to 95.73% at c23 and 81.00% at c40. Le et al. (2023) similarly found that applying H.264 compression to raw videos reduced the accuracy of a pre-trained detector from 98% to 61.2%, because compression removes the high-frequency traces that detectors rely on. Newer studies attempt to make detectors robust to compression by emulating social-network processing during training. Montibeller et al. (2025), for example, estimated the compression and resizing settings of social platforms from fewer than 50 uploaded videos per resolution and used them to generate realistic training data, and found that detectors fine-tuned on these emulated videos performed comparably to those trained on genuinely shared videos. In general, the literature agrees that a detector must be tested at realistic compression levels before its accuracy can be trusted (Wang et al., 2024).

### 2.5.2 Generalisation to Unseen Datasets

A second challenge is that detectors often learn the specific artefacts of the manipulation methods in their training data rather than general signs of manipulation. When Li et al. (2020) released Celeb-DF, which contains higher-quality deepfakes with fewer visible artefacts, most detectors that performed well on earlier datasets achieved AUC scores below 70% on it. Wang et al. (2024) describe this lack of transferability as a central reliability problem, because in practice a detector will face fakes produced by methods it has never seen. DeepfakeBench also showed that cross-dataset performance is consistently lower than intra-dataset performance across nearly all detectors (Yan et al., 2023). Even the recent model of Alrawahneh et al. (2026) lost about five percentage points of AUC when tested on Celeb-DF after training on FaceForensics++, and the authors acknowledge that training on a single source and the absence of an identity-disjoint split limit their findings. Testing on at least one unseen dataset is therefore necessary to estimate how a detector will behave in real use.

### 2.5.3 Adversarial Attacks on Detectors

Deepfake detectors are machine learning models and can therefore be deliberately deceived. Hussain et al. (2021) showed that adding small, carefully computed perturbations to deepfake videos can cause state-of-the-art detectors to classify them as real, in both white-box settings, where the attacker knows the model, and black-box settings, where they do not. Importantly, these perturbations remained effective after video compression, so they could survive upload to real platforms. The National Institute of Standards and Technology (NIST, 2025) classifies such attacks as evasion attacks, alongside poisoning attacks, which corrupt training data, and privacy attacks, which extract information about a model or its training data. NIST also notes that defences such as adversarial training reduce, but do not remove, these risks. Consequently, a deployed detector should be treated as one part of a defended system rather than as a guarantee of authenticity.

## 2.6 Datasets and Evaluation Metrics

Public datasets allow detection methods to be trained and compared fairly. Table 2.1 compares the datasets most often used in the reviewed studies.

**Table 2.1** Comparison of deepfake video datasets

| Dataset | Year | Real / fake videos | Manipulation types | Compression levels | Access |
|---|---|---|---|---|---|
| FaceForensics++ (Rössler et al., 2019) | 2019 | 1,000 / 4,000 | Deepfakes, Face2Face, FaceSwap, NeuralTextures | Raw, c23, c40 | Request form |
| Celeb-DF v2 (Li et al., 2020) | 2020 | 890 (590 celebrity + 300 YouTube) / 5,639 | Improved face swap | Single quality | Request form |
| DFDC (Dolhansky et al., 2020) | 2020 | 23,654 / 104,500 (128,154 in total, from 3,426 paid actors) | Several face-swap and synthesis methods | Various, with added distortions | Public download (Kaggle) |

FaceForensics++ is the most widely used training dataset because it provides four manipulation methods at three compression levels from the same 1,000 source videos (Rössler et al., 2019). Celeb-DF was created to address the low visual quality of earlier datasets and is commonly used to test generalisation (Li et al., 2020). The DeepFake Detection Challenge (DFDC) dataset is the largest of the three and was recorded with paid, consenting actors in varied conditions (Dolhansky et al., 2020). DeepfakeBench provides a common pre-processing pipeline and evaluation protocol for these datasets so that results can be compared directly (Yan et al., 2023).

The reviewed studies evaluate detectors with several metrics. **Accuracy** is the proportion of videos classified correctly, but it can be misleading when real and fake classes are unbalanced. **Precision** is the proportion of videos flagged as fake that are actually fake, and **recall** is the proportion of fake videos that are detected; the **F1-score** is their harmonic mean. The **area under the receiver operating characteristic curve (AUC)** measures how well the model separates real and fake videos across all decision thresholds and is the most commonly reported metric (Yan et al., 2023). Studies concerned with deployment also report **inference time** and model size (Alrawahneh et al., 2026; Serackis et al., 2026).

## 2.7 Existing Detection Systems and Their Security

### 2.7.1 Existing Web-Based Detection Tools

Several recent studies have packaged deepfake detectors as applications for end users, most of them web-based. Hamza and Abdallah (2026) developed an EfficientNetB0-based detector trained on FaceForensics++ and Celeb-DF and served it through a Flask REST API, reporting 84.2% accuracy in one cross-dataset setting; however, the system analyses single images rather than videos. In Malaysia, Chua et al. (2026) developed Fakeseeker, a desktop forensic tool that analyses uploaded and live-streamed media with a fine-tuned EfficientNet-B0, which they chose after comparing it with B1 and B2, and reported an AUC of 0.9996 after training on Celeb-DF, FaceForensics++ and DFDC. Chikkanna et al. (2025) proposed a hybrid framework that combines MTCNN face detection, EfficientNet-B0 features and an LSTM temporal model behind a web interface and reported 97.9% accuracy, while Upkare et al. (2026) presented DeepFakeGuard, a website built on EfficientNet-B0 that achieved 97% accuracy and an F1-score of 0.97 on DFDC.

These systems show that EfficientNet-based detectors are a practical choice for deployment. However, they report mainly detection accuracy. Only Chikkanna et al. (2025) describe how frames are selected, taking one frame from each of several equal segments of the video, and none reports how long a complete video takes to process; Hamza and Abdallah (2026) report response times for single images only. None of the four describes authentication, upload validation or rate limiting, and only Upkare et al. (2026) briefly note that attackers could study a detector in order to evade it.

### 2.7.2 Security Risks of Web Applications and Machine Learning APIs

A detection tool offered online is exposed to the same threats as any web application. The OWASP Top 10:2025 lists the most critical web application security risks, with broken access control and security misconfiguration at the top, followed by software supply chain failures, a new category in this edition (OWASP Foundation, 2025b). Because detection services are usually built as REST APIs, the OWASP API Security Top 10 (OWASP Foundation, 2023) is also relevant. It includes broken authentication (API2) and unrestricted resource consumption (API4), the latter being especially important for a service that accepts large video files and runs expensive model inference on them.

File upload is a particular risk. The OWASP File Upload Cheat Sheet recommends allow-listing file extensions, validating the actual file content rather than trusting the declared type, limiting file size, renaming files with random server-generated names, storing them outside the web root and allowing uploads only to authenticated users (OWASP Foundation, n.d.). To turn such guidance into testable requirements, the OWASP Application Security Verification Standard (ASVS) 5.0 provides a list of security requirements organised into three levels of increasing rigour (OWASP Foundation, 2025a). For the model itself, NIST (2025) provides a taxonomy of attacks on machine learning systems and corresponding mitigations. These standards together give a recognised basis for securing a detection application, but the deepfake detection literature reviewed above rarely applies them.

## 2.8 Tools and Technologies

Table 2.2 compares the main technologies used in the reviewed studies.

**Table 2.2** Comparison of tools and technologies used in previous studies

| Component | Options used in literature | Strengths | Weaknesses |
|---|---|---|---|
| Classifier backbone | Xception (Chollet, 2017); EfficientNet (Tan & Le, 2019); ResNeXt50 + BiLSTM (Alrawahneh et al., 2026) | Xception and EfficientNet are strong, well-tested baselines (Yan et al., 2023); EfficientNet achieves high accuracy with few parameters | Spatio-temporal models are more accurate across datasets but much heavier |
| Face detector | MTCNN (Zhang et al., 2016); RetinaFace (Deng et al., 2020); BlazeFace (Bazarevsky et al., 2019) | MTCNN balances accuracy and speed; RetinaFace is most accurate; BlazeFace is fastest | RetinaFace is heavier; BlazeFace is less accurate on difficult faces |
| Video processing | OpenCV (Alrawahneh et al., 2026) | Free, mature library for frame extraction and image processing | None significant for this task |
| Deep learning framework | PyTorch (Alrawahneh et al., 2026; Yan et al., 2023); TensorFlow/Keras (Afchar et al., 2018) | PyTorch is used by DeepfakeBench, giving ready-made baselines | — |
| Web back-end | Flask (Hamza & Abdallah, 2026); FastAPI (Ramírez, n.d.) | Flask is simple and widely used; FastAPI supports asynchronous requests and automatic input validation | Flask needs extra libraries for validation and asynchronous processing |

## 2.9 Comparison of Related Work and Research Gap

Table 2.3 compares the key studies reviewed in this chapter.

**Table 2.3** Comparison of related deepfake detection studies

| Study (year) | Method | Dataset | Frame sampling | Key result | Deployed as app? | App security addressed? | Limitation |
|---|---|---|---|---|---|---|---|
| Afchar et al. (2018) | MesoNet compact CNN | Own dataset, FaceForensics | Per frame | Fast, few parameters | No | No | Weak on high-quality and compressed fakes (Li et al., 2020) |
| Li & Lyu (2019) | CNN on face-warping artefacts | UADFV, DeepfakeTIMIT | Per frame | No fake training data needed | No | No | Relies on artefacts newer generators reduce |
| Rössler et al. (2019) | XceptionNet; FaceForensics++ benchmark | FaceForensics++ | Per frame | 99.26% raw, 81.00% at c40 | No | No | Large drop on compressed video |
| Li et al. (2020) | Celeb-DF dataset; evaluation of existing detectors | Celeb-DF | Per frame | Most detectors below 70% AUC | No | No | Exposes poor generalisation |
| Hussain et al. (2021) | Adversarial attacks on detectors | FaceForensics++ | Per frame | Attacks fool detectors, survive compression | No | Model attack only | Defences not fully addressed |
| Yan et al. (2023) | DeepfakeBench, 15 detectors | 9 datasets | Fixed frames per video | Simple backbones competitive; cross-dataset drop | No | No | Benchmark, not a tool |
| Le et al. (2023) | Analysis of detector failure | Multiple | Varied | Cropping and compression change accuracy | No | No | Analysis only |
| Alrawahneh et al. (2026) | ResNeXt50 + BiLSTM + attention, ASTAR loss | FF++, DFDC, Celeb-DF | 30 frames, uniform or random | Cross-dataset AUC 94.60% (Celeb-DF) | No | No | 92M parameters, 205 ms per sequence; single-source training |
| Serackis et al. (2026) | 12 frame-selection strategies, 4 fixed pre-trained detectors | Celeb-DF v2, Celeb-DF++, FF++ (300 videos; 1,180 in a validation run) | 2–32 frames | Best strategy depends on the detector | No | No | Detectors not retrained; no deployed application |
| Hamza & Abdallah (2026); Chua et al. (2026); Chikkanna et al. (2025); Upkare et al. (2026) | EfficientNet-B0, some with MTCNN and LSTM | FF++, Celeb-DF, DFDC | Mostly not reported | Accuracy 84.2%–97.9%; AUC 0.9996 (Chua et al.) | Yes | No | Security and processing cost rarely reported |

### 2.9.1 Research Gap

The reviewed literature shows that deepfake detection has advanced considerably. CNN backbones such as Xception and EfficientNet achieve high accuracy on benchmark datasets (Rössler et al., 2019; Yan et al., 2023), spatio-temporal models improve generalisation to unseen data (Alrawahneh et al., 2026), and several studies have packaged EfficientNet-based detectors as web applications. Research has also clearly identified the main weaknesses of current detectors: reduced accuracy on compressed video (Le et al., 2023; Rössler et al., 2019), poor transfer to unseen datasets (Li et al., 2020; Wang et al., 2024) and vulnerability to adversarial inputs (Hussain et al., 2021).

However, several issues remain under-explored. First, frame sampling is usually fixed as an implementation detail, and only a few studies measure how the sampling strategy and number of frames affect both accuracy and processing time (Serackis et al., 2026). Second, the cost of the complete pipeline, including face detection and cropping, is rarely reported for a deployed tool. Third, existing web-based detection tools focus on model accuracy and seldom apply recognised application security standards such as OWASP ASVS, the OWASP API Security Top 10 or a structured threat model, even though such tools accept untrusted video uploads and run expensive computation on them (OWASP Foundation, 2023, 2025a).

This project addresses these gaps by developing a deepfake detection web application that combines an EfficientNet classifier with MTCNN face cropping and compares uniform and random frame-sampling strategies at different frame budgets in terms of both AUC and processing time per video. The detector is evaluated on compressed video and on Celeb-DF as an unseen dataset. The application is secured and tested against OWASP ASVS 5.0 (Level 1 and selected Level 2 requirements) and the OWASP API Security Top 10, with threats identified through a STRIDE threat model.

## 2.10 Summary

This chapter reviewed the literature on deepfakes, their use in fraud and social engineering, and the techniques used to detect them. Spatial CNN models provide strong and efficient baselines, while spatio-temporal models improve generalisation at a higher computational cost. Frame sampling and face pre-processing were shown to affect both accuracy and processing time, although they are rarely evaluated together. The main challenges identified were compression, generalisation to unseen datasets and adversarial attacks. Existing web-based detection tools report accuracy but give little attention to processing cost or to their own security. The next chapter describes the methodology used to develop and evaluate a system that addresses these gaps.

---

# REFERENCES (for Chapters 1 and 2)

Arrange alphabetically in the final reference list. Use a hanging indent in Word.

Afchar, D., Nozick, V., Yamagishi, J., & Echizen, I. (2018). MesoNet: A compact facial video forgery detection network. In *2018 IEEE International Workshop on Information Forensics and Security (WIFS)* (pp. 1–7). IEEE. https://doi.org/10.1109/WIFS.2018.8630761

Alrawahneh, A. A.-M., Sheikh Abdullah, S. N. H., Abdul Wahab, A. N., Taylor, S. K., Nik Ab. Rahim, N. R., & Kok, V. J. (2026). A novel temporal attention regularization loss for robust and explainable deepfake detection. *Discover Artificial Intelligence, 6*, Article 1399. https://doi.org/10.1007/s44163-026-01784-1

Amerini, I., Barni, M., Battiato, S., Bestagini, P., Boato, G., Bruni, V., Caldelli, R., De Natale, F., De Nicola, R., Guarnera, L., Mandelli, S., Majid, T., Marcialis, G. L., Micheletto, M., Montibeller, A., Orrù, G., Ortis, A., Perazzo, P., Puglisi, G., . . . Vitulano, D. (2025). Deepfake media forensics: Status and future challenges. *Journal of Imaging, 11*(3), Article 73. https://doi.org/10.3390/jimaging11030073

Bazarevsky, V., Kartynnik, Y., Vakunov, A., Raveendran, K., & Grundmann, M. (2019). *BlazeFace: Sub-millisecond neural face detection on mobile GPUs* [Paper presentation]. CVPR Workshop on Computer Vision for Augmented and Virtual Reality, Long Beach, CA, United States. https://arxiv.org/abs/1907.05047

Bernama. (2024, August 28). *454 cases of deepfake scams under investigation – CCID director*. https://www.bernama.com/en/news.php?id=2334316

Bernama. (2025, February 20). *Can you distinguish between reality and deepfake?* https://bernama.com/en/news.php?id=2394394

Bernama. (2026a, June 30). *Over 11,600 deepfake content taken down since 2024 – Teo*. https://www.bernama.com/en/general/news.php?id=2574842

Bernama. (2026b, July 1). *Dewan Rakyat approves Cybercrimes Bill 2026*. https://www.bernama.com/en/general/news.php?id=2575501

Bernama. (2026c, December 9). *Cybercrimes Bill 2026 expected to be gazetted in Q1 next year – Zahid*. https://www.bernama.com/en/general/news.php?id=2646071

Charitidis, P., Kordopatis-Zilos, G., Papadopoulos, S., & Kompatsiaris, I. (2020). *Investigating the impact of pre-processing and prediction aggregation on the DeepFake detection task* (arXiv:2006.07084). arXiv. https://arxiv.org/abs/2006.07084

Chikkanna, S., Mrutyunjaya, C., Manjappa, R., Lakshmanagowda, C. M., Venkatesh, R. T., & Murthy, S. G. (2025). A hybrid deep learning framework for multimodal DeepFake detection. *International Journal of Safety and Security Engineering, 15*(10), 1995–2004. https://doi.org/10.18280/ijsse.151002

Chollet, F. (2017). Xception: Deep learning with depthwise separable convolutions. In *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition* (pp. 1251–1258).

Chua, K. Z., Ab Rahman, N. H., Cahyani, N. D. W., & Mohsen, M. S. (2026). Enhancing digital evidence analysis: Fakeseeker for real-time deepfake detector using EfficientNet. *Journal of Soft Computing and Data Mining, 7*(1), 37–54. https://doi.org/10.30880/jscdm.2026.07.01.004

Deng, J., Guo, J., Ververas, E., Kotsia, I., & Zafeiriou, S. (2020). RetinaFace: Single-shot multi-level face localisation in the wild. In *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition* (pp. 5202–5211).

Dolhansky, B., Bitton, J., Pflaum, B., Lu, J., Howes, R., Wang, M., & Canton Ferrer, C. (2020). *The DeepFake Detection Challenge (DFDC) dataset* (arXiv:2006.07397). arXiv. https://arxiv.org/abs/2006.07397

Goodfellow, I., Pouget-Abadie, J., Mirza, M., Xu, B., Warde-Farley, D., Ozair, S., Courville, A., & Bengio, Y. (2014). Generative adversarial nets. In *Advances in Neural Information Processing Systems* (Vol. 27).

Hamza, M., & Abdallah, M. (2026). EfficientNetB0-based deepfake image detection: A transfer-learning framework for robust and deployable media verification. *International Journal of Advanced Computer Science and Applications, 17*(9). https://doi.org/10.14569/IJACSA.2026.01709103

Han, H., Wang, S., Zhao, Y., Yao, T., & Ding, S. (2026). VRAG-DFD: Verifiable retrieval-augmentation for MLLM-based deepfake detection. In *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition Findings (CVPR Findings)*. https://arxiv.org/abs/2604.13660

Ho, J., Jain, A., & Abbeel, P. (2020). Denoising diffusion probabilistic models. In *Advances in Neural Information Processing Systems* (Vol. 33, pp. 6840–6851).

Hussain, S., Neekhara, P., Jere, M., Koushanfar, F., & McAuley, J. (2021). Adversarial deepfakes: Evaluating vulnerability of deepfake detectors to adversarial examples. In *Proceedings of the IEEE/CVF Winter Conference on Applications of Computer Vision* (pp. 3348–3357).

Le, B., Tariq, S., Abuadbba, A., Moore, K., & Woo, S. S. (2023). Why do facial deepfake detectors fail? In *Proceedings of the 2nd Workshop on Security Implications of Deepfakes and Cheapfakes (WDC '23)*. ACM.

Li, Y., & Lyu, S. (2019). Exposing DeepFake videos by detecting face warping artifacts. In *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops*.

Li, Y., Yang, X., Sun, P., Qi, H., & Lyu, S. (2020). Celeb-DF: A large-scale challenging dataset for DeepFake forensics. In *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition* (pp. 3207–3216).

Montibeller, A., Shullani, D., Baracchi, D., Piva, A., & Boato, G. (2025). Bridging the gap: A framework for real-world video deepfake detection via social network compression emulation. In *Proceedings of the 1st Deepfake Forensics Workshop (DFF '25)*. ACM. https://doi.org/10.1145/3746265.3759670

National Institute of Standards and Technology. (2025). *Adversarial machine learning: A taxonomy and terminology of attacks and mitigations* (NIST AI 100-2e2025). https://csrc.nist.gov/pubs/ai/100/2/e2025/final

Nguyen, T. T., Nguyen, Q. V. H., Nguyen, D. T., Nguyen, D. T., Huynh-The, T., Nahavandi, S., Nguyen, T. T., Pham, Q.-V., & Nguyen, C. M. (2022). Deep learning for deepfakes creation and detection: A survey. *Computer Vision and Image Understanding, 223*, Article 103525. https://doi.org/10.1016/j.cviu.2022.103525

Online Safety Act 2025 (Act 866) (Malaysia).

OWASP Foundation. (n.d.). *File upload cheat sheet*. OWASP Cheat Sheet Series. Retrieved December 7, 2026, from https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html

OWASP Foundation. (2023). *OWASP API Security Top 10 – 2023*. https://owasp.org/www-project-api-security/

OWASP Foundation. (2025a). *OWASP Application Security Verification Standard* (Version 5.0.0). https://owasp.org/www-project-application-security-verification-standard/

OWASP Foundation. (2025b). *OWASP Top 10:2025*. https://owasp.org/Top10/2025/

Prakash, P. (2024, May 17). A deepfake 'CFO' tricked the British design firm behind the Sydney Opera House in $25 million scam. *Fortune*. https://fortune.com/europe/2024/05/17/arup-deepfake-fraud-scam-victim-hong-kong-25-million-cfo/

Ramírez, S. (n.d.). *FastAPI* [Computer software documentation]. Retrieved December 9, 2026, from https://fastapi.tiangolo.com/

Rössler, A., Cozzolino, D., Verdoliva, L., Riess, C., Thies, J., & Nießner, M. (2019). FaceForensics++: Learning to detect manipulated facial images. In *Proceedings of the IEEE/CVF International Conference on Computer Vision* (pp. 1–11). https://doi.org/10.1109/ICCV.2019.00009

Serackis, A., Jankauskas, M., Grubinskienė, A., & Abromavičius, V. (2026). Frame selection strategies for video deepfake detection: Benchmarking accuracy and runtime trade-offs. *Applied Sciences, 16*(11), Article 5364. https://doi.org/10.3390/app16115364

Tan, M., & Le, Q. V. (2019). EfficientNet: Rethinking model scaling for convolutional neural networks. In *Proceedings of the 36th International Conference on Machine Learning* (Vol. 97, pp. 6105–6114). PMLR.

Thies, J., Zollhöfer, M., Stamminger, M., Theobalt, C., & Nießner, M. (2016). Face2Face: Real-time face capture and reenactment of RGB videos. In *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition* (pp. 2387–2395).

Upkare, M., Gogawale, T., Hadoltikar, V., Gurao, O., Hajari, V., & Goski, S. (2026). DeepFakeGuard: A deepfake detection website using machine learning. In *Proceedings of the International Conference on Sustainable Innovation with Artificial Intelligence and Machine Learning 2025 (ICSIAIML 2025)* (pp. 626–640). Atlantis Press. https://doi.org/10.2991/978-94-6463-948-3_44

Wang, T., Liao, X., Chow, K. P., Lin, X., & Wang, Y. (2024). Deepfake detection: A comprehensive survey from the reliability perspective. *ACM Computing Surveys, 57*(3). https://doi.org/10.1145/3699710

Yan, Z., Zhang, Y., Yuan, X., Lyu, S., & Wu, B. (2023). DeepfakeBench: A comprehensive benchmark of deepfake detection. In *Advances in Neural Information Processing Systems* (Vol. 36).

Zahiid, S. J. (2026, November 17). Malaysians lost RM6.95b to online scams since 2023, Home Ministry says. *Malay Mail*. https://www.malaymail.com/news/malaysia/2026/11/17/malaysians-lost-rm695b-to-online-scams-since-2023-home-ministry-says/243564

Zhang, K., Zhang, Z., Li, Z., & Qiao, Y. (2016). Joint face detection and alignment using multitask cascaded convolutional networks. *IEEE Signal Processing Letters, 23*(10), 1499–1503. https://doi.org/10.1109/LSP.2016.2603342

