from flask import Flask, render_template, request, jsonify
import numpy as np

app = Flask(__name__)

def predict_procrastination(study_hours, sleep_hours, screen_time, pending_tasks, deadline_urgency, stress_level):
    """Rule-based procrastination predictor."""
    score = 0

    # Study hours: less study = more procrastination
    if study_hours < 2:
        score += 3
    elif study_hours < 4:
        score += 2
    elif study_hours < 6:
        score += 1

    # Sleep: too little or too much = procrastination
    if sleep_hours < 5 or sleep_hours > 9:
        score += 2
    elif sleep_hours < 6 or sleep_hours > 8:
        score += 1

    # Screen time: high screen time = procrastination
    if screen_time > 8:
        score += 3
    elif screen_time > 5:
        score += 2
    elif screen_time > 3:
        score += 1

    # Pending tasks: more tasks = more procrastination
    if pending_tasks > 10:
        score += 3
    elif pending_tasks > 5:
        score += 2
    elif pending_tasks > 2:
        score += 1

    # Deadline urgency: low urgency = more procrastination
    urgency_map = {"Low": 3, "Medium": 1, "High": 0}
    score += urgency_map.get(deadline_urgency, 1)

    # Stress level: very high or very low stress = procrastination
    if stress_level >= 8:
        score += 3
    elif stress_level >= 6:
        score += 2
    elif stress_level <= 2:
        score += 2
    elif stress_level <= 4:
        score += 1

    # Normalize score (max possible ~17)
    percentage = min(100, int((score / 17) * 100))

    if score >= 10:
        level = "High"
        emoji = "🔴"
        color = "high"
        tips = [
            "Break tasks into small 25-minute chunks (Pomodoro Technique)",
            "Eliminate distractions — put your phone in another room",
            "Set a firm deadline and share it with someone for accountability",
            "Start with the easiest task to build momentum",
            "Reduce screen time by at least 2 hours today"
        ]
    elif score >= 5:
        level = "Moderate"
        emoji = "🟡"
        color = "moderate"
        tips = [
            "Create a prioritized to-do list every morning",
            "Use a timer to stay focused during work sessions",
            "Take short breaks to recharge your energy",
            "Review your goals to reignite motivation",
            "Limit social media to specific time windows"
        ]
    else:
        level = "Low"
        emoji = "🟢"
        color = "low"
        tips = [
            "Keep up your great habits!",
            "Consider mentoring others to stay accountable",
            "Set stretch goals to maintain momentum",
            "Track your progress with a habit journal",
            "Reward yourself for completing tasks on time"
        ]

    return {
        "level": level,
        "emoji": emoji,
        "color": color,
        "score": score,
        "percentage": percentage,
        "tips": tips
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    result = predict_procrastination(
        study_hours=float(data["study_hours"]),
        sleep_hours=float(data["sleep_hours"]),
        screen_time=float(data["screen_time"]),
        pending_tasks=int(data["pending_tasks"]),
        deadline_urgency=data["deadline_urgency"],
        stress_level=int(data["stress_level"])
    )
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
