import mysql.connector as mycon
def data1():
        mydb=mycon.connect(host="localhost",user="root",passwd="12345",database="bus")
        mycursor=mydb.cursor()
        print("To Find Blank Seat")
        dateofjourney=input("Enter the Date of Journey:")
        bid=int(input("Enter Bus Id:"))
        seatno=int(input("Enter Seat No:"))
        status="Confirmed"
        sql="select * from passenger where dateofjourney=%s and bus_id=%s"
        val=(dateofjourney,bid)
        mycursor.execute(sql,val)
        row=mycursor.fetchone()
        if not row==None:
                print("Seat Already Booked")
                print("Pid","Name","Mobile Number","Date of Journey","Bus Id","Seat No","Status")
                print(row[0],row[1],row[2],row[3],row[4],row[5],row[6])
                return
        print("Yes,Seat is Available")
        pid=int(input("Enter a New Passenger Id:"))
        mycursor.execute("Select * from passenger where pid=%s",(pid,))
        data=mycursor.fetchone()
        if not data==None:
                print("Passenger Id Already Present:")
                return
        name=input("Enter a New Passenger Name:")
        mobile_number=input("Enter Mobile Number:")
        status="Confirmed"
        sql1="insert into passenger(pid,name,mobile_number,dateofjourney,bus_id,seat_no,status)values(%s,%s,%s,%s,%s,%s,%s)"
        val1=(pid,name,mobile_number,dateofjourney,bid,seatno,status)
        mycursor.execute(sql1,val1)
        mydb.commit()
        print(mycursor.rowcount,"record inserted")
        print("Detail information of Booked Seat")
        mycursor.execute("Select * from passenger where pid=%s",(pid,))
        row=mycursor.fetchone()
        print("Pid","Name","Mobile Number","Date of Journey","Bus Id","Seat No","Status")
        print(row[0],row[1],row[2],row[3],row[4],row[5],row[6])
        print()
        print()
        print("Bus Details")
        mycursor.execute("Select * from Busdetails where bid=%s",(bid,))
        row=mycursor.fetchone()
        print("Book Id","Bus Name","From","To","Start","Stop","Total Seat","Price")
        print(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7])
        print()
        print()
        print("Thanks for Booking...")
        mydb.commit()
        mydb.close()
        
