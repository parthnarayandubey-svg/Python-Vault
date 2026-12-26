from modules import calculator
from modules import password_generator
from modules import guessing_game
from modules import quiz_game
from modules import todo_list
from modules import expense_tracker
from modules import weather_app
from modules import file_organizer
from modules import password_manager
from modules import encryption_tool


while True:
    print("\n==========================")
    print("        PYTHON VAULT")
    print("==========================")
    print("1. Calculator")
    print("2. Password Generator")
    print("3. Number Guessing Game")
    print("4. Quiz Game")
    print("5. To-Do List")
    print("6. Expense Tracker")
    print("7. Weather App")
    print("8. File Organizer")
    print("9. Password Manager")
    print("10. Encryption Tool")
    print("11. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        calculator.start()
    elif choice == "2":
        password_generator.start()
    elif choice == "3":
        guessing_game.start()
    elif choice == "4":
        quiz_game.start()
    elif choice == "5":
        todo_list.start()
    elif choice == "6":
        expense_tracker.start()
    elif choice == "7":
        weather_app.start()
    elif choice == "8":
        file_organizer.start()
    elif choice == "9":
        password_manager.start()
    elif choice == "10":
        encryption_tool.start()
    elif choice == "11":
        print("Goodbye!!")
        break
    else:
        print("Invalid choice!")