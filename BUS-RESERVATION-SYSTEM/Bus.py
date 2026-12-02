import mysql.connector as mycon


def connect_to_mysql(database=None):
    password="pokemon"
    
    if database is None:
        return mycon.connect(host="localhost", user="root", passwd=password)

    return mycon.connect(
        host="localhost",
        user="root",
        passwd=password,
        database=database,
    )


def create_database():
    mydb = connect_to_mysql()
    mycursor = mydb.cursor()

    mycursor.execute("CREATE DATABASE if not exists busmanagement")
    mycursor.execute("USE busmanagement")
    mycursor.execute(
        "CREATE TABLE IF NOT EXISTS busdetails ("
        "bid INT PRIMARY KEY, "
        "bname VARCHAR(18), "
        "source VARCHAR(25), "
        "destination VARCHAR(25), "
        "start TIME, "
        "stop TIME, "
        "total_seat INT, "
        "price INT)"
    )
    mycursor.execute(
        "CREATE TABLE IF NOT EXISTS passenger ("
        "pid INT NOT NULL AUTO_INCREMENT PRIMARY KEY, "
        "name VARCHAR(25), "
        "mobile_number VARCHAR(10), "
        "dateofjourney DATE, "
        "bus_id INT, "
        "seat_no INT, "
        "status VARCHAR(18))"
    )
    mycursor.execute("SHOW COLUMNS FROM passenger LIKE 'pid'")
    pid_column = mycursor.fetchone()
    if "auto_increment" not in (pid_column[5] or "").lower():
        mycursor.execute(
            "ALTER TABLE passenger MODIFY pid INT NOT NULL AUTO_INCREMENT"
        )

    print("Busmanagement database and Bus Details table and passenger table created")
    mydb.commit()
    mydb.close()


def add_bus():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()

    while True:
        try:
            bid = int(input("Enter a New Bus Id:").strip())
        except ValueError:
            print("Please enter a valid numeric bus ID.")
            continue

        if bid < 1:
            print("Bus ID must be a positive number.")
            continue

        mycursor.execute("select 1 from busdetails where bid=%s", (bid,))
        if mycursor.fetchone() is not None:
            print("Bus Id Already Present. Enter another bus ID.")
            continue
        break

    busname = input("Enter a New Bus Name:")
    source = input("Enter from City:")
    destination = input("Enter to City:")
    start = input("Enter Starting Time of the Journey:")
    stop = input("Enter Stoping Time of the Journey:")
    totalseats = int(input("Enter Total Seats of Bus:"))
    price = int(input("Enter Ticket Price in Rs:"))

    val = (bid, busname, source, destination, start, stop, totalseats, price)
    sql = (
        "insert into busdetails "
        "(bid,bname,source,destination,start,stop,total_seat,price) "
        "values(%s,%s,%s,%s,%s,%s,%s,%s)"
    )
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

    print("Search for a Bus")
    dateofjourney = input("Enter the Date of Journey (YYYY-MM-DD):").strip()
    source = input("Enter the From City:").strip()
    destination = input("Enter the To City:").strip()

    mycursor.execute(
        "SELECT bid, bname, start, stop, total_seat, price "
        "FROM busdetails "
        "WHERE source=%s AND destination=%s "
        "ORDER BY start",
        (source, destination),
    )
    buses = mycursor.fetchall()

    if not buses:
        print("No buses found for that route.")
        mydb.close()
        return

    print("\nAvailable buses:")
    for number, bus in enumerate(buses, start=1):
        print(
            f"{number}. {bus[1]} | Departs: {bus[2]} | Arrives: {bus[3]} "
            f"| Seats: {bus[4]} | Fare: Rs. {bus[5]}"
        )

    try:
        choice = int(input("Choose a bus number:"))
    except ValueError:
        print("Please enter a valid bus number.")
        mydb.close()
        return

    if choice < 1 or choice > len(buses):
        print("That bus choice is not available.")
        mydb.close()
        return

    selected_bus = buses[choice - 1]
    bid = selected_bus[0]

    while True:
        try:
            seatno = int(input("Enter Seat No:"))
        except ValueError:
            print("Please enter a valid seat number.")
            continue

        if seatno < 1 or seatno > selected_bus[4]:
            print(f"Seat number must be between 1 and {selected_bus[4]}.")
            continue

        mycursor.execute(
            "SELECT 1 FROM passenger "
            "WHERE dateofjourney=%s AND bus_id=%s AND seat_no=%s "
            "AND status=%s LIMIT 1",
            (dateofjourney, bid, seatno, "Confirmed"),
        )
        if mycursor.fetchone() is not None:
            print("That seat is already booked for this bus and date. Choose another seat.")
            continue
        break

    print("Seat is available.")
    name = input("Enter a New Passenger Name:")
    mobile_number = input("Enter Mobile Number:")
    status = "Confirmed"
    sql1 = (
        "insert into passenger "
        "(name,mobile_number,dateofjourney,bus_id,seat_no,status) "
        "values(%s,%s,%s,%s,%s,%s)"
    )
    val1 = (name, mobile_number, dateofjourney, bid, seatno, status)
    mycursor.execute(sql1, val1)
    pid = mycursor.lastrowid
    mydb.commit()

    print(mycursor.rowcount, "record inserted")
    print("Detail information of Booked Seat")
    mycursor.execute("Select * from passenger where pid=%s", (pid,))
    row = mycursor.fetchone()
    print(
        "Pid", "Name", "Mobile Number", "Date of Journey",
        "Bus Id", "Seat No", "Status",
    )
    print(row[0], row[1], row[2], row[3], row[4], row[5], row[6])

    print()
    print()
    print("Bus Details")
    mycursor.execute("Select * from busdetails where bid=%s", (bid,))
    row = mycursor.fetchone()
    print(
        "Book Id", "Bus Name", "From", "To",
        "Start", "Stop", "Total Seat", "Price",
    )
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
    print(
        "Pid", "Name", "Mobile Number", "Date of Journey",
        "Bus Id", "Seat No", "Status",
    )
    print(row[0], row[1], row[2], row[3], row[4], row[5], row[6])

    print()
    print()
    print("Bus Detaisl")
    mycursor.execute("Select *from busdetails where bid=%s", (row[4],))
    row = mycursor.fetchone()
    print(
        "Book Id", "Bus Name", "From", "To",
        "Start", "Stop", "Total Seat", "Price",
    )
    print(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7])

    print()
    print()
    print(" Ticket Cancelled...")
    mydb.close()


