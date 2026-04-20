# ═══════════════════════════════════════════════════════════════════════════════
# CampusCare AI — assessment_engine.py
# PHQ-9 logic: questions, scoring, and interpretation
# ═══════════════════════════════════════════════════════════════════════════════

PHQ9_QUESTIONS = [
    "Little interest or pleasure in doing things",
    "Feeling down, depressed, or hopeless",
    "Trouble falling or staying asleep, or sleeping too much",
    "Feeling tired or having little energy",
    "Poor appetite or overeating",
    "Feeling bad about yourself — or that you are a failure or have let yourself or your family down",
    "Trouble concentrating on things, such as reading the newspaper or watching television",
    "Moving or speaking so slowly that other people could have noticed? Or the opposite — being so fidgety or restless that you have been moving around a lot more than usual",
    "Thoughts that you would be better off dead or of hurting yourself in some way"
]

PHQ9_OPTIONS = [
    "Not at all",
    "Several days",
    "More than half the days",
    "Nearly every day"
]

def calculate_phq9(answers):
    """
    Calculate the total score and interpretation for PHQ-9.
    answers: List of integers (0-3) for each question.
    """
    total_score = sum(answers)
    
    if total_score <= 4:
        interpretation = "None-Minimal Depression"
        advice = "Your score suggests minimal to no depressive symptoms. Continue your self-care practices and reach out if things change."
    elif total_score <= 9:
        interpretation = "Mild Depression"
        advice = "Your score suggests mild depressive symptoms. It might be helpful to talk to a counselor or focus on mindfulness and wellness activities."
    elif total_score <= 14:
        interpretation = "Moderate Depression"
        advice = "Your score suggests moderate depressive symptoms. We recommend scheduling a session with a campus counselor to discuss how you're feeling."
    elif total_score <= 19:
        interpretation = "Moderately Severe Depression"
        advice = "Your score suggests moderately severe depressive symptoms. Please reach out to a professional counselor or mental health provider soon."
    else:
        interpretation = "Severe Depression"
        advice = "Your score suggests severe depressive symptoms. It is very important that you seek professional help as soon as possible. Remember, you don't have to go through this alone."

    return total_score, interpretation, advice
