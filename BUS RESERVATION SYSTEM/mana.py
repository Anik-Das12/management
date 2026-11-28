import mysql.connector as mycon


def connect_to_mysql(database=None):
    if database is None:
        return mycon.connect(host="localhost", user="root", passwd="pokemon")
    return mycon.connect(
        host="localhost",
        user="root",
        passwd="pokemon",
        database=database,
    )


def create_database():
    mydb = connect_to_mysql()
    mycursor = mydb.cursor()
    mycursor.execute("CREATE DATABASE if not exists busmanagement")
    mycursor.execute("USE busmanagement")
    mycursor.execute("Create Table if not exists busdetails (bid int primary key,bname varchar(18),source varchar(25),destination varchar(25),start time,stop time,total_seat int,price int)")
    mycursor.execute("Create Table if not exists passenger(pid int primary key,name varchar(25),mobile_number varchar(10),dateofjourney date,bus_id int,seat_no int,status varchar(18))")
    print("Busmanagement database and Bus Details table and passenger table created")
    mydb.commit()
    mydb.close()


def add_bus():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()
    bid = int(input("Enter a New Bus Id"))
    mycursor.execute("select * from busdetails where bid=%s", (bid,))
    data = mycursor.fetchone()
    if data is not None:
        print("Bus Id Already Present:")
        mydb.close()
        return
    busname = input("Enter a New Bus Name:")
    source = input("Enter from City:")
    destination = input("Enter to City:")
    start = input("Enter Starting Time of the Journey:")
    stop = input("Enter Stoping Time of the Journey:")
    totalseats = int(input("Enter Total Seats of Bus:"))
    price = int(input("Enter Ticket Price in Rs:"))
    val = (bid, busname, source, destination, start, stop, totalseats, price)
    sql = "insert into busdetails(bid,bname,source,destination,start,stop,total_seat,price)values(%s,%s,%s,%s,%s,%s,%s,%s)"
    mycursor.execute(sql, val)
    mydb.commit()
    print(mycursor.rowcount, "Record Inserted")
    print("Show all the records")
    mycursor.execute("Select * from busdetails")
    data = mycursor.fetchall()
    print("Bus Id", "Bus Name", "source", "destination", "Start", "Stop", "Totalseat", "Price")
    for row in data:
        print(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7])
    mydb.close()


def book_ticket():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()
    print("To Find Blank Seat")
    dateofjourney = input("Enter the Date of Journey:")
    bid = int(input("Enter Bus Id:"))
    seatno = int(input("Enter Seat No:"))
    status = "Confirmed"
    sql = "select * from passenger where dateofjourney=%s and bus_id=%s"
    val = (dateofjourney, bid)
    mycursor.execute(sql, val)
    row = mycursor.fetchone()
    if row is not None:
        print("Seat Already Booked")
        print("Pid", "Name", "Mobile Number", "Date of Journey", "Bus Id", "Seat No", "Status")
        print(row[0], row[1], row[2], row[3], row[4], row[5], row[6])
        mydb.close()
        return
    print("Yes,Seat is Available")
    pid = int(input("Enter a New Passenger Id:"))
    mycursor.execute("Select * from passenger where pid=%s", (pid,))
    data = mycursor.fetchone()
    if data is not None:
        print("Passenger Id Already Present:")
        mydb.close()
        return
    name = input("Enter a New Passenger Name:")
    mobile_number = input("Enter Mobile Number:")
    status = "Confirmed"
    sql1 = "insert into passenger(pid,name,mobile_number,dateofjourney,bus_id,seat_no,status)values(%s,%s,%s,%s,%s,%s,%s)"
    val1 = (pid, name, mobile_number, dateofjourney, bid, seatno, status)
    mycursor.execute(sql1, val1)
    mydb.commit()
    print(mycursor.rowcount, "record inserted")
    print("Detail information of Booked Seat")
    mycursor.execute("Select * from passenger where pid=%s", (pid,))
    row = mycursor.fetchone()
    print("Pid", "Name", "Mobile Number", "Date of Journey", "Bus Id", "Seat No", "Status")
    print(row[0], row[1], row[2], row[3], row[4], row[5], row[6])
    print()
    print()
    print("Bus Details")
    mycursor.execute("Select * from Busdetails where bid=%s", (bid,))
    row = mycursor.fetchone()
    print("Book Id", "Bus Name", "From", "To", "Start", "Stop", "Total Seat", "Price")
    print(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7])
    print()
    print()
    print("Thanks for Booking...")
    mydb.close()


