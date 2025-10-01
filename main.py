from students_data import students, add_student, view_students, get_average_grade

print("Welcome to the student Record system")

while True:
    print("\n1. Add Student\n2. View Students\n3. Get Average Grade\n4. Exit")
    choice= input("choose an option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print(f"Average Grade:{get_average_grade():2f}")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option.")
