#MENU DRIVEN PROGRAM FOR BUS TICKET BOOKING SYSTEM
import mysql.connector as mycon
import create
import businsert
import bookticket
import cancelticket
import showbusdetails
import showbusbookdetails
import cancelticketdetails
import searchbusbyname
import searchpassengerbyname
create.data1()
mydb=mycon.connect(host="localhost",user="root",passwd="12345",database="bus")
mycursor=mydb.cursor()
while(1):
        print("------------------------------------------------------------------------------------------")
        print("                          BUS TICKET BOOKING SYSTEM                               ")
        print("------------------------------------------------------------------------------------------")
        print("         1. TO CREATE BUS DATABASE AND BUSDETAILS TABLE AND PASSENGER TABLE")
        print("         2. TO ADD A NEW BUS DETAILS")
        print("         3. TO BOOK A NEW TICKET")
        print("         4. TO CANCEL A TICKET")
        print("         5. TO SHOW ALL THE BUS DETAILS")
        print("         6. TO SHOW ALL THE DETAILS OF BUS TICKET BOOKING")
        print("         7. TO SHOW ALL THE DETAILS OF CANCEL BUS TICKETS")
        print("         8. TO SEARCH BUS DETAILS BY NAME ")
        print("         9. TO SEARCH PASSENGER DETAILS BY NAME ")
        print("        10. EXIT ")
        print("------------------------------------------------------------------------------------------")
        print("------------------------------------------------------------------------------------------")
        ch=int(input("Enter your choice (from the above   options):"))

        if ch==1:
                create.data1()
                input()
        if ch==2:
                businsert.data1()
                input()
        if ch==3:
                bookticket.data1()
                input()
        if ch==4:
                cancelticket.data1()
                input()
        if ch==5:
                showbusdetails.data1()
                input()
        if ch==6:
                showbusbookdetails.data1()
                input()
        if ch==7:
                cancelticketdetails.data1()
                input()
        if ch==8:
                searchbusbyname.data1()
                input()
        if ch==9:
                searchpassengerbyname.data1()
                input()
        if ch==10:
                print("Thanks for using Bus Reservation System ......")
                break
        else:
                print("Please enter a valid number")
mydb.close()
