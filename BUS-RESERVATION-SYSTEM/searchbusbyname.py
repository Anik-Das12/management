import mysql.connector as mycon
def data1():
        mydb=mycon.connect(host="localhost",user="root",passwd="12345",database="bus")
        mycursor=mydb.cursor()
        name=input("Enter Bus Name:")
        print("Show all the Bus Details by Name")
        mycursor.execute("Select * from busdetails where bname like concat(%s,'%')",(name,))
        data=mycursor.fetchall()
        count=mycursor.rowcount
        if count==0:
                print("Sorry Record Not Found")
        else:
               print("Book Id","Bus Name","From","To","Start","Stop","Total Seat","Price") 
        for row in data:
               print(row[0],row[1],row[2],row[3],row[4],row[5],row[6])
        mydb.commit()
        mydb.close()
                

        
