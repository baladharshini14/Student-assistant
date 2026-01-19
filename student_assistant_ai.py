import random
import datetime

class StudentAssistantAI:
    def __init__(self):
        self.motivations = [
            "Believe in yourself. You are capable of great things!",
            "Small steps every day lead to big success.",
            "Don't stop until you're proud.",
            "Your future depends on what you do today."
        ]

        self.study_tips = [
            "Study for 25 minutes and take a 5-minute break (Pomodoro technique).",
            "Revise what you studied before going to sleep.",
            "Teach what you learn to someone else.",
            "Make short notes for quick revision."
        ]

    def get_motivation(self):
        print("\n💡 Motivation:")
        print(random.choice(self.motivations))

    def get_study_tip(self):
        print("\n📘 Study Tip:")
        print(random.choice(self.study_tips))

    def create_study_schedule(self):
        print("\n📅 Study Schedule Generator")
        subject = input("Enter subject name: ")
        hours = input("How many hours do you want to study today? ")

        today = datetime.date.today()
        print(f"\n🗓 Date: {today}")
        print(f"📚 Subject: {subject}")
        print(f"⏰ Study Time: {hours} hours")
        print("✅ Schedule created successfully!")

    def run(self):
        while True:
            print("\n🎓 Welcome to Student Assistant AI")
            print("1. Get Motivation")
            print("2. Get Study Tip")
            print("3. Create Study Schedule")
            print("4. Exit")

            choice = input("Enter your choice (1-4): ")

            if choice == "1":
                self.get_motivation()
            elif choice == "2":
                self.get_study_tip()
            elif choice == "3":
                self.create_study_schedule()
            elif choice == "4":
                print("\n👋 Thank you for using Student Assistant AI. Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please enter 1–4.")


# Run the AI Agent

if __name__ == "__main__":
    ai = StudentAssistantAI()
    ai.run()