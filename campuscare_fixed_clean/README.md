# 🎓 CampusCare AI
> **Your Intelligent Campus Mental Wellness Companion**

CampusCare AI is a premium, AI-driven mental wellness platform specifically architected for college students. It bridges the gap between students and support systems by combining cutting-edge computer vision, vocal tone analysis, and empathetic AI counseling into a single, secure interface.

---

## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| 📷 **Multimodal Emotion Detection** | Real-time facial analysis via webcam to detect subtle emotional shifts. |
| 🎤 **Vocal Tone Analysis** | Analyzes vocal energy, stress, and pace to understand how a student is feeling, not just what they're saying. |
| 💬 **Empathetic AI Counseling** | Warm, human-like chat interactions powered by Cohere AI, trained on empathetic listening. |
| 📝 **PHQ-9 Clinical Assessments** | Validated depression screening tools integrated directly into the student's journey. |
| 👥 **Social Context Awareness** | Connects with simulated social feeds to identify potential patterns of isolation or stress. |
| 🩺 **Proactive Support Cards** | Dynamic suggestion system for local doctors and specialist resources. |
| 🔒 **Privacy-First Design** | All personal data, session history, and emotional logs are stored locally in a secure SQLite database. |

---

## 📁 Project Architecture

```text
campuscare_fixed_clean/
├── campuscare.py          # Application Router & Entry Point
├── ai_engine.py           # Cohere LLM Integration & System Prompts
├── assessment_engine.py   # Clinical Scoring (PHQ-9) & Interpretation
├── vision_engine.py       # Facial Analysis & Emotion Mapping
├── voice_engine.py        # Vocal Analysis & Transcription
├── chat_handler.py        # Core Chat Orchestration & Logic
├── database.py            # Secure SQLite Persistence Layer
├── config.py              # Design System (CSS), Emotion Maps & Constants
├── pages.py               # Modular UI Components (Auth, Chat, Assessment)
├── components.py          # Custom HTML/JS Bridge for Media Devices
└── requirements.txt       # Unified Dependency Manifest
```

---

## 🚀 Installation & Setup

1. **Clone & Navigate**
   ```bash
   git clone https://github.com/karnesanjusri/CampusCare-AI.git
   cd campuscare_fixed_clean
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment**
   Create a `.env` file in the root directory:
   ```env
   COHERE_API_KEY=your_actual_cohere_key_here
   ```

4. **Launch the Platform**
   ```bash
   streamlit run campuscare.py
   ```

---

## 🛠 Tech Stack

*   **Logic Engine**: Python 3.9+
*   **Web Framework**: [Streamlit](https://streamlit.io/)
*   **AI Models**: [Cohere API](https://cohere.com/) (`command-a-03-2025`)
*   **Vision/Audio**: WebRTC Browser APIs (integrated via `components.py`)
*   **Database**: SQLite3
*   **Design**: Modern Dark Mode Glassmorphism (Vanilla CSS Inject)

---

## 🆘 Crisis & Support
If you are in immediate distress, please reach out to these verified resources:
*   **iCall (TISS)**: 9152987821
*   **Vandrevala Foundation**: 1860-2662-345
*   **NIMHANS**: 080-46110007

---
*Developed with ❤️ for student wellness.* 🎓
