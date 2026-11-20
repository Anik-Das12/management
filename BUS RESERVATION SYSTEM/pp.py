import mysql.connector as mycon
mydb=mycon.connect(host="localhost",user="root",passwd="12345")
mycursor=mydb.cursor()
print("ok")
        
