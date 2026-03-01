from models_student_8 import StudySession, StudyAnalyzer
from storage_student_8 import load_sessions, save_sessions, clear_all_sessions
def generatereport():
    sessions = load_sessions()
    analyzer = StudyAnalyzer(sessions)

    print("\n===== Detailed Study Report =====")
    print("Total Hours:", analyzer.total_hours())
    print("Strongest Subject:", analyzer.strongest_subject())
    print("Weakest Subject:", analyzer.weakest_subject())
    print("Study Streak (days):", analyzer.study_streak())
    print("Productivity Level:", analyzer.productivity_score())

    print("\nSubject Wise Hours:")
    for subject, hours in analyzer.subject_wise_hours().items():
        print(subject, ":", hours)

    print("\nWeekly Study Hours:")
    for week, hours in analyzer.weekly_hours().items():
        print("Week", week, ":", hours)

    print()


def menu():
    while True:
        print("========== Study Time Analyzer ==========")
        print("1. Add Study Session")
        print("2. View All Sessions")
        print("3. Update Session")
        print("4. Delete Session")
        print("5. Generate Detailed Report")
        print("6. Clear All Data")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            ()
        elif choice == "2":
            ()
        elif choice == "3":
            ()
        elif choice == "4":
            ()
        elif choice == "5":
            ()
        elif choice == "6":
            confirm = input("Are you sure? (yes/no): ")
            if confirm.lower() == "yes":
                clear_all_sessions()
                print("All data cleared.\n")
        elif choice == "7":
            print("Exiting program...")
            break
        else:
            print("Invalid choice.\n")

def addsession():
    subject = input("Enter subject: ")
    hours = input("Enter hours studied: ")
    date = input("Enter date (YYYY-MM-DD) or leave blank for today: ")

    if date.strip() == "":
        session = StudySession(subject, hours)
    else:
        session = StudySession(subject, hours, date)

    sessions = load_sessions()
    sessions.append(session.to_dict())
    save_sessions(sessions)

    print("Session added successfully!\n")


def viewallsessions():
    sessions = load_sessions()

    if not sessions:
        print("No study sessions found.\n")
        return

    print("\n===== All Study Sessions =====")
    for idx, session in enumerate(sessions, start=1):
        print(f"{idx}. {session['subject']} | {session['hours']} hrs | {session['date']}")
    print()


def deletesession():
    sessions = load_sessions()

    ()
    try:
        index = int(input("Enter session number to delete: ")) - 1
        if 0 <= index < len(sessions):
            removed = sessions.pop(index)
            save_sessions(sessions)
            print("Deleted:", removed["subject"], "\n")
        else:
            print("Invalid index.\n")
    except:
        print("Invalid input.\n")


def updatesession():
    sessions = load_sessions()

    ()
    try:
        index = int(input("Enter session number to update: ")) - 1
        if 0 <= index < len(sessions):
            subject = input("Enter new subject: ")
            hours = float(input("Enter new hours: "))
            sessions[index]["subject"] = subject
            sessions[index]["hours"] = hours
            save_sessions(sessions)
            print("Session updated successfully!\n")
        else:
            print("Invalid index.\n")
    except:
        print("Invalid input.\n")




if __name__ == "__main__":
    menu()
