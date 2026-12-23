# This project needs to be developed in a better way by using the concepts of 
# Packages
# Modules
# and a better architecture
# date : 23/12/26

students = []

def add_students():
    
    personal_details = {
        "name" : input("Name: "),
        "uid" : input("UID: "),
        }
    
    print()

    print('Enter marks of 3 subjects')

    try:
        academic_details = {
                "Python" : int(input("Python Marks: ")),
                "DSA" : int(input("DSA Marks: ")),
                "Maths" : int(input("Maths Marks: "))
    }
    except ValueError: 
        print()
        print("Invalid marks input")
        print("Student NOT added")
        print()
        print("Enter the details of the next student")
        print()
        return

    # unpacking for better readability
    name = personal_details["name"]
    uid = personal_details["uid"]
    python = academic_details["Python"]
    maths = academic_details['Maths']  
    dsa = academic_details["DSA"]

    for marks in academic_details.values(): 
        if marks > 100 or marks < 0: 
            print('Marks can not be more than 100 or negative')
            print('Add next student please')
            print()
            return
        
    # total/perc/grade calculations
    total = python + maths + dsa
    percentage = round((total/300)*100,2)
    status = 'PASS'

    if percentage >= 90 and percentage <= 100 : grade = 'A' 
    elif percentage >= 80 and percentage < 90 : grade = 'B'
    elif percentage >= 70 and percentage < 80 : grade = 'C'
    elif percentage >= 60 and percentage < 70 : grade = 'D'
    elif percentage >= 50 and percentage < 60 : grade = 'E'
    else:   
        grade = 'F'
        status = 'FAIL'

    # creating a student
    student_details = {
        "name" : name,
        "uid" : uid,
        "python" : python,
        "dsa" : dsa,
        "maths" : maths,
        "total" : total,
        "percentage" : percentage,
        "grade" : grade,
        "status" : status
    }

    # saving student details in a list 
    # creating a list of dictionaries
    students.append(student_details)
    print("\nStudent added successfully!\n")

user_choice = True

while(user_choice):
    print("========== STUDENT GRADE MANAGER ==========")
    print('''
    1. Add Student
    2. View All Students
    3. Search Student
    4. Exit
    ''')
    try:
        choice  = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid Input")
        continue
    if (choice > 4 or choice < 0): 
        print('Type only 1 - 4')
        continue
    
    # choice  = input("Enter your choice: ")
    # if type(choice) != int: print("Invalid Input") >> This will always run
    # else: choice = int(choice)

    if (choice == 1): 
        try:
            num = int(input("Enter number of students to add: "))
        except ValueError:
            print('Invalid Input')
            continue

        print("(If typed wrong number, type 'EXIT NOW' to choose again)")
        exit_mode = input('> ')
        if exit_mode.upper() == 'EXIT NOW': continue

        print()
        for i in range(num):add_students()

    elif (choice == 2): 
        if (len(students) == 0): print('No students added')
        else:
            for item in students:
                print()
                print('Name: ', item["name"])
                print('UID: ', item["uid"])
                print()
                print('Marks -')
                print('Python: ', item["python"])
                print('DSA: ', item["dsa"])
                print('Maths: ', item["maths"])
                print()
                print('Total:', item["total"])
                print('Percentage:', item["percentage"])
                print('Grade:', item["grade"])
                print('Status:', item["status"])
                print()
                print('--------------------------------------')
            # for item in range(0, len(students)):
            #     print(students[item]) >> Not required, too complicated

    elif (choice == 3):
        if (len(students) == 0): print('No students added')
        else: 
            target = input("Enter student name to search: ")
            not_found = True

            for stud in students:
                if stud["name"] == target: 
                    print("Student FOUND")
                    not_found = False 

                    # printing details of the student
                    print()
                    print('Name: ', stud["name"])
                    print('UID: ', stud["uid"])
                    print()
                    print('Marks -')
                    print('Python: ', stud["python"])
                    print('DSA: ', stud["dsa"])
                    print('Maths: ', stud["maths"])
                    print()
                    print('Total:', stud["total"])
                    print('Percentage:', stud["percentage"])
                    print('Grade:', stud["grade"])
                    print('Status:', stud["status"])
                    print()
                                       
                    break

            if not_found: print('Student NOT found')

            # for i in range(0, len(students)):
            #     if (target.lower == str((students[i]["name"])).lower): 
            #         print("Student found\n")
            #         print(students[i])

            #     print("\nStudent Not Found!\n")
            #     break
    
    elif (choice == 4): 
        user_choice = False
        print("Exiting...")
        print()




