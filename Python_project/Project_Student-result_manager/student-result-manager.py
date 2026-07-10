student ={}

while True:
    print("\n---- Student Manager appp")
    print("1. Add Student")
    print("2. View Student")
    print("3. Check RESULT")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter student name: ")
        marks=int(input("Enter student marks: "))
        student[name] = marks
        print(f"{name} Successfully added!")

    #view students
    elif choice == '2':
        if not student:
            print("No students found.")
        else:
            for name,marks in student.items():
                print(name ,":", marks)
    elif choice == '3':
        name = input("Enter student name to check result: ")

        if name in student:

            marks= student[name]
            
            if marks>=40:
                print("pass")
            else:
                print("fail")
        else:
            print("Student not found.")
    
    elif choice == '4':
        print("exit")
        break
    else:
        print("Invalid choice")
