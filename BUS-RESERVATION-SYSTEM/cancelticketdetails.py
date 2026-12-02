import mysql.connector as mycon
def data1():
        mydb=mycon.connect(host="localhost",user="root",passwd="12345",database="bus")
        mycursor=mydb.cursor()
        print("Show all the Cancelled Bus Ticket Details")
        mycursor.execute("select * from passenger where status=%s",("Cancelled",))
        data=mycursor.fetchall()
        print("Pid","Name","Mobile Number","Date of Journey","Bus Id","Seat No","Status")
        for row in data:
                print(row[0],row[1],row[2],row[3],row[4],row[5],row[6])
        mydb.commit()
        mydb.close()
        
