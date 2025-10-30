marks=[]
while(True):
    a=int(input("Enter 1.Upload details \n 2.View Result\n Enter your choice: "))
    if(a==1):
        b=int(input("Enter the Number of students: "))
        for i in range(b):
            name=input("Enter your name: ")
            register_no=int(input("Enter your register number: "))
            M1=int(input("Enter your mark 1: "))
            M2=int(input("Enter your mark 2: "))
            M3=int(input("Enter your mark 3: "))
            M4=int(input("Enter your mark 4: "))
            M5=int(input("Enter your mark 5: "))
            marks.append([name,register_no,M1,M2,M3,M4,M5])
            print("Details uploaded successfully")
    elif(a==2):
            c=int(input("Enter your register number: "))
            for student in marks:
                if student[1] == c: 
                    found = True
                    name = student[0]
                    register_no = student[1]
                    mark_list = student[2]
                    print("Name:",name)
                    print("Register number:",register_no)
                    print("Mark:",student[2:])
                    total=M1+M2+M3+M4+M5
                    print("Total marks:",total)
                    if(M1>35 and M2>35 and M3>35 and M4>35 and M5>35):
                        print("Result: Pass")
                    else:
                        print("Result: Fail")
            break
               