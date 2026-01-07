std_list = [
    {
        "name": "sreedevi",
        "roll no": 23,
        "department": "cs"
    },
    {
        "name": "anju",
        "roll no": 21,
        "department": "maths"
    },
    {
        "name": "arun",
        "roll no": 22,
        "department": "biology"
    }
]

def add_student(data):
    std_list.append(data)
    print("Student added successfully!")

def view_student():
    print("\nStudent List:")
    for index, std in enumerate(std_list):
        print(f"{index+1}. {std['name']} - {std['roll no']} - {std['department']}")

def edit_student():
    view_student()
    index = int(input("Enter student number to edit: ")) - 1
    if 0 <= index < len(std_list):
        std_list[index]["name"] = input("Enter new name: ")
        std_list[index]["roll no"] = int(input("Enter new roll no: "))
        std_list[index]["department"] = input("Enter new department: ")
        print("Student updated successfully!")
    else:
        print("Invalid student number!")

def delete_student():
    view_student()
    index = int(input("Enter student number to delete: ")) - 1
    if 0 <= index < len(std_list):
        removed = std_list.pop(index)
        print(f"Student {removed['name']} deleted successfully!")
    else:
        print("Invalid student number!")

# Main loop
while True:
    print("\n--- Student Management Portal ---")
    print("1. View students")
    print("2. Add student")
    print("3. Edit student")
    print("4. Delete student")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            view_student()

        case 2:
            std_name = input("Enter student name: ")
            std_rollno = int(input("Enter roll no: "))
            std_dept = input("Enter department: ")
            data = {
                "name": std_name,
                "roll no": std_rollno,
                "department": std_dept
            }
            add_student(data)

        case 3:
            edit_student()

        case 4:
            delete_student()

        case 5:
            print("Exiting portal. Goodbye!")
            break

        case _:
            print("Invalid choice! Please try again.")
