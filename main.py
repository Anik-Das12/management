# Bus Reservation Management System

from datetime import datetime

import mysql.connector as mycon


mydb = None
mycursor = None


def get_menu_choice(prompt):
    """Read and validate a numeric menu choice."""
    try:
        return int(input(prompt).strip())
    except (TypeError, ValueError):
        print("Invalid choice. Please enter a number.")
        return None


def show_menu(title, options):
    """Display a numbered console menu."""
    print("\n" + "=" * 40)
    print(title)
    print("=" * 40)
    for number, name in options:
        print(f"{number}. {name}")
    print("=" * 40)


def feature_not_available(feature):
    print(f"{feature} is not implemented yet.")


# Authentication
def adduser():
    print("\nCreate Admin Account")
    username = input("Username: ").strip()
    password = input("Password: ")

    if not username or not password:
        print("Username and password cannot be empty.")
        return

    result = executequery(
        "INSERT INTO users (username, password_hash) VALUES (%s, %s)",
        (username, password),
    )
    if result == 1:
        print("Admin account created successfully.")


def login():
    print("\nAdmin Login")
    username = input("Username: ").strip()
    password = input("Password: ")

    if not username or not password:
        print("Username and password cannot be empty.")
        return False

    users = fetchdata(
        "SELECT user_id FROM users "
        "WHERE username = %s AND password_hash = %s AND role = %s",
        (username, password, "admin"),
    )
    if users is None:
        return False
    if not users:
        print("Invalid username or password.")
        return False

    print("Login successful.")
    return True


def logout():
    print("Logged out successfully.")


def showusers():
    feature_not_available("Show Users")


def changepassword():
    feature_not_available("Change Password")


def deleteuser():
    feature_not_available("Delete User")


# Bus management
def addbus():
    print("\nAdd New Bus")
    bus_number = input("Enter bus number: ").strip().upper()
    bus_name = input("Enter bus name: ").strip()
    bus_type = input("Enter bus type (AC/Non-AC): ").strip()

    try:
        total_seats = int(input("Enter total number of seats: "))
    except ValueError:
        print("Please enter a valid number of seats.")
        return

    if not bus_number or not bus_name or not bus_type:
        print("Bus number, bus name, and bus type cannot be empty.")
        return
    if len(bus_number) > 20 or len(bus_name) > 100 or len(bus_type) > 50:
        print("The bus details are too long.")
        return
    if total_seats <= 0:
        print("The total number of seats must be greater than zero.")
        return

    buses = fetchdata(
        "SELECT bus_id FROM buses WHERE bus_number = %s",
        (bus_number,),
    )
    if buses is None:
        return
    if buses:
        print("A bus with this bus number already exists.")
        return

    result = executequery(
        "INSERT INTO buses (bus_number, bus_name, bus_type, total_seats) "
        "VALUES (%s, %s, %s, %s)",
        (bus_number, bus_name, bus_type, total_seats),
    )
    if result == 1:
        print("Bus added successfully.")


def showbus():
    buses = fetchdata(
        "SELECT bus_id, bus_number, bus_name, bus_type, total_seats "
        "FROM buses ORDER BY bus_id"
    )
    if buses is None:
        return
    if not buses:
        print("No bus records found.")
        return

    print("\nAll Bus Details")
    print("{:<8} {:<20} {:<25} {:<15} {}".format(
        "Bus ID", "Bus Number", "Bus Name", "Bus Type", "Total Seats"
    ))
    for bus in buses:
        print("{:<8} {:<20} {:<25} {:<15} {}".format(
            bus[0], bus[1], bus[2], bus[3], bus[4]
        ))


