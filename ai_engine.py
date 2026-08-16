# ai_engine.py

def calculate_health_score(attendance, assignment_score, exam_score):
    """
    Calculate Academic Health Score.

    Attendance     = 30%
    Assignments    = 20%
    Exams          = 50%
    """

    health_score = (
        attendance * 0.30 +
        assignment_score * 0.20 +
        exam_score * 0.50
    )

    return round(health_score, 2)


def detect_risk(health_score):
    """Detect student's academic risk level."""

    if health_score >= 75:
        return "LOW"
    elif health_score >= 50:
        return "MEDIUM"
    else:
        return "HIGH"


def detect_weak_subjects(subjects):
    """
    Detect subjects where marks are below 60.
    
    subjects example:
    {
        "Mathematics": 42,
        "Python": 81,
        "Physics": 58
    }
    """

    weak_subjects = []

    for subject, score in subjects.items():
        if score < 60:
            weak_subjects.append({
                "subject": subject,
                "score": score
            })

    return weak_subjects


def generate_recommendations(
    health_score,
    risk,
    attendance,
    subjects,
    pending_assignments
):
    """Generate personalized recommendations."""

    recommendations = []

    if attendance < 75:
        recommendations.append(
            "Improve attendance and attend upcoming classes regularly."
        )

    if pending_assignments > 0:
        recommendations.append(
            f"Complete {pending_assignments} pending assignment(s)."
        )

    for subject, score in subjects.items():
        if score < 50:
            recommendations.append(
                f"Give extra attention to {subject} and practice regularly."
            )
        elif score < 60:
            recommendations.append(
                f"Improve your performance in {subject}."
            )

    if risk == "HIGH":
        recommendations.append(
            "Meet the subject teacher for academic guidance."
        )

    elif risk == "MEDIUM":
        recommendations.append(
            "Follow a consistent study schedule to improve performance."
        )

    if not recommendations:
        recommendations.append(
            "Great performance! Continue your current study routine."
        )

    return recommendations


def analyze_student(student):
    """Perform complete academic analysis."""

    health_score = calculate_health_score(
        student["attendance"],
        student["assignment_score"],
        student["exam_score"]
    )

    risk = detect_risk(health_score)

    weak_subjects = detect_weak_subjects(
        student["subjects"]
    )

    recommendations = generate_recommendations(
        health_score,
        risk,
        student["attendance"],
        student["subjects"],
        student["pending_assignments"]
    )

    return {
        "health_score": health_score,
        "risk": risk,
        "weak_subjects": weak_subjects,
        "recommendations": recommendations
    }


# -------------------------------------------------
# TEST DATA
# -------------------------------------------------

if __name__ == "__main__":

    student = {
        "name": "Arun",
        "attendance": 65,
        "assignment_score": 55,
        "exam_score": 42,

        "subjects": {
            "Mathematics": 42,
            "Python": 81,
            "Physics": 58,
            "Database": 74
        },

        "pending_assignments": 2
    }

    result = analyze_student(student)

    print("\n===== AI ACADEMIC ANALYSIS =====")

    print(f"\nStudent: {student['name']}")

    print(f"Academic Health Score: {result['health_score']}/100")

    print(f"Risk Level: {result['risk']}")

    print("\nWeak Subjects:")

    if result["weak_subjects"]:
        for item in result["weak_subjects"]:
            print(
                f"- {item['subject']}: "
                f"{item['score']}%"
            )
    else:
        print("- No weak subjects")

    print("\nRecommendations:")

    for recommendation in result["recommendations"]:
        print(f"- {recommendation}")

def generate_recovery_plan(result):
    """
    Generate a simple personalized 7-day
    academic recovery plan.
    """

    plan = []

    risk = result["risk"]
    weak_subjects = result["weak_subjects"]

    if weak_subjects:

        subjects = [
            item["subject"]
            for item in weak_subjects
        ]

        focus_subject = subjects[0]

        plan.append(
            f"Day 1: Revise the basics of {focus_subject}."
        )

        plan.append(
            f"Day 2: Practice 10 questions from {focus_subject}."
        )

        plan.append(
            f"Day 3: Review mistakes in {focus_subject}."
        )

        plan.append(
            f"Day 4: Complete pending work related to {focus_subject}."
        )

        plan.append(
            f"Day 5: Take a short self-test in {focus_subject}."
        )

        plan.append(
            f"Day 6: Revise difficult topics in {focus_subject}."
        )

        plan.append(
            f"Day 7: Take a final practice test and review progress."
        )

    elif risk == "MEDIUM":

        plan = [
            "Day 1: Review your weakest academic area.",
            "Day 2: Complete pending assignments.",
            "Day 3: Practice important concepts.",
            "Day 4: Review previous mistakes.",
            "Day 5: Take a short self-test.",
            "Day 6: Revise difficult topics.",
            "Day 7: Review your overall progress."
        ]

    else:

        plan = [
            "Day 1: Review today's lessons.",
            "Day 2: Practice important concepts.",
            "Day 3: Complete upcoming assignments.",
            "Day 4: Revise previous topics.",
            "Day 5: Take a short self-test.",
            "Day 6: Prepare for upcoming examinations.",
            "Day 7: Review your weekly progress."
        ]

    return plan