```python
import random
from datetime import datetime

study_tips = {
    "happy": [
        "Use your energy to solve difficult problems.",
        "Try learning a new concept today.",
        "Challenge yourself with a mini project."
    ],
    "tired": [
        "Use the Pomodoro technique (25 minutes study, 5 minutes break).",
        "Focus on revision instead of learning new topics.",
        "Take short breaks and stay hydrated."
    ],
    "stressed": [
        "Break your task into smaller goals.",
        "Start with the easiest topic first.",
        "Study for 15 minutes and gradually build momentum."
    ],
    "motivated": [
        "Set a clear target for today's session.",
        "Work on your most important subject first.",
        "Track your progress and review achievements."
    ]
}

print("=" * 50)
print("SMART STUDY COMPANION")
print("=" * 50)

name = input("Enter your name: ").strip().title()
mood = input(
    "How are you feeling today? "
    "(happy/tired/stressed/motivated): "
).strip().lower()

print(f"\nWelcome, {name}")
print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M"))

if mood in study_tips:
    print("\nRecommended Study Tip:")
    print(random.choice(study_tips[mood]))
else:
    print("\nStay focused and keep learning.")

goal = input("\nWhat is your study goal for today? ").strip()

print("\nDAILY SUMMARY")
print("-" * 30)
print(f"Name : {name}")
print(f"Mood : {mood}")
print(f"Goal : {goal}")

print("\nGood luck with your studies.")
```
