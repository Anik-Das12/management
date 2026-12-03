# Bus Reservation System

A menu-driven Python command-line application for managing buses and ticket
bookings. This project documentation covers only
`BUS-RESERVATION-SYSTEM/Bus.py`; the other Python files in this repository are
not part of this program.

## Requirements

- Python 3
- MySQL Server
- `mysql-connector-python`

Install the Python dependency:

```bash
pip install -r requirements.txt
```

## Database configuration

`Bus.py` connects to MySQL on `localhost` using the `root` account and creates
a database named `busmanagement` when it starts.

Before running the program, edit `BUS-RESERVATION-SYSTEM/Bus.py` and define the
MySQL connection password in the `connect_to_mysql()` function. Replace the
current password placeholder with your MySQL `root` password. For example:

```python
password = "your_mysql_password"
```

The MySQL account must have permission to create the `busmanagement` database
and its tables.

## Run the application

From the repository root:

```bash
python "BUS-RESERVATION-SYSTEM/Bus.py"
```

The program creates the database and the required tables automatically, then
shows the following menu:

| Choice | Action |
|---:|---|
| 1 | Create the database and tables |
| 2 | Add a new bus |
| 3 | Book a new ticket |
| 4 | Cancel a ticket |
| 5 | Show all bus details |
| 6 | Show all ticket bookings |
| 7 | Show cancelled tickets |
| 8 | Search buses by name |
| 9 | Search passengers by name |
| 10 | Exit |

## Database schema

### `busdetails`

| Column | Type | Description |
|---|---|---|
| `bid` | `INT PRIMARY KEY` | Unique bus ID |
| `bname` | `VARCHAR(18)` | Bus name |
| `source` | `VARCHAR(25)` | Departure city |
| `destination` | `VARCHAR(25)` | Arrival city |
| `start` | `TIME` | Departure time |
| `stop` | `TIME` | Arrival time |
| `total_seat` | `INT` | Number of seats |
| `price` | `INT` | Ticket price |

### `passenger`

| Column | Type | Description |
|---|---|---|
| `pid` | `INT AUTO_INCREMENT PRIMARY KEY` | Passenger/booking ID |
| `name` | `VARCHAR(25)` | Passenger name |
| `mobile_number` | `VARCHAR(10)` | Mobile number |
| `dateofjourney` | `DATE` | Journey date |
| `bus_id` | `INT` | Bus ID |
| `seat_no` | `INT` | Seat number |
| `status` | `VARCHAR(18)` | `Confirmed` or `Cancelled` |

## Features

- Create the database and tables.
- Add buses with routes, times, seat counts, and fares.
- Search for buses by route or name.
- Book a seat after validating the seat number and availability.
- Cancel a booking while retaining its record.
- View buses, all bookings, or cancelled bookings.
- Search bookings by passenger name.

## Notes

- Booking availability is checked for the journey date, bus ID, seat number,
  and `Confirmed` status.
- Cancelled tickets remain in the `passenger` table.
- Bus IDs and passenger IDs are managed according to the database input and
  schema in `Bus.py`.
- The program should be run from a terminal because it uses `input()` and
  prints text output.

## Implementation documentation

This section documents the implementation in
`BUS-RESERVATION-SYSTEM/Bus.py`.

### Database connection

`connect_to_mysql(database=None)` connects to MySQL on `localhost` as the
`root` user. It currently contains a placeholder where the password must be
assigned, so `password` must be defined before running the program. When a
database name is supplied, the connection also selects that database.

The application database is `busmanagement`. `create_database()` creates the
database when needed, selects it, and creates `busdetails` and `passenger`
when needed. Existing records are preserved.

### Database schema

#### `busdetails`

| Column | MySQL type | Purpose |
|---|---|---|
| `bid` | `INT PRIMARY KEY` | Manually entered, unique bus identifier |
| `bname` | `VARCHAR(18)` | Bus name |
| `source` | `VARCHAR(25)` | Departure city |
| `destination` | `VARCHAR(25)` | Arrival city |
| `start` | `TIME` | Journey start time |
| `stop` | `TIME` | Journey end time |
| `total_seat` | `INT` | Total seat capacity |
| `price` | `INT` | Ticket price |

#### `passenger`

| Column | MySQL type | Purpose |
|---|---|---|
| `pid` | `INT AUTO_INCREMENT PRIMARY KEY` | Booking/passenger identifier |
| `name` | `VARCHAR(25)` | Passenger name |
| `mobile_number` | `VARCHAR(10)` | Passenger mobile number |
| `dateofjourney` | `DATE` | Date of travel |
| `bus_id` | `INT` | Selected bus identifier |
| `seat_no` | `INT` | Selected seat number |
| `status` | `VARCHAR(18)` | `Confirmed` or `Cancelled` |

The program does not create a foreign key between `passenger.bus_id` and
`busdetails.bid`. It also does not add a unique constraint for a seat on a
particular bus and travel date.

### Functions

#### `connect_to_mysql(database=None)`

Creates and returns a MySQL connection. If no database is provided, it
connects to the MySQL server so `create_database()` can create and select
`busmanagement`. If a database is supplied, it connects directly to that
database.

#### `create_database()`

Creates `busmanagement` when needed, creates the `busdetails` and `passenger`
tables if they do not exist, repairs the `pid` column if necessary, and commits
the changes.

#### `add_bus()`

Prompts for a bus ID and verifies that it is not already in use. It then
prompts for the bus name, route, start and stop times, seat capacity, and
price. It inserts the bus and displays all bus records.

#### `book_ticket()`

Prompts for a journey date, source city, and destination city. It lists
matching buses and lets the user select one, then validates the seat number
against the bus capacity and checks whether the same seat is already confirmed
for that bus and date.

After the passenger name and mobile number are entered, the database generates
the passenger ID and the booking is shown together with the bus details.

#### `cancel_ticket()`

Prompts for a passenger ID and marks the matching booking as `Cancelled`. The
passenger row is retained rather than deleted, and the cancelled booking and
bus details are displayed.

#### `show_all_buses()`

Reads and prints every row in `busdetails`.

#### `show_all_bookings()`

Reads and prints every passenger/booking row, including cancelled records.

#### `show_cancelled_tickets()`

Reads and prints passenger rows whose status is `Cancelled`.

#### `search_bus_by_name()`

Prompts for a bus name prefix and prints buses whose `bname` starts with that
text.

#### `search_passenger_by_name()`

Prompts for a passenger name and prints exact-name matches.

#### `main()`

Creates the database and tables when the program starts, then repeatedly
displays the menu. Choices 1 through 9 call the setup, bus, booking,
cancellation, listing, and search functions. Choice 10 exits. Invalid
non-numeric menu input is reported and prompts the user again.

The `if __name__ == "__main__":` block calls `main()` when `Bus.py` is run
directly.

### Operational notes

- A running MySQL server and the `mysql-connector-python` package are required.
- The MySQL account must be able to create the `busmanagement` database and
  tables.
- Bus IDs are supplied by the user. Passenger IDs are generated automatically
  with MySQL `AUTO_INCREMENT`.
- The program uses parameterized values for many of its database queries.
- Input validation is not complete. Invalid dates, times, or inconsistent
  database values may cause database errors or incorrect behavior.
