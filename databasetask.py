import mysql.connector
dbconnection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kirubashinI@",
    database="suban"
)
empid = int(input("Enter your employee id:"))
empname = input("Enter employee name: ")
empdepartment = input("Enter department name: ")



if(dbconnection.is_connected()):
    cursor = dbconnection.cursor()
    insert = "insert into employee_details(empid,empname,empdepartment) values(%s,%s,%s)"
    values =(empid,empname,empdepartment)
    cursor.execute(insert,values)
    dbconnection.commit()

    cursor = dbconnection.cursor()
    cursor.execute("select * from employee_details")
    result = cursor.fetchall()
    for row in result:
        print(row)

    sql ="update employee_details set empid=%s where empname=%s"
    values =(1,"kriubashini")
    cursor.execute(sql,values)
    dbconnection.commit()

