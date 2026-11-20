# Bus Reservation Management System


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
    feature_not_available("Add User")


def login():
    print("\nAdmin Login")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if not username or not password:
        print("Username and password cannot be empty.")
        return False

    print("Database authentication is not implemented yet.")
    return False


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
    feature_not_available("Add Bus")


def showbus():
    feature_not_available("View Buses")


def searchbus():
    feature_not_available("Search Bus")


def updatebus():
    feature_not_available("Update Bus")


def deletebus():
    feature_not_available("Delete Bus")


def checkbus():
    feature_not_available("Check Bus")


# Trip management
def addtrip():
    feature_not_available("Add Trip")


def showtrips():
    feature_not_available("View Trips")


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


# Database placeholders
def connectdb():
    feature_not_available("Database Connection")


def closedb():
    feature_not_available("Close Database Connection")


def executequery():
    feature_not_available("Execute Query")


def fetchdata():
    feature_not_available("Fetch Data")


def checkconnection():
    feature_not_available("Check Database Connection")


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
        (9, "Logout"),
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
    }

    while True:
        show_menu("ADMIN MENU", options)
        choice = get_menu_choice("Enter your choice: ")
        if choice == 9:
            logout()
            return
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please select 1 to 9.")


def mainmenu():
    options = [
        (1, "Admin Login"),
        (2, "Search Trips"),
        (3, "Exit"),
    ]

    while True:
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
        else:
            print("Invalid choice. Please select 1 to 3.")


def main():
    mainmenu()


if __name__ == "__main__":
    main()
