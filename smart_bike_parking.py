import csv
import os
from datetime import datetime

# SMART BIKE PARKING MANAGEMENT SYSTEM

FILE_NAME = "parking_records.csv"

capacity = 10
rate_per_hour = 10

bikes = []
total_collection = 0


# Load Previous Data
def load_data():
    global bikes, total_collection

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row["status"] == "Parked":
                    bikes.append({
                        "number": row["number"],
                        "slot": int(row["slot"]),
                        "entry": datetime.strptime(
                            row["entry"], "%Y-%m-%d %H:%M:%S"
                        )
                    })

                total_collection += float(row["fee"])


# Save Record
def save_record(number, slot, entry, exit_time, fee, status):
    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(FILE_NAME) == 0:
            writer.writerow([
                "number", "slot", "entry",
                "exit", "fee", "status"
            ])

        writer.writerow([
            number,
            slot,
            entry.strftime("%Y-%m-%d %H:%M:%S"),
            exit_time,
            fee,
            status
        ])


# Find Bike
def find_bike(number):
    for bike in bikes:
        if bike["number"] == number:
            return bike
    return None


# Find Available Slot
def find_slot():
    occupied_slots = []

    for bike in bikes:
        occupied_slots.append(bike["slot"])

    for slot in range(1, capacity + 1):
        if slot not in occupied_slots:
            return slot

    return None


# Bike Entry
def bike_entry():
    print("\n----- BIKE ENTRY -----")

    number = input("Enter Bike Number: ").upper().strip()

    if not number:
        print("Bike number cannot be empty!")
        return

    if find_bike(number):
        print("Bike is already parked!")
        return

    slot = find_slot()

    if slot is None:
        print("Parking is Full!")
        return

    entry = datetime.now()

    bikes.append({
        "number": number,
        "slot": slot,
        "entry": entry
    })

    save_record(number, slot, entry, "-", 0, "Parked")

    print("\nBike Parked Successfully!")
    print("Bike Number:", number)
    print("Allocated Slot:", slot)
    print("Entry Time:", entry.strftime("%d-%m-%Y %I:%M %p"))


# Bike Exit
def bike_exit():
    global total_collection

    print("\n----- BIKE EXIT -----")

    number = input("Enter Bike Number: ").upper().strip()
    bike = find_bike(number)

    if bike is None:
        print("Bike Not Found!")
        return

    exit_time = datetime.now()
    duration = exit_time - bike["entry"]

    hours = max(1, int((duration.total_seconds() + 3599) // 3600))
    fee = hours * rate_per_hour

    print("\n========== PARKING BILL ==========")
    print("Bike Number:", number)
    print("Parking Slot:", bike["slot"])
    print("Entry Time:", bike["entry"].strftime("%d-%m-%Y %I:%M %p"))
    print("Exit Time:", exit_time.strftime("%d-%m-%Y %I:%M %p"))
    print("Parking Hours:", hours)
    print("Total Fee: Rs.", fee)
    print("=================================")

    save_record(
        number, bike["slot"], bike["entry"],
        exit_time.strftime("%Y-%m-%d %H:%M:%S"),
        fee, "Exited"
    )

    total_collection += fee
    bikes.remove(bike)

    print("Bike Exit Successful!")


# Display Parked Bikes
def show_bikes():
    print("\n----- PARKED BIKES -----")

    if not bikes:
        print("No Bikes Parked!")
        return

    for bike in sorted(bikes, key=lambda x: x["slot"]):
        print(
            "Number:", bike["number"],
            "| Slot:", bike["slot"],
            "| Entry:", bike["entry"].strftime("%I:%M %p")
        )


# Search Bike
def search_bike():
    number = input("Enter Bike Number: ").upper().strip()
    bike = find_bike(number)

    if bike:
        print("\nBike Found!")
        print("Number:", bike["number"])
        print("Slot:", bike["slot"])
        print("Entry:", bike["entry"].strftime("%d-%m-%Y %I:%M %p"))
    else:
        print("Bike Not Found!")


# Parking Status
def parking_status():
    available = capacity - len(bikes)

    print("\n----- PARKING STATUS -----")
    print("Total Capacity:", capacity)
    print("Parked Bikes:", len(bikes))
    print("Available Slots:", available)

    if available == 0:
        print("Status: FULL")
    else:
        print("Status: AVAILABLE")


# Change Capacity
def change_capacity():
    global capacity

    try:
        new_capacity = int(input("Enter New Capacity: "))

        if new_capacity < 1:
            print("Capacity must be positive!")

        elif new_capacity < len(bikes):
            print("Cannot reduce below occupied slots!")

        elif any(b["slot"] > new_capacity for b in bikes):
            print("An occupied slot exceeds this capacity!")

        else:
            capacity = new_capacity
            print("Capacity Updated Successfully!")

    except ValueError:
        print("Enter a valid number!")


# Collection Report
def collection_report():
    print("\n----- COLLECTION REPORT -----")
    print("Currently Parked Bikes:", len(bikes))
    print("Total Collection: Rs.", total_collection)
    print("Parking Rate: Rs.", rate_per_hour, "per hour")


# Main Program
load_data()

while True:

    print("\n================================")
    print("   SMART BIKE PARKING SYSTEM")
    print("================================")
    print("1. Bike Entry")
    print("2. Bike Exit")
    print("3. Show Parked Bikes")
    print("4. Search Bike")
    print("5. Parking Status")
    print("6. Change Capacity")
    print("7. Collection Report")
    print("8. Exit")
    print("================================")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        bike_entry()

    elif choice == "2":
        bike_exit()

    elif choice == "3":
        show_bikes()

    elif choice == "4":
        search_bike()

    elif choice == "5":
        parking_status()

    elif choice == "6":
        change_capacity()

    elif choice == "7":
        collection_report()

    elif choice == "8":
        print("Thank You for Using Smart Bike Parking System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")