def searchbus():
    print("\nSearch Bus")
    print("1. Search by bus ID")
    print("2. Search by bus number")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        try:
            bus_id = int(input("Enter bus ID: "))
        except ValueError:
            print("Please enter a valid bus ID.")
            return
        buses = fetchdata(
            "SELECT bus_id, bus_number, bus_name, bus_type, total_seats "
            "FROM buses WHERE bus_id = %s",
            (bus_id,),
        )
    elif choice == "2":
        bus_number = input("Enter bus number: ").strip().upper()
        if not bus_number:
            print("Bus number cannot be empty.")
            return
        buses = fetchdata(
            "SELECT bus_id, bus_number, bus_name, bus_type, total_seats "
            "FROM buses WHERE bus_number = %s",
            (bus_number,),
        )
    else:
        print("Invalid choice. Please select 1 or 2.")
        return

    if buses is None:
        return
    if not buses:
        print("Bus not found.")
        return

    print("\nBus Details")
    print("{:<8} {:<20} {:<25} {:<15} {}".format(
        "Bus ID", "Bus Number", "Bus Name", "Bus Type", "Total Seats"
    ))
    for bus in buses:
        print("{:<8} {:<20} {:<25} {:<15} {}".format(
            bus[0], bus[1], bus[2], bus[3], bus[4]
        ))


def updatebus():
    print("\nUpdate Bus Details")
    try:
        bus_id = int(input("Enter bus ID to update: "))
    except ValueError:
        print("Please enter a valid bus ID.")
        return

    buses = fetchdata(
        "SELECT bus_number, bus_name, bus_type, total_seats "
        "FROM buses WHERE bus_id = %s",
        (bus_id,),
    )
    if buses is None:
        return
    if not buses:
        print("Bus not found.")
        return

    bus_number = input("Enter new bus number: ").strip().upper()
    bus_name = input("Enter new bus name: ").strip()
    bus_type = input("Enter new bus type (AC/Non-AC): ").strip()
    try:
        total_seats = int(input("Enter new total number of seats: "))
    except ValueError:
        print("Please enter a valid number of seats.")
        return

    if not bus_number or not bus_name or not bus_type:
        print("Bus number, bus name, and bus type cannot be empty.")
        return
    if len(bus_number) > 20 or len(bus_name) > 100 or len(bus_type) > 50:
        print("The bus details are too long.")
        return
    if total_seats <= 0:
        print("The total number of seats must be greater than zero.")
        return

    duplicate = fetchdata(
        "SELECT bus_id FROM buses WHERE bus_number = %s AND bus_id <> %s",
        (bus_number, bus_id),
    )
    if duplicate is None:
        return
    if duplicate:
        print("A different bus already uses this bus number.")
        return

    new_details = (bus_number, bus_name, bus_type, total_seats)
    if new_details == buses[0]:
        print("No changes were made.")
        return

    result = executequery(
        "UPDATE buses SET bus_number = %s, bus_name = %s, "
        "bus_type = %s, total_seats = %s WHERE bus_id = %s",
        new_details + (bus_id,),
    )
    if result == 1:
        print("Bus details updated successfully.")


def deletebus():
    print("\nDelete Bus")
    try:
        bus_id = int(input("Enter bus ID to delete: "))
    except ValueError:
        print("Please enter a valid bus ID.")
        return

    buses = fetchdata(
        "SELECT bus_number, bus_name FROM buses WHERE bus_id = %s",
        (bus_id,),
    )
    if buses is None:
        return
    if not buses:
        print("Bus not found.")
        return

    trips = fetchdata(
        "SELECT trip_id FROM trips WHERE bus_id = %s",
        (bus_id,),
    )
    if trips is None:
        return
    if trips:
        print("This bus cannot be deleted because it has trip records.")
        return

    print("Bus:", buses[0][0], "-", buses[0][1])
    confirm = input("Are you sure you want to delete this bus? (y/n): ").strip().lower()
    if confirm != "y":
        print("Bus deletion cancelled.")
        return

    result = executequery(
        "DELETE FROM buses WHERE bus_id = %s",
        (bus_id,),
    )
    if result == 1:
        print("Bus deleted successfully.")


