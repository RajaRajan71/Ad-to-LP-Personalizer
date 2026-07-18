# 🎯 Ad-to-LP Personalization Engine

A high-performance AI tool designed for **Conversion Rate Optimization (CRO)**. This application analyzes ad creatives and dynamically enhances existing landing pages to ensure a perfect "Message Match," reducing bounce rates and increasing conversion potential.

## 🚀 Live Demo
**[View Live Application](https://rajarajan71-ad-to-lp-personalizer-app-ghotuh.streamlit.app/)**

---
## 📸 Application Demo

### 🏠 Home Page

The landing page where users upload an advertisement image and provide the target landing page URL for AI-powered personalization.

![Home](images/ad_to_lp_home.png)

---

### 📥 Ad Upload & Landing Page Input

Users upload an advertisement creative and enter the destination landing page URL. The system extracts visual cues from the ad and analyzes the existing landing page to understand its messaging and brand voice.

![Input](images/ad_to_lp_input.png)

---

### 🤖 AI-Powered Personalized Landing Page

The AI generates an optimized hero section—including a compelling headline, supporting subtext, and call-to-action—ensuring strong message match between the advertisement and the landing page to improve conversion potential.

![AI Output](images/ad_to_lp_chat_output.png)

---

## 🛠️ Tech Stack
* **LLM Core:** Llama 4 Scout (via Groq LPU) for sub-second multimodal inference.
* **Frontend:** Streamlit for a responsive, real-time marketing dashboard.
* **Extraction:** BeautifulSoup4 for dynamic web scraping of landing page metadata.
* **Infrastructure:** Python-dotenv for secure environment management.

---

## 🧠 System Architecture & Flow
1. **Context Capture:** The user uploads an ad image and a target URL.
2. **Multimodal Analysis:** The system identifies conversion hooks (discounts, CTAs, emotional triggers) from the image.
3. **Live Scraping:** The engine extracts the current "H1" and brand voice from the landing page.
4. **CRO Transformation:** Using a "Senior CRO Expert" persona, the AI generates a personalized hero section (Headline, Subtext, CTA) that aligns with the ad's promise.

---

## 🛡️ Strategic Risk Mitigation (PM Perspective)

### **1. Eradicating Hallucinations**
* **Grounded Prompting:** The AI is strictly restricted to text and offers explicitly detected in the source ad creative.
* **Bi-Directional Context Injection:** By injecting scraped site data into the model, we ensure the AI remains grounded in the brand's actual language.

### **2. Preventing Broken UI**
* **Strict JSON Enforcement:** Utilizing **Groq’s JSON Mode**, the system enforces a rigid schema. This prevents layout shifts by ensuring data types are never swapped.
* **Graceful Scraper Fallback:** Includes a "Fail-Safe" mode. If a target site blocks automated access, the UI maintains functionality based on Ad Intent.

### **3. Solving Inconsistent Outputs**
* **Deterministic Calibration:** The model is locked at a **Temperature of 0.2**. This ensures professional, predictable, and repeatable business logic across all test cases.
## 📄 Product Documentation (PRD)
Detailed strategy on Risk Mitigation, AI Guardrails, and Product Roadmap can be found here:
**[View Google Doc](https://docs.google.com/document/d/1HrirY1Zt_hOukJuOjby0KjK7hxN0yi0h7Y6izKwF4zo/edit?usp=sharing)**
---

## 📦 Installation & Setup
1. Clone the repository:
   ```bash
   git clone [https://github.com/rajarajan71/ad-to-lp-personalizer.git](https://github.com/rajarajan71/ad-to-lp-personalizer.git)
