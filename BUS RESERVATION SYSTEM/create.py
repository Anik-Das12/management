import mysql.connector as mycon
def data1():
        mydb=mycon.connect(host="localhost",user="root",passwd="12345")
        mycursor=mydb.cursor()
        mycursor.execute("CREATE DATABASE if not exists bus")
        mycursor.execute("Use Bus")        
        mycursor.execute("Create Table if not exists busdetails (bid int primary key,bname varchar(18),source varchar(25),destination varchar(25),start time,stop time,total_seat int,price int)")
        mycursor.execute("Create Table if not exists passenger(pid int primary key,name varchar(25),mobile_number varchar(10),dateofjourney date,bus_id int,seat_no int,status varchar(18))")
        print("Bus Database and Bus Details table and passenger table Created")
        mydb.commit()
        mydb.close()    
                         
                         























        
