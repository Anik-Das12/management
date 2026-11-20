import mysql.connector as mycon
def data1():
        mydb=mycon.connect(host="localhost",user="root",passwd="12345",database="bus")
        mycursor=mydb.cursor()
        name=input("Enter Passenger Name:")
        print("Show all the Passenger Details by Name")
        mycursor.execute("select * from passenger where name = %s",(name,))
        data=mycursor.fetchall()
        count=mycursor.rowcount
        if count==0:
                print("Sorry Record Not Found")
        else:
                print("Pid","Name","Mobile Number","Date of Journey","Bus Id","Seat No","Status")
                for row in data:
                        print(row[0],row[1],row[2],row[3],row[4],row[5],row[6])

        mydb.commit()
        mydb.close()
                

        
