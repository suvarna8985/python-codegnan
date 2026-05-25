# Electric bill
class ElectricBillSystem():
    def __init__(self):
        self.contacts = {}

    def add_consumer(self):
        meter_number = int(input("Enter meter number: "))
        meter_name = input("Enter meter name: ")
        previous_reading = int(input("Enter Previous Reading: "))

        self.contacts[meter_number] = {
            "meter_name": meter_name,
            "previous_reading": previous_reading,
            "units": 0,
            "bill": 0
        }
        print("Consumer added successfully")

    def calculate_units(self):
        meter_number = int(input("Enter meter number: "))

        if meter_number in self.contacts:
            previous_reading = self.contacts[meter_number]["previous_reading"]
            print("Previous reading:", previous_reading)

            current_reading = int(input("Enter current reading: "))

            units = current_reading - previous_reading
            self.contacts[meter_number]["units"] = units
            self.contacts[meter_number]["previous_reading"] = current_reading

            print("Units Used:", units)
        else:
            print("Meter not found")

    def bill_amount(self):
        meter_number = int(input("Enter meter number: "))

        if meter_number in self.contacts:
            units = self.contacts[meter_number]["units"]

            rate_per_unit = 12
            bill = units * rate_per_unit

            self.contacts[meter_number]["bill"] = bill

            print("Units Used:", units)
            print("Bill Amount:", bill, "Rs")
        else:
            print("Meter not found")

    def display_bill(self):
        if not self.contacts:
            print("Meter number not available")
        else:
            for meter_number, details in self.contacts.items():
                print("Meter Number:", meter_number)
                print("Meter Name:", details["meter_name"])
                print("Units Used:", details["units"])
                print("Bill Amount:", details["bill"], "Rs")
                print("_______________________________")


system = ElectricBillSystem()

while True:
    print("\n1. Add Consumer")
    print("2. Calculate Units")
    print("3. Calculate Bill Amount")
    print("4. Display Bill")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        system.add_consumer()
    elif choice == 2:
        system.calculate_units()
    elif choice == 3:
        system.bill_amount()
    elif choice == 4:
        system.display_bill()
    elif choice == 5:
        print("Exiting Program")
        break
    else:
        print("Invalid choice")