def cancel_ticket():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()
    print("To Cancel a Ticket")
    pid = int(input("Enter Passenger Id:"))
    mycursor.execute("select * from passenger where pid=%s", (pid,))
    data = mycursor.fetchone()
    if data is None:
        print("Passenger Id not found")
        mydb.close()
        return
    status = "Cancelled"
    mycursor.execute("update passenger set status=%s where pid=%s", (status, pid))
    mydb.commit()
    print(mycursor.rowcount, "record Updated.")
    print("Ticket Cancelled")
    print("Details information of Cancelled Ticket")
    mycursor.execute("Select*from passenger where pid=%s", (pid,))
    row = mycursor.fetchone()
    print("Pid", "Name", "Mobile Number", "Date of Journey", "Bus Id", "Seat No", "Status")
    print(row[0], row[1], row[2], row[3], row[4], row[5], row[6])
    print()
    print()
    print("Bus Detaisl")
    mycursor.execute("Select *from busdetails where bid=%s", (row[4],))
    row = mycursor.fetchone()
    print("Book Id", "Bus Name", "From", "To", "Start", "Stop", "Total Seat", "Price")
    print(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7])
    print()
    print()
    print(" Ticket Cancelled...")
    mydb.close()


def show_all_buses():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()
    print("Show all the Bus Details")
    mycursor.execute("Select * from Busdetails")
    data = mycursor.fetchall()
    print("Book Id", "Bus Name", "From", "To", "Start", "Stop", "Total Seat", "Price")
    for row in data:
        print(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7])
    mydb.close()


def show_all_bookings():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()
    print("Show all the Bus Ticket Booking Details")
    mycursor.execute("Select * from passenger")
    data = mycursor.fetchall()
    print("Pid", "Name", "Mobile Number", "Date of Journey", "Bus Id", "Seat No", "Status")
    for row in data:
        print(row[0], row[1], row[2], row[3], row[4], row[5], row[6])
    mydb.close()


def show_cancelled_tickets():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()
    print("Show all the Cancelled Bus Ticket Details")
    mycursor.execute("select * from passenger where status=%s", ("Cancelled",))
    data = mycursor.fetchall()
    print("Pid", "Name", "Mobile Number", "Date of Journey", "Bus Id", "Seat No", "Status")
    for row in data:
        print(row[0], row[1], row[2], row[3], row[4], row[5], row[6])
    mydb.close()


def search_bus_by_name():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()
    name = input("Enter Bus Name:")
    print("Show all the Bus Details by Name")
    mycursor.execute("Select * from busdetails where bname like concat(%s,'%')", (name,))
    data = mycursor.fetchall()
    count = mycursor.rowcount
    if count == 0:
        print("Sorry Record Not Found")
    else:
        print("Book Id", "Bus Name", "From", "To", "Start", "Stop", "Total Seat", "Price")
        for row in data:
            print(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7])
    mydb.close()


def search_passenger_by_name():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()
    name = input("Enter Passenger Name:")
    print("Show all the Passenger Details by Name")
    mycursor.execute("select * from passenger where name = %s", (name,))
    data = mycursor.fetchall()
    count = mycursor.rowcount
    if count == 0:
        print("Sorry Record Not Found")
    else:
        print("Pid", "Name", "Mobile Number", "Date of Journey", "Bus Id", "Seat No", "Status")
        for row in data:
            print(row[0], row[1], row[2], row[3], row[4], row[5], row[6])
    mydb.close()


def main():
    create_database()
    while True:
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

        try:
            ch = int(input("Enter your choice (from the above options):"))
        except ValueError:
            print("Please enter a valid number")
            continue

        if ch == 1:
            create_database()
        elif ch == 2:
            add_bus()
        elif ch == 3:
            book_ticket()
        elif ch == 4:
            cancel_ticket()
        elif ch == 5:
            show_all_buses()
        elif ch == 6:
            show_all_bookings()
        elif ch == 7:
            show_cancelled_tickets()
        elif ch == 8:
            search_bus_by_name()
        elif ch == 9:
            search_passenger_by_name()
        elif ch == 10:
            print("Thanks for using Bus Reservation System ......")
            break
        else:
            print("Please enter a valid number")

        input()


if __name__ == "__main__":
    main()
