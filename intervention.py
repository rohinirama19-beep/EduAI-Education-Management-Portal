from ai_engine import analyze_student


def generate_recovery_plan(student):
    """
    Generate a personalized 7-day academic recovery plan.
    """

    result = analyze_student(student)

    weak_subjects = result["weak_subjects"]
    pending = student["pending_assignments"]

    # Get weak subject names
    weak_names = [item["subject"] for item in weak_subjects]

    # Default subjects if no weak subjects exist
    if not weak_names:
        weak_names = list(student["subjects"].keys())[:2]

    subject1 = weak_names[0]
    subject2 = weak_names[1] if len(weak_names) > 1 else weak_names[0]

    plan = [
        {
            "day": 1,
            "tasks": [
                f"Revise basic concepts in {subject1}",
                "30 minutes focused practice"
            ]
        },
        {
            "day": 2,
            "tasks": [
                f"Revise weak topics in {subject2}",
                "30 minutes practice"
            ]
        },
        {
            "day": 3,
            "tasks": [
                f"Solve problems in {subject1}",
                "Complete one pending assignment"
                if pending > 0 else "Complete practice exercises"
            ]
        },
        {
            "day": 4,
            "tasks": [
                f"Practice questions in {subject2}",
                "30 minutes revision"
            ]
        },
        {
            "day": 5,
            "tasks": [
                f"Take a self-test in {subject1}",
                "Review mistakes"
            ]
        },
        {
            "day": 6,
            "tasks": [
                "Complete remaining assignments"
                if pending > 1 else "Revise pending academic work",
                f"Revise {subject2}"
            ]
        },
        {
            "day": 7,
            "tasks": [
                "Take a self-assessment",
                "Review weekly progress"
            ]
        }
    ]

    return plan


def generate_teacher_alert(student):
    """
    Generate an intervention alert for the teacher.
    """

    result = analyze_student(student)

    reasons = []

    if student["attendance"] < 75:
        reasons.append(
            f"Attendance is only {student['attendance']}%"
        )

    if student["exam_score"] < 50:
        reasons.append(
            f"Exam performance is low ({student['exam_score']}%)"
        )

    if student["assignment_score"] < 60:
        reasons.append(
            f"Assignment performance is low ({student['assignment_score']}%)"
        )

    if student["pending_assignments"] > 0:
        reasons.append(
            f"{student['pending_assignments']} assignment(s) pending"
        )

    for subject, score in student["subjects"].items():
        if score < 50:
            reasons.append(
                f"{subject} performance is very low ({score}%)"
            )

    # Recommended teacher action
    if result["risk"] == "HIGH":
        action = "Schedule immediate academic mentoring."
    elif result["risk"] == "MEDIUM":
        action = "Schedule a mentoring session and monitor progress."
    else:
        action = "Continue regular monitoring."

    return {
        "student": student["name"],
        "risk": result["risk"],
        "health_score": result["health_score"],
        "reasons": reasons,
        "recommended_action": action
    }


if __name__ == "__main__":

    # Test student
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

    # -----------------------------
    # 7-DAY RECOVERY PLAN
    # -----------------------------

    plan = generate_recovery_plan(student)

    print("\n================================")
    print("      7-DAY RECOVERY PLAN")
    print("================================")

    for day in plan:
        print(f"\nDay {day['day']}")

        for task in day["tasks"]:
            print(f"→ {task}")

    # -----------------------------
    # TEACHER ALERT
    # -----------------------------

    alert = generate_teacher_alert(student)

    print("\n================================")
    print("    TEACHER INTERVENTION ALERT")
    print("================================")

    print(f"\nStudent: {alert['student']}")
    print(f"Risk Level: {alert['risk']}")
    print(f"Health Score: {alert['health_score']}/100")

    print("\nReasons:")

    for reason in alert["reasons"]:
        print(f"• {reason}")

    print("\nRecommended Action:")
    print(f"→ {alert['recommended_action']}")