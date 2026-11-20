# Bus Reservation Management System

This is a bus reservation management system built with Python and MySQL.

## Database setup

Install the Python dependency:

```powershell
pip install -r requirements.txt
```

Create the `management` database and tables using `database.txt`. The program
connects to MySQL on `localhost` as `root`. Start the program and enter the
MySQL password (`jssp`) when prompted:

```text
python main.py
```

On the first run, choose **Create First Admin Account** and set an admin
username and password. Then choose **Admin Login** to open the admin menu.
Additional admin accounts can be created from the admin menu.

If MySQL is not running or the database credentials are incorrect, the program
prints the connection error and exits.
