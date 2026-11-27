<div align="center">

<img src="assets/hero.svg" width="100%" alt="Sannia Shumile: AI/ML Engineer, AI Automation Engineer, Computer Vision. I train vision models and wire AI into the workflows businesses run on." />

<p>
  <a href="mailto:sanniashumile@gmail.com"><img src="assets/btn-email.svg" height="40" alt="Email me" /></a>
  <a href="https://github.com/sanniashumile?tab=repositories"><img src="assets/btn-github.svg" height="40" alt="GitHub repositories" /></a>
  <a href="https://instagram.com/sannia__shumile"><img src="assets/btn-instagram.svg" height="40" alt="Instagram" /></a>
  &nbsp;&nbsp;
  <a href="#projects"><img src="assets/nav-projects.svg" height="40" alt="Jump to projects" /></a>
  <a href="#toolkit"><img src="assets/nav-toolkit.svg" height="40" alt="Jump to toolkit" /></a>
  <a href="#github-activity"><img src="assets/nav-activity.svg" height="40" alt="Jump to GitHub activity" /></a>
</p>

</div>

## About

I'm an AI engineer based in Islamabad. My work covers two connected sides of AI, and my focus is on solutions that are technically sound and genuinely useful.

<table>
  <tr>
    <th width="50%">🩷 Models and computer vision</th>
    <th width="50%">💙 AI automation</th>
  </tr>
  <tr>
    <td valign="top">I train and evaluate deep learning models: CNN classifiers that run on Android devices, and U-Net image enhancement that works directly on RAW sensor data.</td>
    <td valign="top">I design systems that put AI to work: customer segmentation, claim review, issue triage, client follow-ups and business reporting with Make.com, n8n and Zapier.</td>
  </tr>
</table>

## Impact

<img src="assets/impact.svg" width="100%" alt="Vision and ML: 2 vision projects, 3 on-device CNN models, 35 skin condition classes, 2 app languages. AI automation: 5 systems, 26 documented workflows, 18 tools in project stacks, 3 automation platforms." />

<div align="center"><br /><img src="assets/divider.svg" width="100%" alt="" /></div>

## Projects

Open any project to see how it works. 🩷 marks computer vision and ML, 💙 marks AI automation.

<details open>
<summary><b>🩷 DermAI</b>: on-device skin analysis app for Android (2026)</summary>
<br />

An Android app that runs three separately trained CNN models on the phone, with no cloud dependency needed for inference.

- **Three scan types:** mole and lesion screening, general skin condition classification, and cosmetic skin analysis
- **Skin tone estimation:** Fitzpatrick type calculated from photo colour data with the ITA° (Individual Typology Angle) formula
- **Structured guidance:** symptoms, precautions, care tips and urgency level across 35 condition classes
- **Product details:** English and Urdu with runtime switching, light and dark themes, PDF report export

```mermaid
flowchart LR
    A([Camera photo]) --> B{Scan type}
    B --> C[Mole check CNN]
    B --> D[General skin CNN]
    B --> E[Cosmetic CNN]
    C --> F[Symptoms, care tips and urgency]
    D --> F
    E --> F
    A --> G[ITA° skin tone estimate]
    G --> F
    F --> H([PDF report])
    classDef pink fill:#FFE6F1,stroke:#D6246E,stroke-width:2px,color:#1C1A4A
    classDef blue fill:#E3EEFF,stroke:#1F5BD8,stroke-width:2px,color:#1C1A4A
    class A,B,C,D,E,G pink
    class F,H blue
```

**Stack:** `Kotlin` `Jetpack Compose` `Material 3` `TensorFlow Lite / LiteRT` `Android`