def checkbus():
    print("\nCheck Bus")
    print("1. Check by bus ID")
    print("2. Check by bus number")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        try:
            bus_id = int(input("Enter bus ID: "))
        except ValueError:
            print("Please enter a valid bus ID.")
            return
        buses = fetchdata(
            "SELECT bus_id FROM buses WHERE bus_id = %s",
            (bus_id,),
        )
    elif choice == "2":
        bus_number = input("Enter bus number: ").strip().upper()
        if not bus_number:
            print("Bus number cannot be empty.")
            return
        buses = fetchdata(
            "SELECT bus_id FROM buses WHERE bus_number = %s",
            (bus_number,),
        )
    else:
        print("Invalid choice. Please select 1 or 2.")
        return

    if buses is None:
        return
    if buses:
        print("Bus exists.")
    else:
        print("Bus does not exist.")


# Trip management
def addtrip():
    print("\nAdd New Trip")
    try:
        bus_id = int(input("Enter bus ID: "))
    except ValueError:
        print("Please enter a valid bus ID.")
        return

    buses = fetchdata(
        "SELECT bus_id FROM buses WHERE bus_id = %s",
        (bus_id,),
    )
    if buses is None:
        return
    if not buses:
        print("Bus not found. Add the bus before scheduling a trip.")
        return

    source = input("Enter source city: ").strip()
    destination = input("Enter destination city: ").strip()
    if not source or not destination:
        print("Source and destination cannot be empty.")
        return
    if len(source) > 100 or len(destination) > 100:
        print("Source and destination must be 100 characters or fewer.")
        return
    if source.lower() == destination.lower():
        print("Source and destination must be different.")
        return

    try:
        journey_date = datetime.strptime(
            input("Enter journey date (YYYY-MM-DD): ").strip(),
            "%Y-%m-%d",
        ).date()
        departure_time = datetime.strptime(
            input("Enter departure time (HH:MM): ").strip(),
            "%H:%M",
        ).time()
        arrival_time = datetime.strptime(
            input("Enter arrival time (HH:MM): ").strip(),
            "%H:%M",
        ).time()
    except ValueError:
        print("Enter a valid date and time in the requested format.")
        return

    try:
        fare = float(input("Enter ticket fare: "))
    except ValueError:
        print("Please enter a valid fare.")
        return
    if fare <= 0:
        print("Fare must be greater than zero.")
        return

    result = executequery(
        "INSERT INTO trips "
        "(bus_id, source, destination, journey_date, departure_time, arrival_time, fare) "
        "VALUES (%s, %s, %s, %s, %s, %s, %s)",
        (
            bus_id,
            source,
            destination,
            journey_date,
            departure_time,
            arrival_time,
            fare,
        ),
    )
    if result == 1:
        print("Trip scheduled successfully.")


def showtrips():
    trips = fetchdata(
        "SELECT trips.trip_id, buses.bus_number, trips.source, "
        "trips.destination, trips.journey_date, trips.departure_time, "
        "trips.arrival_time, trips.fare, trips.status "
        "FROM trips JOIN buses ON trips.bus_id = buses.bus_id "
        "ORDER BY trips.journey_date, trips.departure_time"
    )
    if trips is None:
        return
    if not trips:
        print("No trip records found.")
        return

    print("\nAll Scheduled Trips")
    print("{:<8} {:<15} {:<18} {:<18} {:<12} {:<10} {:<10} {:<10} {}".format(
        "Trip ID", "Bus Number", "Source", "Destination", "Date",
        "Departure", "Arrival", "Fare", "Status"
    ))
    for trip in trips:
        print("{:<8} {:<15} {:<18} {:<18} {:<12} {:<10} {:<10} {:<10} {}".format(
            trip[0], trip[1], trip[2], trip[3], trip[4], trip[5],
            trip[6], trip[7], trip[8]
        ))


def searchtrip():
    feature_not_available("Search Trips")


def updatetrip():
    feature_not_available("Update Trip")


def canceltrip():
    feature_not_available("Cancel Trip")


def checktrip():
    feature_not_available("Check Trip")


# Passenger management
def addpassenger():
    feature_not_available("Add Passenger")


def showpassengers():
    feature_not_available("View Passengers")


