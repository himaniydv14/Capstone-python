
import csv
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "study_log.csv"

DAY_NAMES = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}

class StudySession:

    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes


def add_session():

    try:
        day = int(input("Enter day (1-7): "))

        if day < 1 or day > 7:
            print("Invalid day! Enter between 1 and 7.")
            return

        subject = input("Enter subject: ").strip()

        if not subject:
            print("Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied: "))

        if minutes <= 0:
            print("Minutes must be a positive number.")
            return

        session = StudySession(day, subject, minutes)

        file_exists = os.path.exists(FILE_NAME)

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists or os.path.getsize(FILE_NAME) == 0:
                writer.writerow(["day", "subject", "minutes"])

            writer.writerow([
                session.day,
                session.subject,
                session.minutes
            ])

        print("Study session saved successfully!")

    except ValueError:
        print("Invalid input! Please enter numbers for day and minutes.")

def view_sessions():

    try:
        df = pd.read_csv(FILE_NAME)

        if df.empty:
            print("No study sessions found.")
            return

        print("\n----- SAVED STUDY SESSIONS -----")

        for _, row in df.iterrows():
            day_name = DAY_NAMES[int(row["day"])]

            print(
                day_name,
                "|", row["subject"],
                "|", row["minutes"], "minutes"
            )

    except FileNotFoundError:
        print("Error: study_log.csv file not found.")

    except (ValueError, KeyError):
        print("Error: CSV file contains invalid data.")

def show_summary():

    try:
        df = pd.read_csv(FILE_NAME)

        if df.empty:
            print("No data available for summary.")
            return

        minutes_array = np.array(df["minutes"])

        total = np.sum(minutes_array)
        average = np.mean(minutes_array)

        longest_index = np.argmax(minutes_array)
        longest = df.iloc[longest_index]

        print("\n----- STUDY SUMMARY -----")
        print("Total study time:", total, "minutes")
        print("Average per session:", round(average, 2), "minutes")
        print("Longest session:", longest["minutes"], "minutes")
        print("Subject:", longest["subject"])
        print("Day:", DAY_NAMES[int(longest["day"])])

        print("\n----- SUBJECT-WISE SUMMARY -----")

        subject_summary = df.groupby("subject")["minutes"].sum()
        print(subject_summary)

        print("\n----- DAY-WISE SUMMARY -----")

        day_summary = df.groupby("day")["minutes"].sum()
        day_summary = day_summary.reindex(range(1, 8), fill_value=0)

        for day, minutes in day_summary.items():
            print(DAY_NAMES[day], ":", minutes, "minutes")

    except FileNotFoundError:
        print("Error: study_log.csv file not found.")

    except (ValueError, KeyError):
        print("Error: CSV file contains invalid data.")

def display_charts():

    try:
        df = pd.read_csv(FILE_NAME)

        if df.empty:
            print("No data available to create charts.")
            return

        os.makedirs("charts", exist_ok=True)

        subject_data = df.groupby("subject")["minutes"].sum()

        plt.figure(figsize=(8, 5))
        subject_data.plot(kind="bar")

        plt.title("Total Study Time by Subject")
        plt.xlabel("Subjects")
        plt.ylabel("Total Minutes")
        plt.tight_layout()

        plt.savefig("charts/subject_chart.png")
        plt.show()

        day_data = df.groupby("day")["minutes"].sum()
        day_data = day_data.reindex(range(1, 8), fill_value=0)

        plt.figure(figsize=(8, 5))
        plt.plot(
            [DAY_NAMES[d] for d in range(1, 8)],
            day_data.values,
            marker="o"
        )

        plt.title("Daily Study Time")
        plt.xlabel("Days")
        plt.ylabel("Total Minutes")
        plt.xticks(rotation=30)
        plt.tight_layout()

        plt.savefig("charts/day_chart.png")
        plt.show()

        print("Both charts saved in the charts folder.")

    except FileNotFoundError:
        print("Error: study_log.csv file not found.")

    except (ValueError, KeyError):
        print("Error: CSV file contains invalid data.")

def main():

    while True:

        print("\n===== WEEKLY STUDY TIME TRACKER =====")
        print("1. Add Study Session")
        print("2. View Saved Sessions")
        print("3. Show Study Summary")
        print("4. Display Charts")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice (1-5): "))

            if choice == 1:
                add_session()

            elif choice == 2:
                view_sessions()

            elif choice == 3:
                show_summary()

            elif choice == 4:
                display_charts()

            elif choice == 5:
                print("Thank you for using Study Tracker!")
                break

            else:
                print("Invalid choice! Enter between 1 and 5.")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
