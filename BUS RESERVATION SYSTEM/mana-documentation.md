# Bus Reservation System (`mana.py`)

This document describes only the program implemented in `mana.py`. The program
is a command-line bus reservation system that uses MySQL to store bus and
passenger records.

## Database connection

The `connect_to_mysql(database=None)` function connects to MySQL on
`localhost` as the `root` user. Its connection password is hardcoded in the
Python source. When a database name is provided, the function also selects
that database; otherwise, it connects without selecting a database.

The application database is named `busmanagement`. The code creates it if it
does not exist, then selects it before creating its tables. Keep database
credentials out of shared documentation and source control where possible.

## Database schema

`create_database()` creates the database and two tables if they do not already
exist. It does not delete existing records.

### `busdetails`

| Column | MySQL type | Purpose |
|---|---|---|
| `bid` | `INT PRIMARY KEY` | Manually entered bus identifier; unique per bus. |
| `bname` | `VARCHAR(18)` | Bus name. |
| `source` | `VARCHAR(25)` | Departure city. |
| `destination` | `VARCHAR(25)` | Arrival city. |
| `start` | `TIME` | Journey start time. |
| `stop` | `TIME` | Journey end/stop time. |
| `total_seat` | `INT` | Total seats entered for the bus. |
| `price` | `INT` | Ticket price entered for the bus. |

### `passenger`

| Column | MySQL type | Purpose |
|---|---|---|
| `pid` | `INT PRIMARY KEY` | Manually entered passenger identifier; unique per record. |
| `name` | `VARCHAR(25)` | Passenger name. |
| `mobile_number` | `VARCHAR(10)` | Passenger mobile number. |
| `dateofjourney` | `DATE` | Date of travel. |
| `bus_id` | `INT` | Bus identifier entered for the booking. |
| `seat_no` | `INT` | Seat number entered for the booking. |
| `status` | `VARCHAR(18)` | Booking state, set to `Confirmed` or `Cancelled` by the program. |

The code does not define a foreign key between `passenger.bus_id` and
`busdetails.bid`. It also does not define a unique constraint for a seat on a
particular bus and travel date.

## Functions

### `connect_to_mysql(database=None)`

Creates and returns a MySQL connection. If called without a database, it
connects to the MySQL server so `create_database()` can create and select
`busmanagement`. If a database is supplied, it connects directly to that
database. All other data-management functions connect to `busmanagement`.

### `create_database()`

Creates `busmanagement` when needed, selects it, and creates the `busdetails`
and `passenger` tables when needed. It commits the changes and closes the
connection.

### `add_bus()`

Prompts for a bus ID and checks whether that ID already exists. If it is
unused, it asks for the bus name, route, start and stop times, seat capacity,
and price. It inserts the bus, commits the insert, and prints all bus records.

### `book_ticket()`

Prompts for a journey date, bus ID, seat number, passenger ID, passenger name,
and mobile number. If it proceeds, it inserts a passenger row with status
`Confirmed`, then prints the booking and the matching bus details.

**Important current behavior:** the availability query checks whether *any*
passenger record exists for the same journey date and bus ID. If one exists,
the function reports that the seat is already booked and stops; it does not
check the requested seat number. Consequently, this implementation allows at
most one booking per bus and date, rather than multiple seats. It also does
not verify that the bus exists or that the requested seat is within the
bus's capacity.

### `cancel_ticket()`

Prompts for a passenger ID. If found, it updates that row's status to
`Cancelled`, commits the change, and prints the passenger and associated bus
details. The passenger row is retained; cancellation does not delete it.

### `show_all_buses()`

Reads and prints every row in `busdetails`.

### `show_all_bookings()`

Reads and prints every row in `passenger`, including cancelled records.

### `show_cancelled_tickets()`

Reads and prints passenger records whose status is `Cancelled`.

### `search_bus_by_name()`

Prompts for a bus name prefix and prints buses whose `bname` starts with that
text. If no rows match, it prints a not-found message.

### `search_passenger_by_name()`

Prompts for a passenger name and prints records with an exact name match. If
no rows match, it prints a not-found message.

### `main()`

Creates the database and tables when the program starts, then repeatedly
displays the menu. Choices 1–9 call the corresponding setup, bus, booking,
cancellation, listing, or search function. Choice 10 exits. Non-numeric menu
input is caught and prompts the user to enter a valid number. After each
non-exit choice, the program waits for input before showing the menu again.

The `if __name__ == "__main__":` block calls `main()` when `mana.py` is run
directly.

## Menu reference

| Choice | Action |
|---:|---|
| 1 | Create the database and tables |
| 2 | Add a bus |
| 3 | Book a ticket |
| 4 | Cancel a ticket |
| 5 | Show all buses |
| 6 | Show all passenger/booking records |
| 7 | Show cancelled tickets |
| 8 | Search buses by name prefix |
| 9 | Search passengers by exact name |
| 10 | Exit |

## Operational notes

- The program requires a running MySQL server and the `mysql.connector`
  Python package.
- The MySQL account must be able to create the `busmanagement` database and
  create tables in it.
- Bus IDs and passenger IDs are supplied by the user; they are not generated
  automatically.
- The program uses parameterized values for its data queries and updates.
- The source does not validate all entered values (for example, dates, times,
  seat ranges, or whether the selected bus exists). Invalid or inconsistent
  values may cause database errors or incorrect booking behavior.
