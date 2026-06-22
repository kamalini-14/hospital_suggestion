![Banner](screenshots/banner.png)

<div align="center">

# 🏥 Hospital Suggestion System

### AI-Powered Disease Prediction & Hospital Recommendation Platform

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-WebApp-green)
![Machine Learning](https://img.shields.io/badge/ML-RandomForest-orange)
![Status](https://img.shields.io/badge/Status-Active-success)

Predict diseases from symptoms and recommend suitable hospitals using an intelligent Multi-Agent Architecture.

</div>

---

# 📖 Overview

The Hospital Suggestion System helps users identify possible diseases from symptoms and recommends suitable hospitals based on required medical specialties and location.

The project combines Machine Learning, Symptom Matching, and a Multi-Agent System to provide accurate healthcare recommendations.

---

# ✨ Features

- 🔍 Intelligent Symptom Matching
- 🤖 Disease Prediction using Random Forest
- 🩺 Specialty Recommendation
- 🏥 Hospital Suggestion System
- ⚡ Fast Response Generation
- 📍 Location-Based Recommendations
- 🧠 Multi-Agent Architecture

---

# 🛠️ Technology Stack

![Technology Stack](screenshots/techstack.png)

| Component | Technology |
|------------|------------|
| Frontend | HTML, CSS |
| Backend | Python (Flask) |
| Machine Learning | Scikit-Learn (Random Forest) |
| Data Processing | Pandas, NumPy |
| Symptom Matching | RapidFuzz |
| Architecture | Multi-Agent System |
| Storage | Pickle (.pkl), CSV |

---

# 🤖 Multi-Agent Architecture

![Architecture](screenshots/architecture.png)

### Agent Workflow

### 🔹 Symptom Matching Agent
Converts user-entered symptoms into standardized dataset symptoms using RapidFuzz.

### 🔹 Disease Prediction Agent
Predicts the most probable disease using a trained Random Forest model.

### 🔹 Specialty Mapping Agent
Maps the predicted disease to the appropriate medical specialty.

### 🔹 Hospital Search Agent
Finds hospitals based on city and required specialty.

### 🔹 Response Generation Agent
Compiles all results into a clear and user-friendly recommendation.

---

# 🚀 Installation

```bash
git clone https://github.com/yourusername/hospital-suggestion-system.git

cd hospital-suggestion-system

pip install -r requirements.txt

python app.py
```

---

# 📸 Sample Workflow

```text
User Symptoms
      ↓
Symptom Matching
      ↓
Disease Prediction
      ↓
Specialty Mapping
      ↓
Hospital Search
      ↓
Final Recommendation
```

---

# 🎯 Future Improvements

- Real-Time Hospital Availability
- Appointment Booking System
- GPS-Based Recommendations
- Doctor Recommendation Module
- Mobile Application Support

---

# 👨‍💻 Author

**Kamali**

Computer Science Engineering Student

---

# ⭐ Support

If you find this project useful, consider giving it a star ⭐ on GitHub.