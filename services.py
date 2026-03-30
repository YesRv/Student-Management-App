#Functions
import os

studentFolder = {}
counter = 0

#Options
def askOption (information):
    while True:
        var1 = input(information).strip()

        if var1 == "":
            print ("You can't left this field empty")
        elif "." in var1 or "," in var1:
            print ("Enter a number without dots or commas")
        elif var1.isdigit():
            return int(var1)
        else:
            print ("Wrong information. Try again")

#Ask for student ID/age/grade

def askNumber (information):
    while True:
        num = input(information).strip()

        if num == "":
            print ("You can't left this field empty")
        else:
            try:
                number = int(num)
                if number <= 0:
                    print("Please enter a number higher than 0")
                else:
                    return number
            except ValueError:
                print ("No valid value. Error")


#Ask for students name

def askName (information):
    while True:
        text = input (information).strip()
        if text == "":
            print ("You can't left this field empty")
        elif any(ch.isdigit() for ch in text):
            print ("Please enter the information again")
        else:
            return text.lower().title()

# Student Status

def studentStatus (status):
    print ("\n STATUS")
    print ("1. Active 2.Inactive")
    status = askOption (": ")
    if status == 1:
        print ("New active student")
    elif status  == 2:
        print ("Student mark as inactive")
    else:
        print ("No valid value. Try again")
    return status 


    
#OPTION 1 Regist student

def registStudent (studentFolder, counter):
    while True:
        print("1. Add Student")
        print("2. Back to main Menu")
        op = askOption(": ")
        if op == 1:
            counter +=1

            studentID = askNumber("Student ID: ")
            studentName = askName ("Student Name: ")
            studentAge = askNumber ("Student Age: ")
            studentGrade = askNumber ("Student Grade: ")
            #studentStatus = studentStatus ("Status: ")
            
            newStudent = { 
                        "ID": studentID, 
                        "Name":studentName,
                        "Age":studentAge,
                        "Grade":studentGrade,
                        #"Status":studentStatus,
                        }

            studentFolder [counter] = newStudent
            print (f"Student {newStudent} added successfuly")
            
            with open("studentsFolder.txt", "a") as file:
                file.write(f" {newStudent} + \n")
            print ("Student saved. \n")
        elif op == 2:
            break
        else:
            print ("No valid value. Error")
    return counter

# OPTION 2 Consult list of students
def showstudentList (studentFolder):
    print ("\n STUDENTS LIST")
    for key in "studentsFolder.txt":
        print ("\n ID: ", studentFolder [key]["ID"])
        print ("\n Name: ", studentFolder[key]["Name"])
        print ("\n Age: ", studentFolder[key]["Age"])
        print ("\n Grade", studentFolder[key]["Grade"])
        print ("\n Status", studentFolder[key]["Status"])
       

#OPTION 3 Fetch Students ID -- On this code i choose that students can be search with the ID
def fetchStudent ():
    if os.path.exists("studentsFolder.txt"):
        with open("studentsFolder.txt", "r") as file:
            search = askNumber ("Student ID: ")
            print (studentFolder["ID"].get(search, "No record found"))
    else:
        print("File does not exist yet \n")

#OPTION 4 Update Student 

def updateStudent (studentFolder):
    print ("\nUPDATE STUDENT INFORMATION")
    search = askNumber ("Student ID: ")
    while search == True:
        confirm = input ("Type yes to update student information ")
        if confirm == "yes":
            update = input("Enter the new information ")
            update = studentFolder.update(registStudent(studentFolder, counter))
            print (update)
            if os.path.exists("studentsFolder.txt"):
                with open("studentsFolder.txt", "r") as file:
                    file.write(f"{update}")
                    print ("Update finish")
        elif confirm == "no":
            search = False
            break
    return(update)

#OPTION 5 Delete Student 
def deleteStudent (studentFolder):
    print ("\nDELETE STUDENT INFORMATION")
    search = askNumber ("Student ID: ")
    while search == True:
        confirm = input ("Type yes to update student information ")
        if confirm == "yes":
            delete = askNumber ("Type the student ID that you want to delete")
            del(studentFolder[delete])
