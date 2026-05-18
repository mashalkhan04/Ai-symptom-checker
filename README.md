# 🩺 SehatBot KPK — AI Health Assistant

An AI-powered symptom checker built for the people of **Khyber Pakhtunkhwa, Pakistan**.
Supports **English, Urdu, and Pashto** — with voice input, SQLite database, and admin dashboard.

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Latest-red?style=flat-square&logo=streamlit)
![Groq API](https://img.shields.io/badge/Groq-Llama_3.3_70B-orange?style=flat-square)
![SQLite](https://img.shields.io/badge/Database-SQLite-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-brightgreen?style=flat-square)

---

## 📌 What It Does

- Patient describes symptoms by **typing or uploading a voice recording**
- Supports **English, Urdu (اردو), and Pashto (پښتو)**
- AI classifies severity as:
  - 🔴 **Emergency** — Call 1122 immediately
  - 🟡 **Serious** — Visit a doctor today
  - 🟢 **Minor** — Home care is sufficient
- Gives **possible conditions**, **numbered action steps**, and **home care tips**
- Every check is **saved to SQLite database** automatically
- **Admin dashboard** lets doctors view all records securely

---

## ✨ Features

| Feature | Status |
|---------|--------|
| English symptom analysis | ✅ |
| Urdu language support | ✅ |
| Pashto language support | ✅ |
| Voice input (audio upload + Whisper transcription) | ✅ |
| SQLite database storage | ✅ |
| Admin dashboard (password protected) | ✅ |
| Session history | ✅ |
| Live DB stats in sidebar | ✅ |
| Emergency 1122 alert | ✅ |
| Light theme professional UI | ✅ |

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3.8+ | Core language |
| Streamlit | Web interface |
| Groq API (Llama 3.3 70B) | AI symptom analysis |
| Groq Whisper Large v3 | Voice transcription |
| SQLite | Local database storage |
| python-dotenv | Secure API key management |

---

## 🚀 How to Run

```bash
git clone https://github.com/YOUR_USERNAME/ai-symptom-checker.git
cd ai-symptom-checker
pip install -r requirements.txt
```

Add your free Groq API key to `.env`:
```
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxx
```

Run the app:
```bash
streamlit run app.py
```

---

## 🔐 Admin Dashboard

- Click **Admin Dashboard** in the sidebar
- Password: `sehatbot2024`
- View all patient records from database

---

## 📁 Project Structure

```
ai-symptom-checker/
├── app.py              # Main Streamlit application
├── database.py         # SQLite database module
├── requirements.txt    # Python dependencies
├── .env                # API key (never pushed to GitHub)
├── .gitignore          # Protects sensitive files
└── README.md           # Documentation
```

---

## 👨‍💻 Author

**Mashal Khan** — BS CS, University of Peshawar (CGPA: 3.59)
PSEB Intern — Wibbow Technologies | AI & Automation

---

> ⚕️ **Disclaimer:** SehatBot is for guidance only. Always consult a real doctor. In emergencies call **1122**.