def searchpassenger():
    feature_not_available("Search Passenger")


def updatepassenger():
    feature_not_available("Update Passenger")


def deletepassenger():
    feature_not_available("Delete Passenger")


# Booking and ticket operations
def searchavailablebus():
    feature_not_available("Search Available Bus")


def checkseatavailability():
    feature_not_available("Check Seat Availability")


def showavailableseats():
    feature_not_available("View Available Seats")


def bookticket():
    feature_not_available("Book Ticket")


def calculatesfare():
    feature_not_available("Calculate Fare")


def assignseats():
    feature_not_available("Assign Seats")


def showbooking():
    feature_not_available("View Bookings")


def searchbooking():
    feature_not_available("Search Booking")


def cancelbooking():
    feature_not_available("Cancel Booking")


def updatebooking():
    feature_not_available("Update Booking")


def generateticket():
    feature_not_available("Generate Ticket")


def showticket():
    feature_not_available("View Ticket")


def printticket():
    feature_not_available("Print Ticket")


def searchticket():
    feature_not_available("Search Ticket")


# Reports
def showallbookings():
    feature_not_available("View All Bookings")


def showcancelledbookings():
    feature_not_available("View Cancelled Bookings")


def searchbookingbydate():
    feature_not_available("Search Bookings by Date")


def showdailycollection():
    feature_not_available("View Daily Collection")


def showtripoccupancy():
    feature_not_available("View Trip Occupancy")


def showbusreport():
    feature_not_available("View Bus Report")


# Database
def connectdb():
    global mydb, mycursor

    if mydb is not None and mydb.is_connected():
        return True

    try:
        password = input("Enter MySQL password: ")
        mydb = mycon.connect(
            host="localhost",
            user="root",
            passwd=password,
            database="management",
        )
        mycursor = mydb.cursor()
        print("Connected to the management database.")
        return True
    except mycon.Error as error:
        mydb = None
        mycursor = None
        print(f"Database connection failed: {error}")
        return False


def closedb():
    global mydb, mycursor

    if mydb is not None and mydb.is_connected():
        mydb.close()
        print("Database connection closed.")
    mydb = None
    mycursor = None


def executequery(query, params=None):
    if mydb is None or mycursor is None or not mydb.is_connected():
        print("Cannot execute query: database is not connected.")
        return None

    try:
        if params:
            mycursor.execute(query, params)
        else:
            mycursor.execute(query)
        mydb.commit()
        return mycursor.rowcount
    except mycon.Error as error:
        mydb.rollback()
        print(f"Database query failed: {error}")
        return None


def fetchdata(query, params=None):
    if mydb is None or mycursor is None or not mydb.is_connected():
        print("Cannot fetch data: database is not connected.")
        return None

    try:
        if params:
            mycursor.execute(query, params)
        else:
            mycursor.execute(query)
        return mycursor.fetchall()
    except mycon.Error as error:
        print(f"Database query failed: {error}")
        return None


def checkconnection():
    if mydb is not None and mydb.is_connected():
        print("Database connection is active.")
        return True
    print("Database is not connected.")
    return False


# Submenus
def busmenu():
    options = [
        (1, "Add Bus"),
        (2, "View Buses"),
        (3, "Search Bus"),
        (4, "Update Bus"),
        (5, "Delete Bus"),
        (6, "Back"),
    ]
    actions = {
        1: addbus,
        2: showbus,
        3: searchbus,
        4: updatebus,
        5: deletebus,
    }

    while True:
        show_menu("BUS MANAGEMENT", options)
        choice = get_menu_choice("Enter your choice: ")
        if choice == 6:
            return
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please select 1 to 6.")


def tripmenu():
    options = [
        (1, "Add Trip"),
        (2, "View Trips"),
        (3, "Search Trips"),
        (4, "Update Trip"),
        (5, "Cancel Trip"),
        (6, "Back"),
    ]
    actions = {
        1: addtrip,
        2: showtrips,
        3: searchtrip,
        4: updatetrip,
        5: canceltrip,
    }

    while True:
        show_menu("TRIP MANAGEMENT", options)
        choice = get_menu_choice("Enter your choice: ")
        if choice == 6:
            return
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please select 1 to 6.")


