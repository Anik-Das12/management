import mysql.connector as mycon
def data1():
        mydb=mycon.connect(host="localhost",user="root",passwd="12345",database="bus")
        mycursor=mydb.cursor()
        print("To Cancel a Ticket")
        pid=int(input("Enter Passenger Id:"))
        mycursor.execute("select * from passenger where pid=%s",(pid,))
        data=mycursor.fetchone()
        if data==None:
                print("Passenger Id not found")
                return
        status="Cancelled"

        mycursor.execute("update passenger set status=%s where pid=%s",(status,pid))
        mydb.commit()
        print(mycursor.rowcount,"record Updated.")
        print("Ticket Cancelled")
        print("Details information of Cancelled Ticket")
        mycursor.execute("Select*from passenger where pid=%s",(pid,))
        row=mycursor.fetchone()
        print("Pid","Name","Mobile Number","Date of Journey","Bus Id","Seat No","Status")
        print(row[0],row[1],row[2],row[3],row[4],row[5],row[6])
        print()
        print()
        print("Bus Detaisl")
        mycursor.execute("Select *from busdetails where bid=%s",(row[4],))
        row=mycursor.fetchone()
        print("Book Id","Bus Name","From","To","Start","Stop","Total Seat","Price")
        print(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7])
        print()
        print()
        print(" Ticket Cancelled...")
        mydb.commit
        mydb.close()
        
        
        
