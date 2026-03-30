## Students management app
from services import askOption,registStudent,studentFolder,counter, showstudentList, fetchStudent, updateStudent, deleteStudent 




#---- Main Menu -----#

regist = "yes"


while regist == "yes":
    print ("\nManage System for Students")
    print ("1. Record new student")
    print ("2. Consult list of students")
    print ("3. Search student (ID / Name)")
    print ("4. Update student information")
    print ("5. Delete student")
    print ("6. End program")

    option = askOption("Choose an option: ")

    if option == 1:
        counter = registStudent (studentFolder, counter)
    elif option == 2:
        showstudentList(studentFolder)
    elif option == 3:
        fetchStudent()
    elif option == 4:
        updateStudent ()
    elif option == 5:
        deleteStudent ()
    elif option == 6:
        regist = "no"
        print ("Closing Students management app")
    else:
        print ("Wrong information, try again")