def passengermenu():
    options = [
        (1, "Add Passenger"),
        (2, "View Passengers"),
        (3, "Search Passenger"),
        (4, "Update Passenger"),
        (5, "Delete Passenger"),
        (6, "Back"),
    ]
    actions = {
        1: addpassenger,
        2: showpassengers,
        3: searchpassenger,
        4: updatepassenger,
        5: deletepassenger,
    }

    while True:
        show_menu("PASSENGER MANAGEMENT", options)
        choice = get_menu_choice("Enter your choice: ")
        if choice == 6:
            return
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please select 1 to 6.")


def bookingmenu():
    options = [
        (1, "Check Seat Availability"),
        (2, "Book Ticket"),
        (3, "View All Bookings"),
        (4, "Search Booking"),
        (5, "Search Ticket"),
        (6, "Cancel Booking"),
        (7, "Back"),
    ]
    actions = {
        1: checkseatavailability,
        2: bookticket,
        3: showbooking,
        4: searchbooking,
        5: searchticket,
        6: cancelbooking,
    }

    while True:
        show_menu("BOOKING AND TICKET MANAGEMENT", options)
        choice = get_menu_choice("Enter your choice: ")
        if choice == 7:
            return
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please select 1 to 7.")


def reportmenu():
    options = [
        (1, "View All Bookings"),
        (2, "Search Bookings by Date"),
        (3, "View Cancelled Bookings"),
        (4, "View Daily Collection"),
        (5, "View Trip Occupancy"),
        (6, "View Bus Report"),
        (7, "Back"),
    ]
    actions = {
        1: showallbookings,
        2: searchbookingbydate,
        3: showcancelledbookings,
        4: showdailycollection,
        5: showtripoccupancy,
        6: showbusreport,
    }

    while True:
        show_menu("REPORTS", options)
        choice = get_menu_choice("Enter your choice: ")
        if choice == 7:
            return
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please select 1 to 7.")


def adminmenu():
    options = [
        (1, "Manage Buses"),
        (2, "Manage Trips"),
        (3, "Manage Passengers"),
        (4, "Book Ticket"),
        (5, "Search Booking / Print Ticket"),
        (6, "Cancel Booking"),
        (7, "View Reports"),
        (8, "Change Password"),
        (9, "Add Admin Account"),
        (10, "Logout"),
    ]
    actions = {
        1: busmenu,
        2: tripmenu,
        3: passengermenu,
        4: bookticket,
        5: bookingmenu,
        6: cancelbooking,
        7: reportmenu,
        8: changepassword,
        9: adduser,
    }

    while True:
        show_menu("ADMIN MENU", options)
        choice = get_menu_choice("Enter your choice: ")
        if choice == 10:
            logout()
            return
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please select 1 to 10.")


def mainmenu():
    while True:
        admin_status = fetchdata(
            "SELECT COUNT(*) FROM users WHERE role = %s", ("admin",)
        )
        if admin_status is None:
            return

        options = [
            (1, "Admin Login"),
            (2, "Search Trips"),
            (3, "Exit"),
        ]
        if admin_status[0][0] == 0:
            options.append((4, "Create First Admin Account"))

        show_menu("BUS RESERVATION MANAGEMENT SYSTEM", options)
        choice = get_menu_choice("Enter your choice: ")

        if choice == 1:
            if login():
                adminmenu()
        elif choice == 2:
            searchtrip()
        elif choice == 3:
            print("Thank you for using the Bus Reservation Management System.")
            return
        elif choice == 4 and admin_status[0][0] == 0:
            adduser()
        else:
            print(f"Invalid choice. Please select 1 to {len(options)}.")


def main():
    if not connectdb():
        return
    try:
        mainmenu()
    finally:
        closedb()


if __name__ == "__main__":
    main()