def show_all_buses():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()

    print("Show all the Bus Details")
    mycursor.execute("Select * from busdetails")
    data = mycursor.fetchall()
    print(
        "Book Id", "Bus Name", "From", "To",
        "Start", "Stop", "Total Seat", "Price",
    )

    for row in data:
        print(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7])

    mydb.close()


def show_all_bookings():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()

    print("Show all the Bus Ticket Booking Details")
    mycursor.execute("Select * from passenger")
    data = mycursor.fetchall()
    print(
        "Pid", "Name", "Mobile Number", "Date of Journey",
        "Bus Id", "Seat No", "Status",
    )

    for row in data:
        print(row[0], row[1], row[2], row[3], row[4], row[5], row[6])

    mydb.close()


def show_cancelled_tickets():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()

    print("Show all the Cancelled Bus Ticket Details")
    mycursor.execute("select * from passenger where status=%s", ("Cancelled",))
    data = mycursor.fetchall()
    print(
        "Pid", "Name", "Mobile Number", "Date of Journey",
        "Bus Id", "Seat No", "Status",
    )

    for row in data:
        print(row[0], row[1], row[2], row[3], row[4], row[5], row[6])

    mydb.close()


def search_bus_by_name():
    mydb = connect_to_mysql("busmanagement")
    mycursor = mydb.cursor()

    print("Show all the Bus Details by Name")
    while True:
        name = input("Enter Bus Name:").strip()
        if not name:
            print("Bus name cannot be empty. Please try again.")
            continue

        mycursor.execute(
            "SELECT bid, bname, source, destination, start, stop, total_seat, price "
            "FROM busdetails WHERE bname LIKE CONCAT(%s, '%')",
            (name,),
        )
        data = mycursor.fetchall()
        if not data:
            print("Sorry, no buses found with that name. Please try again.")
            continue
        break

    print(
        "Bus Id", "Bus Name", "Source", "Destination",
        "Start", "Stop", "Total Seats", "Price",
    )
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
        print(
            "Pid", "Name", "Mobile Number", "Date of Journey",
            "Bus Id", "Seat No", "Status",
        )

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


if __name__ == "__main__":
    main()
