# Smart Bike Parking Management System
# Beginner-level Python project (without import statements)

bikes = []

capacity = int(input("Enter parking capacity: "))

while capacity <= 0:
    print("Capacity must be greater than zero.")
    capacity = int(input("Enter parking capacity: "))

while True:
    print("\n--- SMART BIKE PARKING SYSTEM ---")
    print("1. Bike Entry")
    print("2. Bike Exit")
    print("3. Show Parked Bikes")
    print("4. Check Available Slots")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        if len(bikes) < capacity:
            number = input("Enter bike number: ").upper()

            if number in bikes:
                print("This bike is already parked.")
            else:
                bikes.append(number)
                print("Bike parked successfully!")
        else:
            print("Parking is full!")

    elif choice == "2":
        number = input("Enter bike number: ").upper()

        if number in bikes:
            bikes.remove(number)
            print("Bike exited successfully!")
        else:
            print("Bike not found!")

    elif choice == "3":
        if len(bikes) == 0:
            print("No bikes are parked.")
        else:
            print("\nParked bikes:")
            for bike in bikes:
                print(bike)

    elif choice == "4":
        available = capacity - len(bikes)
        print("Available slots:", available)

    elif choice == "5":
        print("Thank you for using Smart Bike Parking System!")
        break

    else:
        print("Invalid choice. Please try again.")
