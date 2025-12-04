import shutil
from datetime import datetime
import os

# --- Function for taking diary input ---
def user_input():
    mood = input("Describe your mood today: ")
    Date = input("Enter the date (DD/MM/YYYY): ")
    entry = input("Write your diary entry: ")
    print("Your entry has been recorded.\n")
    return Date, mood, entry

# --- Ensure folder exists and create new file safely ---
folder = r"C:\Users\USER\Desktop\filehandling"
os.makedirs(folder, exist_ok=True)

file_path = os.path.join(folder, "diary.txt")

# Create the diary file if not exists (write mode only once)
if not os.path.exists(file_path):
    with open(file_path, "w") as f:
        f.write("---- My Personal Diary ----\n")
        f.write("-" * 30 + "\n")

# --- Main menu loop ---
while True:
    print("1. Add another entry")
    print("2. View all past entries")
    print("3. View entry by specific date")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        Date, mood, entry = user_input()
        with open(file_path, "a") as f:
            f.write(f"[{Date}]\nMood: {mood}\nEntry: {entry}\n")
            f.write("-" * 30 + "\n")

    elif choice == "2":
        with open(file_path, "r") as f:
            print("\n---- Past Entries ----")
            print(f.read())

    elif choice == "3":
        search_date = input("Enter the date to search (DD/MM/YYYY): ")
        found = False
        with open(file_path, "r") as f:
            for line in f:
                if line.strip() == f"[{search_date}]":
                    print("\n" + line, end="")
                    print(next(f), end="")  # Mood line
                    print(next(f), end="")  # Entry line
                    found = True
                    found = True
        if not found:
            print("\nNo entry found for that date!\n")

    elif choice == "4":
        print("Exiting diary app. Goodbye 👋")
        break

    else:
        print("Invalid option, try again!\n")

# --- Backup creation after exit ---
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
backup_folder = os.path.join(folder, "backup")
os.makedirs(backup_folder, exist_ok=True)

backup_file = os.path.join(backup_folder, f"diary_backup_{timestamp}.txt")
shutil.copy(file_path, backup_file)
print(f"\nBackup successfully created at: {backup_file}")



    
