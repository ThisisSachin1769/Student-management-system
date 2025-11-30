# import the library
import mysql.connector as ms
import time
########################################################################
# Function to display Welcome page on the screen
########################################################################
def welcome():
    print(" --------------------------------------------------------------------------------")
    print("               All India Senior Secondary Examination 2021-22")
    print(" --------------------------------------------------------------------------------")
    print("                       COMPUTER SCIENCE PROJECT")
    print("---------------------------------------------------------------------------------")
    print("   Topic                :   STUDENT MANAGEMENT(USING DBMS CONNECTIVITY)")
    print("   School               :   N. H. Goel World School, Raipur")
    print("   Class:               :   XII")
    print("   Session              :   2021-2022")
    print("   Supervised By        :   Amit Kumar Bhatia(PGT CS)")
    print("   Submitted By         :   S. Sachin")
    print("----------------------------------------------------------------------------------")
    time.sleep(2)
###################################################################################
#Function for addition of new record in the table
###################################################################################
def addrec():
    rec=[]
    rn=int(input("Enter Roll Number : "))
    rec.append(rn)
    name=input("Enter Name : ")
    rec.append(name)
    while True:
        std=int(input("Enter Class : "))
        if std>12:
            print("Wrong input ...Enter Again")
        else:
            break
    rec.append(std)
    while True:
        sec=input("Enter Section(A/B/C/D) : ")
        sec=sec.upper()
        if not (sec=='A' or sec=='B'or sec=='C'or sec=='D'):
            print("Wrong input ...Enter Again")
        else:
            break
    rec.append(sec.upper())

    father=input("Enter Father's Name: ")
    rec.append(father)
    mother=input("Enter Mother's Name: ")
    rec.append(mother)
    phone=input("Enter Mobile Number: ")
    rec.append(phone)
    city=input("Enter City: ")
    rec.append(city)
    fee=input("Enter Total Fee: ")
    rec.append(fee)
    mycursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s)",rec)
    con.commit()
###################################################################################
#Function for Displaying records from the table
###################################################################################
def displayrec():
    # Executing queries for displaying data
    mycursor.execute("select * from student")
    # Accessing all records
    data=mycursor.fetchall()
    # printing the data imported from MYSQL
    cnt=1
    print("DISPLAYING ALL THE RECORDS")
    print("-------------------------------------------------------------------------------------------------------")
    for i in data:
        print("Record #",cnt,"..........................")
        print("Roll Number:",i[0],"\nName of the Student:",i[1],"\nClass/Section:",i[2],i[3],"\nFather's Name:",i[4],"\nMother's Name:",i[5],"\nMobile Number:",i[6],"\nCity:",i[7],"\nTotal Fee Paid:",i[8])
        cnt+=1
    print("-------------------------------------------------------------------------------------------------------")          
    time.sleep(1)
        
###################################################################################
#Function for Searching record in the table
###################################################################################
def searchrec():
    #Executing queries for searching data
    rn=int(input("Enter the roll number to search: "))
    mycursor.execute("Select * from student;")
    data=mycursor.fetchall()
    newdata=[]
    for i in data:
        if i[0]==rn:
            print("Record found....")
            print("-------------------------------------------------------------------------------------------------------")
            print("Roll Number:",i[0],"\nName of the Student:",i[1],"\nClass/Section:",i[2],i[3],"\nFather's Name:",i[4],"\nMother's Name:",i[5],"\nMobile Number:",i[6],"\nCity:",i[7],"\nTotal Fee Paid:",i[8])
            print("-------------------------------------------------------------------------------------------------------")
            break
    else:
        print("Record for",rn,"not found")
###################################################################################
#Function for Modifying record in the table
###################################################################################
def updaterec():
    rn=int(input("Enter the roll number whose record is to be updated:"))
    mycursor.execute("Select * from student;")
    data=mycursor.fetchall()
    newdata=[]
    for i in data:
        if i[0]==rn:
            print("Record found....\tName:",i[1],"\t\tClass:",i[2],"\t\tMarks:",i[3])
            ch=input("Update Name of Candidate(y/n): ")
            if(ch=='y' or ch=='Y'):
                nm=input("Enter new value of Name:")
                newrec=(nm,rn)
                mycursor.execute("update student set name=%s where rno=%s",newrec)
                con.commit()
            ch=input("Update Class of Candidate(y/n): ")
            if(ch=='y' or ch=='Y'):
                nm=input("Enter new value of Class:")
                newrec=(nm,rn)
                mycursor.execute("update student set std=%s where rno=%s",newrec)
                con.commit()
            ch=input("Update Marks of Candidate(y/n): ")
            if(ch=='y' or ch=='Y'):
                nm=input("Enter new value of Marks:")
                newrec=(nm,rn)
                mycursor.execute("update student set mks=%s where rno=%s",newrec)
                con.commit()
            print("Record for Roll Number", rn,'has been updated. Displaying the updated table')
            mycursor.execute("Select * from student ;")
            data=mycursor.fetchall()
            cnt=1
            print("DISPLAYING ALL THE RECORDS")
            for i in data:
                print("Record #",cnt,"..........................")
                print("\tRoll Number:",i[0],"\n\tName:",i[1],"\n\tClass:",i[2],"\n\tMarks:",i[3])
                cnt+=1
                time.sleep(1)
            break
    else:
            print("Record for Roll Number", rn,'is not found.......')
    
