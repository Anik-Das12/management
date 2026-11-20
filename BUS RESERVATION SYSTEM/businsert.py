import mysql.connector as mycon
def data1():
        mydb=mycon.connect(host="localhost",user="root",passwd="12345",database="bus")
        mycursor=mydb.cursor()
        bid=int(input("Enter a New Bus Id"))
        mycursor.execute("select * from busdetails where bid=%s",(bid,))
        data=mycursor.fetchone()
        if not data==None:
                print("Bus Id Already Present:")
                return
        busname=input("Enter a New Bus Name:")
        source=input("Enter from City:")
        destination=input("Enter to City:")
        start=input("Enter Starting Time of the Journey:")
        stop=input("Enter Stoping Time of the Journey:")
        totalseats=int(input("Enter Total Seats of Bus:"))
        price=int(input("Enter Ticket Price in Rs:"))
        val=(bid,busname,source,destination,start,stop,totalseats,price)
        sql="insert into busdetails(bid,bname,source,destination,start,stop,total_seat,price)values(%s,%s,%s,%s,%s,%s,%s,%s)"
        mycursor.execute(sql,val)
        mydb.commit()
        print(mycursor.rowcount,"Record Inserted")
        print("Show all the records")
        mycursor.execute("Select * from busdetails")
        data=mycursor.fetchall()
        print ("Bus Id","Bus Name","source","destination","Start","Stop","Totalseat","Price")
        for row in data:
              print(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7])
        mydb.commit()
        mydb.close()

