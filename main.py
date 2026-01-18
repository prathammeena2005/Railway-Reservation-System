import mysql.connector
from datetime import date

#Database Connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",               
        password="your_password_here",      
        database="railway"         
    )

#Passenger Operation
def add_passenger():
    name = input("Enter Passenger Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender (Male/Female): ")
    phone = input("Enter Phone No: ")
    email = input("Enter Email: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO Passenger (Name, Age, Gender, Phone_no, Email)
        VALUES (%s, %s, %s, %s, %s)
    """, (name, age, gender, phone, email))
    conn.commit()
    print("Passenger added successfully!\n")
    cur.close()
    conn.close()

def view_passengers():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM Passenger")
    rows = cur.fetchall()
    print("\n--- Passenger List ---")
    for r in rows:
        print(f"ID: {r[0]}, Name: {r[1]}, Age: {r[2]}, Gender: {r[3]}, Phone: {r[4]}, Email: {r[5]}")
    print()
    cur.close()
    conn.close()

# Train Operation
def add_train():
    name = input("Enter Train Name: ")
    src = input("Enter Source: ")
    dest = input("Enter Destination: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO Train (Train_name, Source, Destination)
        VALUES (%s, %s, %s)
    """, (name, src, dest))
    conn.commit()
    print("Train added successfully!\n")
    cur.close()
    conn.close()

def view_trains():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM Train")
    rows = cur.fetchall()
    print("\n--- Train List ---")
    for r in rows:
        print(f"Train ID: {r[0]}, Name: {r[1]}, Source: {r[2]}, Destination: {r[3]}")
    print()
    cur.close()
    conn.close()

# Schedule Operations
def add_schedule():
    train_no = int(input("Enter Train ID: "))
    travel_date = input("Enter Travel Date (YYYY-MM-DD): ")
    src = input("Enter Source: ")
    dest = input("Enter Destination: ")
    arr = input("Enter Arrival Time (HH:MM:SS): ")
    dep = input("Enter Departure Time (HH:MM:SS): ")
    platform = input("Enter Platform No: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO Schedule (Train_no, Travel_date, Source, Destination, Arrival_time, Departure_time, Platform_no)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (train_no, travel_date, src, dest, arr, dep, platform))
    conn.commit()
    print("✅ Schedule added successfully!\n")
    cur.close()
    conn.close()

def view_schedules():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT s.Schedule_no, t.Train_name, s.Travel_date, s.Source, s.Destination,
               s.Arrival_time, s.Departure_time, s.Platform_no
        FROM Schedule s
        JOIN Train t ON s.Train_no = t.Train_id
    """)
    rows = cur.fetchall()
    print("\n--- Train Schedules ---")
    for r in rows:
        print(f"Schedule ID: {r[0]}, Train: {r[1]}, Date: {r[2]}, From: {r[3]} → To: {r[4]}, "
              f"Arrives: {r[5]}, Departs: {r[6]}, Platform: {r[7]}")
    print()
    cur.close()
    conn.close()

# Booking Operations
def book_ticket():
    passenger_id = int(input("Enter Passenger ID: "))
    coach = input("Enter Coach Name: ")
    seat = input("Enter Seat No: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO Booking (Passenger_id, Coach_name, Seat_no, Booking_date, Status)
        VALUES (%s, %s, %s, %s, %s)
    """, (passenger_id, coach, seat, date.today(), 'Confirmed'))
    conn.commit()

    cur.execute("SELECT Booking_id FROM Booking ORDER BY Booking_id DESC LIMIT 1")
    booking_id = cur.fetchone()[0]

    amount = float(input("Enter Payment Amount: "))
    mode = input("Enter Payment Mode (Cash/UPI/Card): ")

    cur.execute("""
        INSERT INTO Payment (Booking_id, Amount, Payment_date, Mode)
        VALUES (%s, %s, %s, %s)
    """, (booking_id, amount, date.today(), mode))
    conn.commit()

    print("Ticket booked and payment recorded successfully!\n")
    cur.close()
    conn.close()

def cancel_booking():
    booking_id = int(input("Enter Booking ID to cancel: "))

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE Booking SET Status='Cancelled' WHERE Booking_id=%s", (booking_id,))
    conn.commit()
    print("Booking cancelled successfully!\n")
    cur.close()
    conn.close()

def view_bookings():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT b.Booking_id, p.Name, b.Coach_name, b.Seat_no, b.Booking_date, b.Status
        FROM Booking b
        JOIN Passenger p ON b.Passenger_id = p.Passenger_id
    """)
    rows = cur.fetchall()
    print("\n--- Booking Details ---")
    for r in rows:
        print(f"Booking ID: {r[0]}, Passenger: {r[1]}, Coach: {r[2]}, Seat: {r[3]}, Date: {r[4]}, Status: {r[5]}")
    print()
    cur.close()
    conn.close()

# Payment Operations
def view_payments():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT pay.Transaction_id, p.Name, pay.Amount, pay.Mode, pay.Payment_date
        FROM Payment pay
        JOIN Booking b ON pay.Booking_id = b.Booking_id
        JOIN Passenger p ON b.Passenger_id = p.Passenger_id
    """)
    rows = cur.fetchall()
    print("\n--- Payment Details ---")
    for r in rows:
        print(f"Transaction ID: {r[0]}, Passenger: {r[1]}, Amount: ₹{r[2]}, Mode: {r[3]}, Date: {r[4]}")
    print()
    cur.close()
    conn.close()

# Main Menu
while True:
    print("""
    ===== Railway Reservation System =====
    1. Add Passenger
    2. View Passengers
    3. Add Train
    4. View Trains
    5. Add Schedule
    6. View Schedules
    7. Book Ticket
    8. Cancel Booking
    9. View Bookings
    10. View Payments
    11. Exit
    """)

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number!\n")
        continue

    if choice == 1:
        add_passenger()
    elif choice == 2:
        view_passengers()
    elif choice == 3:
        add_train()
    elif choice == 4:
        view_trains()
    elif choice == 5:
        add_schedule()
    elif choice == 6:
        view_schedules()
    elif choice == 7:
        book_ticket()
    elif choice == 8:
        cancel_booking()
    elif choice == 9:
        view_bookings()
    elif choice == 10:
        view_payments()
    elif choice == 11:
        print("Exiting system... Thank you for using Railway Reservation System!")
        break
    else:
        print("Invalid choice! Try again.\n")
