import mysql.connector as mycon
def data1():
        mydb=mycon.connect(host="localhost",user="12345",passwd="jssp",database="bus")
        mycursor=mydb.cursor()
        print("Show all the Bus Ticket Booking Details")
        mycursor.execute("Select * from passenger")
        data=mycursor.fetchall()
        print("Pid","Name","Mobile Number","Date of Journey","Bus Id","Seat No","Status")
        for row in data:
                        print(row[0],row[1],row[2],row[3],row[4],row[5],row[6])
        mydb.commit()
        mydb.close()
