# 🧠 Procrastination Predictor

A beautiful web app that predicts your procrastination risk level based on daily habits.

## 🚀 Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
python app.py
```

### 3. Open in browser
Visit: **http://127.0.0.1:5000**

---

## 📁 Project Structure
```
procrastination_predictor/
├── app.py                  ← Flask backend (rule-based predictor)
├── requirements.txt        ← Python dependencies
├── README.md
└── templates/
    └── index.html          ← Full frontend (form + result + tips)
```

## ⚙️ How It Works

The predictor uses a **rule-based scoring system** across 6 inputs:

| Input | High Risk Signal |
|-------|-----------------|
| Study Hours | < 2 hrs/day |
| Sleep Hours | < 5 or > 9 hrs |
| Screen Time | > 8 hrs |
| Pending Tasks | > 10 tasks |
| Deadline Urgency | Low urgency |
| Stress Level | ≥ 8 or ≤ 2 |

Scores are normalized to a percentage and mapped to:
- 🟢 **Low** Procrastination
- 🟡 **Moderate** Procrastination  
- 🔴 **High** Procrastination

Each result includes 5 personalized tips.
