from ai_engine import analyze_student
def generate_report(student):

    result = analyze_student(student)

    report = {
        "student_name": student["name"],
        "health_score": result["health_score"],
        "risk_level": result["risk"],
        "weak_subjects": result["weak_subjects"],
        "recommendations": result["recommendations"]
    }

    return report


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

    report = generate_report(student)

    print("\n================================")
    print("       STUDENT AI REPORT")
    print("================================")

    print(f"\nStudent: {report['student_name']}")
    print(f"Academic Health: {report['health_score']}/100")
    print(f"Risk Level: {report['risk_level']}")

    print("\nWeak Subjects:")

    for subject in report["weak_subjects"]:
        print(f"- {subject['subject']}: {subject['score']}%")

    print("\nAI Recommendations:")

    for recommendation in report["recommendations"]:
        print(f"- {recommendation}")