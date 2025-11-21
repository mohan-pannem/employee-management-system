
import mysql.connector
con = mysql.connector.connect(
    host="localhost", user="root", password="mohan", database="clg")
c=con.cursor()
c.execute('create table students(id int,name varchar(20),email_id varchar(20),phone_no int,address varchar(30),post varchar(30),salary int)')

def Add_Employ():
    Id = input("Enter Employee Id: ")
    if (check_employee(Id) == True):
        print("Employee ID Already Exists\nTry Again..")
        press = input("Press Any Key To Continue..")
        Add_Employ()
    Name = input("Enter Employee Name: ")
    Email_Id = input("Enter Employee Email ID: ")
    Phone_no = input("Enter Employee Phone No.: ")
    Address = input("Enter Employee Address: ")
    Post = input("Enter Employee Post: ")
    Salary = input("Enter Employee Salary: ")
    data = (Id, Name, Email_Id, Phone_no, Address, Post, Salary)
    sql = 'insert into students values(%s,%s,%s,%s,%s,%s,%s)'
    c = con.cursor()
    c.execute(sql, data)
    con.commit()
    print("Successfully Added Employee Record")
    press = input("Press Any Key To Continue..")
    menu()

def check_employee(employee_id):
    sql = 'select * from students where Id=%s'
    c = con.cursor(buffered=True)
    data = (employee_id,)
    c.execute(sql, data)
    r = c.rowcount
    if r == 1:
        return True
    else:
        return False

# Function to Display_Employ
def Display_Employ():
    sql = 'select * from students'
    c = con.cursor()
    c.execute(sql)
    r = c.fetchall()
    for i in r:
        print("Employee Id: ", i[0])
        print("Employee Name: ", i[1])
        print("Employee Email Id: ", i[2])
        print("Employee Phone No.: ", i[3])
        print("Employee Address: ", i[4])
        print("Employee Post: ", i[5])
        print("Employee Salary: ", i[6])
        print("\n")
    press = input("Press Any key To Continue..")
    menu()

def Update_Employ():
    Id = input("Enter Employee Id: ")

    if(check_employee(Id) == False):
        print("Employee Record Not exists\nTry Again")
        press = input("Press Any Key To Continue..")
        menu()
    Email_Id = input("Enter Employee Email ID: ")
    Phone_no = input("Enter Employee Phone No.: ")
    Address = input("Enter Employee Address: ")
        
    sql = 'UPDATE students set Email_Id = %s, Phone_no = %s, Address = %s where Id = %s'
    data = (Email_Id, Phone_no, Address, Id)
    c = con.cursor()
    c.execute(sql, data)
    con.commit()
    print("Updated Employee Record")
    press = input("Press Any Key To Continue..")
    menu()

def Remove_Employ():
    Id = input("Enter Employee Id: ")
    if(check_employee(Id) == False):
        print("Employee Record Not exists\nTry Again")
        press = input("Press Any Key To Continue..")
        menu()
    sql = 'delete from students where Id = %s'
    data = (Id,)
    c = con.cursor()
    c.execute(sql, data)
    con.commit()
    print("Employee Removed")
    press = input("Press Any key To Continue..")
    menu()
        
def Search_Employ():
    Id = input("Enter Employee Id: ")
    # checking If Employee Id is Exit Or Not
    if(check_employee(Id) == False):
        print("Employee Record Not exists\nTry Again")
        press = input("Press Any Key To Continue..")
        menu()
    else:

        sql = 'select * from students where Id = %s'
        data = (Id,)
        c = con.cursor()
        c.execute(sql, data)
        r = c.fetchall()
        for i in r:
            print("Employee Id: ", i[0])
            print("Employee Name: ", i[1])
            print("Employee Email Id: ", i[2])
            print("Employee Phone No.: ", i[3])
            print("Employee Address: ", i[4])
            print("Employee Post: ", i[5])
            print("Employee Salary: ", i[6])
            print("\n")
        press = input("Press Any key To Continue..")
        menu()

def menu():
    print("1. Add Employee")
    print("2. Display Employee Record")
    print("3. Update Employee Record")
    print("5. Remove Employee Record")
    print("6. Search Employee Record")
 

    ch = int(input("Enter your Choice: "))
    if ch == 1:
        Add_Employ()
    elif ch == 2:

        Display_Employ()
    elif ch == 3:
        Update_Employ()
    elif ch == 5:
    
        Remove_Employ()
    elif ch == 6:
    
        Search_Employ()
    else:
        print("Invalid Choice!")
        press = input("Press Any key To Continue..")
        menu()


menu()