###################################################################################
#Function for Removing record from the table
###################################################################################
def delrec():
    rn=int(input("Enter the roll number whose record is to be removed:"))
    mycursor.execute("Select * from student;")
    data=mycursor.fetchall()
    newdata=[]
    for i in data:
        if i[0]==rn:
            print("Record found....\tName:",i[1],"\t\tClass:",i[2],"\t\tMarks:",i[3])
            ch=input("Do you want to remove this record???(y/n): ")
            if(ch=='y' or ch=='Y'):
                delrn=(rn,)
                mycursor.execute("delete from student where rno=%s",delrn)
                con.commit()
            print("Record for Roll Number", rn,'has been removed. Displaying the updated table')
            break
    else:
            print("Record for Roll Number", rn,'is not found... Displaying the original table.')
    mycursor.execute("Select * from student ;")
    data=mycursor.fetchall()
    cnt=1
    print("DISPLAYING ALL THE RECORDS")
    for i in data:
        print("Record #",cnt,"..........................")
        print("\tRoll Number:",i[0],"\n\tName:",i[1],"\n\tClass:",i[2],"\n\tMarks:",i[3])
        cnt+=1
###################################################################################
#Function for Generating Result Report
###################################################################################
def res():
    #Executing queries for searching data
    rn=int(input("Enter the roll number to search: "))
    mycursor.execute("Select * from student;")
    data=mycursor.fetchall()
    newdata=[]
    for i in data:
        if i[0]==rn:
            print("Record found....")
            while True:
                m1=int(input("Enter Marks for Subject 1(Out of 100):"))
                if m1>100:
                    print("Marks should be upto 100... Enter Again")
                else:
                    break
            while True:
                m2=int(input("Enter Marks for Subject 2(Out of 100):"))
                if m2>100:
                    print("Marks should be upto 100... Enter Again")
                else:
                    break
            while True:
                m3=int(input("Enter Marks for Subject 3(Out of 100):"))
                if m3>100:
                    print("Marks should be upto 100... Enter Again")
                else:
                    break
            while True:
                m4=int(input("Enter Marks for Subject 4(Out of 100):"))
                if m4>100:
                    print("Marks should be upto 100... Enter Again")
                else:
                    break
            while True:
                m5=int(input("Enter Marks for Subject 5(Out of 100):"))
                if m5>100:
                    print("Marks should be upto 100... Enter Again")
                else:
                    break
            tot=m1+m2+m3+m4+m5
            per=tot/5
            if per>=90:
                gr='A'
            elif per>=75:
                gr='B'
            elif per>=60:
                gr='C'
            elif per>=45:
                gr='D'
            elif per>=33:
                gr='E'
            else:
                gr='F'
            print("---------------------------------------------------------------------------------")
            print("                        Result Sheet for Roll Number",i[0])
            print("---------------------------------------------------------------------------------")
            print("Name:",i[1],'\t\t\t\t\tClass',i[2])
            print("---------------------------------------------------------------------------------")
            print("Marks obtained in Subject 1:",m1)
            print("Marks obtained in Subject 2:",m2)
            print("Marks obtained in Subject 3:",m3)
            print("Marks obtained in Subject 4:",m4)
            print("Marks obtained in Subject 5:",m5)
            print("---------------------------------------------------------------------------------")
            print("Total Marks obtained are",tot,"out of 500")
            print("Percentage",per,"\t\tGrade:",gr)         
            print("---------------------------------------------------------------------------------")
            break
    else:
        print("Record for",rn,"not found")
###################################################################################
#MAIN PROGRAM
###################################################################################
# create connection object between mysql and python
con=ms.connect(host='localhost', user='root', passwd='nhgws')
# creating cursor object
mycursor = con.cursor()
#Executing query for creating database
mycursor.execute("CREATE DATABASE if not exists proj")
#Executing query for opening database
mycursor.execute("use proj")
#Executing query for creating table
mycursor.execute("CREATE TABLE if not exists student (rno int, name VARCHAR(20), std varchar(10), section char(2), father varchar(15), mother varchar(15), phone varchar(12), city varchar(15), fee int)")
welcome()
while True:
    print("*"*70)
    print("------WELCOME TO STUDENT MANAGEMENT SYSTEM------")
    print("*"*70)
    print("@@@@@@ MAIN MENU @@@@@@")
    print("*"*70)
    print("1. Add new Record")
    print("2. Search for a Record")
    print("3. Display all Records")
    print("4. Update Record")
    print("5. Remove Record")
    print("6. Generate Report Card")
    print("7. Exit")
    choice=input("Enter your choice:")
    if (choice=='1'):
        addrec()
    elif (choice=='2'):
        searchrec()
    elif (choice=='3'):
        displayrec()
    elif (choice=='4'):
        updaterec()
    elif (choice=='5'):
        delrec()
    elif (choice=='6'):
        res()
    elif (choice=='7'):
        print("Thanks for using this Project") 
        break
    else:
        print("Wrong Choice... Enter again") 
###################################################################################
#END OF THE PROJECT
###################################################################################

