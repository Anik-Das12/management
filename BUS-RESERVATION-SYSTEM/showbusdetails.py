import mysql.connector as mycon
def data1():
        mydb=mycon.connect(host="localhost",user="root",passwd="12345",database="bus")
        mycursor=mydb.cursor()
        print("Show all the Bus Details")
        mycursor.execute("Select * from Busdetails")
        data=mycursor.fetchall()
        print("Book Id","Bus Name","From","To","Start","Stop","Total Seat","Price")
        for row in data:
              print(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7])
        mydb.commit()
        mydb.close()