[View the code](https://github.com/sanniashumile/SkinAI)

> DermAI is an educational screening tool. It is not a medical diagnosis.

</details>

<details>
<summary><b>🩷 Learning to See in the Dark</b>: low-light RAW image enhancement (2025, team of four)</summary>
<br />

A PyTorch reimplementation of the CVPR 2018 SID paper. A U-Net turns extremely low-light RAW sensor images into well-exposed images.

- **RAW preprocessing:** black-level correction, normalisation, and Bayer-pattern packing into 4 channels
- **Model:** U-Net encoder-decoder with skip connections and sub-pixel output
- **Evaluation:** PSNR and SSIM against long-exposure references on the Sony SID dataset

```mermaid
flowchart LR
    A([Short-exposure RAW]) --> B[Black level and normalise]
    B --> C[Pack Bayer into 4 channels]
    C --> D[U-Net]
    D --> E([Enhanced RGB image])
    E --> F[PSNR and SSIM]
    G([Long-exposure reference]) --> F
    classDef pink fill:#FFE6F1,stroke:#D6246E,stroke-width:2px,color:#1C1A4A
    classDef blue fill:#E3EEFF,stroke:#1F5BD8,stroke-width:2px,color:#1C1A4A
    class A,B,C,D pink
    class E,F,G blue
```

**Stack:** `Python` `PyTorch` `U-Net` `RAW imaging`

[View the team repository](https://github.com/SpunkySam-cyber/Low-light-image-enhancement-using-Unet-architecture)

</details>

<details>
<summary><b>💙 AI Warehouse Management System</b>: 7 workflows (2026)</summary>
<br />

Warehouse automation built entirely in Make.com and tested through Postman, with no frontend.

- Inventory intake, stock monitoring and scheduled audits
- AI demand forecasting and reorder prioritisation with Groq / Gemini
- Automated purchase requests, supplier notifications and analytics reports

```mermaid
flowchart LR
    A([Postman request]) --> B[Inventory intake]
    B --> C[(Airtable)]
    C --> D[Stock monitoring]
    D --> E[AI inventory analysis]
    E --> F[Purchase request]
    F --> G([Supplier notification])
    C --> H[Scheduled audit]
    C --> I([Weekly KPI report])
    classDef pink fill:#FFE6F1,stroke:#D6246E,stroke-width:2px,color:#1C1A4A
    classDef blue fill:#E3EEFF,stroke:#1F5BD8,stroke-width:2px,color:#1C1A4A
    class E pink
    class A,B,C,D,F,G,H,I blue
```

**Stack:** `Make.com` `Airtable` `Groq / Gemini` `Postman` `Google Sheets` `Google Drive` `Gmail` `Slack / Discord`

**Live scenarios:** [Intake](https://eu1.make.com/public/shared-scenario/v7Qr5gMSPvR/workflow-1-inventory-intake) | [Stock monitoring](https://eu1.make.com/public/shared-scenario/wFIWRCjG8jl/workflow-2-stock-monitoring) | [AI analysis](https://eu1.make.com/public/shared-scenario/zh6Uuttz99w/workflow-3-ai-inventory-analysis) | [Purchase requests](https://eu1.make.com/public/shared-scenario/RbSRIjZrBkc/workflow-4-purchase-request-automation) | [Suppliers](https://eu1.make.com/public/shared-scenario/A44ebmfgt95/workflow-5-supplier-notification) | [Audit](https://eu1.make.com/public/shared-scenario/h1CgGfIm4H5/workflow-6-scheduled-inventory-audit) | [Reporting](https://eu1.make.com/public/shared-scenario/b83ZT7zNNlq/workflow-7-analytics-reporting)

[View the repository](https://github.com/sanniashumile/ai-warehouse-management-system)

</details>

<details>
<summary><b>💙 Shopify AI Customer and Order Intelligence</b>: 6 workflows (2026)</summary>
<br />

An end-to-end customer intelligence pipeline connecting Shopify, Airtable and AI models through Make.com and Zapier.

- AI segmentation into VIP, Returning, New and High Risk, with lifecycle emails sent through Gmail
- Abandoned cart recovery that checks for a completed purchase before following up
- Weekly business report covering revenue, segments and cart recovery
- Error handling with Discord notifications so failures do not go unnoticed

```mermaid
flowchart LR
    A([Shopify order or cart]) --> B[Zapier]
    B --> C[Make.com webhook]
    C --> D[(Airtable)]
    D --> E[AI segmentation]
    E --> F([Lifecycle email])
    E --> G([VIP alert in Slack])
    D --> H[Cart recovery check]
    H --> I([Recovery email])
    D --> J([Weekly report])
    classDef pink fill:#FFE6F1,stroke:#D6246E,stroke-width:2px,color:#1C1A4A
    classDef blue fill:#E3EEFF,stroke:#1F5BD8,stroke-width:2px,color:#1C1A4A
    class E pink
    class A,B,C,D,F,G,H,I,J blue
```

**Stack:** `Shopify` `Zapier` `Make.com` `Airtable` `Groq / OpenAI` `Gmail` `Slack` `Discord`

**Live scenarios:** [Order intake](https://eu1.make.com/public/shared-scenario/k2ICRzDW5HF/workflow-1-order-intake) | [Cart intake](https://eu1.make.com/public/shared-scenario/cWSfvSrQsaO/workflow-2-abandoned-cart-intake) | [Segmentation and emails](https://eu1.make.com/public/shared-scenario/SokPVsn4e2l/workflow-3-4-ai-segmentation-lifecyc) | [Cart recovery](https://eu1.make.com/public/shared-scenario/B6CfugOJCJk/workflow-5-abandoned-cart-recovery) | [Weekly report](https://eu1.make.com/public/shared-scenario/TCFGHtGM81E/workflow-6-weekly-business-report)

[View the repository](https://github.com/sanniashumile/shopify-ai-customer-order-intelligence)

</details>

<details>
<summary><b>💙 AI Insurance Claim Processing</b>: 6 workflows (2026)</summary>
<br />

A backend system covering the insurance claim lifecycle, tested through Postman with no frontend.

- Claim submission, OCR document processing with OCR.Space, and AI claim review with Groq
- Status management (Under Review, Approved, Rejected, Closed and more) with stakeholder notifications
- Scheduled follow-up reminders and weekly analytics

```mermaid
flowchart LR
    A([Claim submitted]) --> B[Make.com intake]
    B --> C[Documents in Drive]
    C --> D[OCR extraction]
    D --> E[AI claim review]
    E --> F[n8n status management]
    F --> G([Stakeholder notification])
    F --> H[Scheduled follow-up]
    F --> I([Weekly analytics])
    classDef pink fill:#FFE6F1,stroke:#D6246E,stroke-width:2px,color:#1C1A4A
    classDef blue fill:#E3EEFF,stroke:#1F5BD8,stroke-width:2px,color:#1C1A4A
    class D,E pink
    class A,B,C,F,G,H,I blue
```

**Stack:** `Make.com` `n8n` `Airtable` `Groq` `OCR.Space` `Google Drive` `Gmail` `Slack / Discord` `Postman`

**Live scenarios:** [Submission](https://eu1.make.com/public/shared-scenario/56xTk6fi2Kf/workflow-1-claim-submission) | [Document processing](https://eu1.make.com/public/shared-scenario/Tz472AAE3E7/workflow-2-document-processing) | [AI review](https://eu1.make.com/public/shared-scenario/5uA0nRS4Uy7/workflow-3-ai-claim-review)

[View the repository](https://github.com/sanniashumile/ai-insurance-claim-processing)

</details>

<details>
<summary><b>💙 AI Client Acquisition and Onboarding</b>: 4 workflows</summary>
<br />

A client lifecycle system that takes a lead from first inquiry to a won or lost outcome, tested through Postman.

- AI lead analysis, proposal email and reply classification (Interested, Negotiating, Rejected, Ready to Proceed)
- Automatic follow-ups, with a lead marked cold after repeated silence
- Google Calendar meeting scheduling and a weekly management report

```mermaid
flowchart LR
    A([New lead]) --> B[AI analysis]
    B --> C[Drive folder and Airtable]
    C --> D([Proposal email])
    D --> E{Reply?}
    E -->|Yes| F[AI classification]
    F -->|Ready| G([Calendar meeting])
    F -->|Other| H[Status update]
    E -->|No| I[Follow-ups]
    I --> J([Cold lead after 3])
    classDef pink fill:#FFE6F1,stroke:#D6246E,stroke-width:2px,color:#1C1A4A
    classDef blue fill:#E3EEFF,stroke:#1F5BD8,stroke-width:2px,color:#1C1A4A
    class B,F pink
    class A,C,D,E,G,H,I,J blue
```

**Stack:** `n8n` `Groq` `Airtable` `Gmail` `Google Drive` `Google Calendar` `Postman`

[View the repository](https://github.com/sanniashumile/ai-client-acquisition-onboarding)

</details>

<details>
<summary><b>💙 GitHub AI Issue Management</b>: 3 scenarios</summary>
<br />

Captures, classifies, prioritises, routes and tracks GitHub issues automatically.

- AI classification of category and priority with Groq / OpenAI
- Slack alerts for Critical issues and Notion tasks for High priority issues
- Status updates when issues close, plus a weekly report

```mermaid
flowchart LR
    A([New GitHub issue]) --> B[Zapier]
    B --> C[Make.com webhook]
    C --> D[(Airtable)]
    D --> E[AI category and priority]
    E -->|Critical| F([Slack alert])
    E -->|High| G([Notion task])
    D --> H([Weekly report])
    classDef pink fill:#FFE6F1,stroke:#D6246E,stroke-width:2px,color:#1C1A4A
    classDef blue fill:#E3EEFF,stroke:#1F5BD8,stroke-width:2px,color:#1C1A4A
    class E pink
    class A,B,C,D,F,G,H blue
```

**Stack:** `GitHub` `Zapier` `Make.com` `Airtable` `Groq / OpenAI` `Slack` `Notion`

**Live scenarios:** [Classify and log](https://eu1.make.com/public/shared-scenario/yQNE9oBdGsZ/issue-ingestion-classify-log) | [Close and update](https://eu1.make.com/public/shared-scenario/WPPcRoM7NKi/closed-issue-update-status) | [Weekly report](https://eu1.make.com/public/shared-scenario/DPMQhOVRBz2/weekly-issue-report)

[View the repository](https://github.com/sanniashumile/github-ai-issue-management)

</details>

<div align="center"><br /><img src="assets/divider.svg" width="100%" alt="" /></div>

## Toolkit

<table>
  <tr>
    <th align="left" width="24%">🩷 AI and machine learning</th>
    <td><code>Machine Learning</code> <code>Deep Learning</code> <code>ANN</code> <code>CNN</code> <code>Model Training and Evaluation</code></td>
  </tr>
  <tr>
    <th align="left">🩷 Computer vision</th>
    <td><code>Image Processing</code> <code>RAW Image Handling</code> <code>Denoising and Enhancement</code> <code>Image Classification</code> <code>Object Detection (YOLO, SSD)</code> <code>Semantic Segmentation</code> <code>Facial Recognition</code> <code>Preprocessing and Augmentation</code></td>
  </tr>
  <tr>
    <th align="left">💙 Languages</th>
    <td><code>Python (Advanced)</code> <code>Kotlin</code> <code>C++ (Basic)</code></td>
  </tr>
  <tr>
    <th align="left">💙 Frameworks and libraries</th>
    <td><code>TensorFlow</code> <code>TensorFlow Lite</code> <code>PyTorch</code> <code>Keras</code> <code>scikit-learn</code> <code>Pandas</code> <code>NumPy</code> <code>FastAPI</code> <code>Android Studio</code> <code>Jetpack Compose</code></td>
  </tr>
  <tr>
    <th align="left">💙 Automation and integration</th>
    <td><code>AI-Powered Process Automation</code> <code>n8n</code> <code>Make.com</code> <code>Zapier</code> <code>Airtable</code> <code>Shopify API</code> <code>Webhooks</code> <code>Groq</code> <code>OpenAI</code> <code>Gmail</code> <code>Discord</code></td>
  </tr>
</table>

<br />

<img src="assets/tool-matrix.svg" width="100%" alt="Tool usage across five automation projects. Airtable and Groq 5 of 5; Make.com, Gmail and Slack 4 of 5; Postman, Google Drive and Discord 3 of 5; Zapier, n8n and OpenAI 2 of 5." />

## GitHub activity

<a href="https://github.com/sanniashumile">
  <img src="assets/github-stats.svg" width="100%" alt="GitHub activity for the past 12 months: contributions, streaks, repositories, commits, pull requests, issues, stars, followers and languages" />
</a>

<sub>Public activity only. A GitHub Action in this repository redraws the card every day.</sub>

## Education and strengths

**B.S. Artificial Intelligence**, National University of Modern Languages (NUML), Islamabad. Expected graduation January 2027.

`Problem Solving` `Analytical Thinking` `Team Collaboration` `Adaptability in Fast-Paced Environments` `Quick Learner`

## Contact

<a href="mailto:sanniashumile@gmail.com">
  <img src="assets/footer.svg" width="100%" alt="Have a vision or automation problem? Email sanniashumile@gmail.com" />
</a>
