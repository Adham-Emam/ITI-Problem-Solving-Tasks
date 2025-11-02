import os
import time


def temp_converter():
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("Temperature Converter")
        menu = {
            "1": "Celsius to Fahrenheit",
            "2": "Fahrenheit to Celsius",
            "3": "Celsius to Kelvin",
            "4": "Kelvin to Celsius",
        }
        choice = input("Choose conversion (1-4)").strip()

        if choice not in menu.keys():
            print("Invalid Choice")
            time.sleep(2)
            continue
        break

    while True:
        os.system("cls" if os.name == "nt" else "clear")

        try:
            temp = int(input("Please Input the desired Temperature.").strip())

        except ValueError:
            print("Please Enter a Valid Temperature")
            time.sleep(2)
            continue
        break

    match choice:
        case "1":
            return celsius_to_fahrenheit(temp)

        case "2":
            return fahrenheit_to_celsius(temp)

        case "3":
            return celsius_to_kelvin(temp)

        case "4":
            return kelvin_to_celsius(temp)


def celsius_to_fahrenheit(temp):
    return round((temp * (9 / 5)) + 32, 2)


def fahrenheit_to_celsius(temp):
    return round((temp / (9 / 5)) - 32, 2)


def celsius_to_kelvin(temp):
    return round(temp + 273.15)


def kelvin_to_celsius(temp):
    return round(temp - 273.15)


##################################################################################


def math_ops(nums):
    return f"""
            \nOriginal list: {nums}
            \nSum: {sum(nums)}
            \nAverage: {sum(nums)/ len(nums)}
            \nMax: {max(nums)}, Min: {min(nums)}
            \nWithout duplicates: {list(set(nums))}
            \nSorted (asc): {sorted(nums)}
            \nEven numbers: {list(set(num for num in nums if num % 2 == 0))}
            \nOdd numbers: {list(set(num for num in nums if num % 2 != 0))}
            """


##################################################################################


def string_ops(str):
    str_map = {}
    for char in str.lower():
        if char in str_map:
            str_map[char] += 1
        else:
            str_map[char] = 1

    frequency = max(str_map.values())
    most_frequent = []
    for key, value in str_map.items():
        if value == frequency:
            most_frequent.append(key)

    return f"""
            Total characters (with spaces): {len(str)}
            Total characters (without spaces): {len([char for char in str if char != ' '])}
            Total words: {len(str.strip().split(' '))}
            Character frequency: {str_map}
            Most common character: {', '.join(most_frequent)} (appears {frequency} times)
            Is palindrome: {"Yes" if str == str[::-1] else "No"}
            Reversed: {str[::-1]}
            """


##################################################################################

from random import choice


def guessing_game():
    ATTEMPTS = 7
    num = choice(range(1, 101))
    attempt = 1
    wrong_attempts = []

    print("Welcome to Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    while attempt <= ATTEMPTS:
        os.system("cls" if os.name == "nt" else "clear")
        print(f"You have {ATTEMPTS - attempt + 1} attempts.")
        print(
            f"Wrong attempts {', '.join(wrong_attempts) if wrong_attempts else 'No Wrong attempts yet.'}"
        )

        try:
            guess = int(input("Enter Your Guess: "))

            if guess < 1 or guess > 100:
                raise ValueError()

            if str(guess) in wrong_attempts:
                print("You already typed this number before.")
                time.sleep(2)
                continue

            if guess != num:
                print(f"Attempt {attempt} - Your guess: {guess}")

                if guess in range(num - 5, num + 6):
                    print("Too close, Try again.")
                    time.sleep(2)

                if guess in range(num - 10, num + 11):
                    print("Your are close, But Not too close, Try again.")
                    time.sleep(2)

                wrong_attempts.append(str(guess))
                attempt += 1
            else:
                os.system("cls" if os.name == "nt" else "clear")
                print("Congratulations! You guessed the number correctly.")
                time.sleep(2)
                game_over()
        except ValueError:
            print("Invalid input please enter a valid number between (1, 100)")
            time.sleep(2)

    os.system("cls" if os.name == "nt" else "clear")
    print(f"You lost, the number was {num}")
    time.sleep(2)
    game_over()


def game_over():
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        choice = input("Play again? (y,n): ").strip()

        if choice.lower() not in ["y", "n"]:
            print("Invalid input please enter either 'y' or 'n'")
            time.sleep(2)
            continue

        if choice.lower() == "y":
            guessing_game()
        else:
            os.system("cls" if os.name == "nt" else "clear")
            break


##################################################################################


class Cart:
    menu = {
        "1": "Add item",
        "2": "Remove item",
        "3": "Update quantity",
        "4": "View cart",
        "5": "Checkout",
        "6": "Exit",
    }

    def __init__(self):
        self.cart = {}

    def run(self):
        while True:
            self.clear()
            print("Shopping Cart Menu:")
            for key, value in self.menu.items():
                print(f"{key} --> {value}")

            choice = input("Enter a choice from (1,6): ")

            if not choice.isdigit() and choice not in self.menu.keys():
                print("Please Enter a valid input")
                time.sleep(2)
                continue

            self.clear()

            match choice:
                case "1":
                    self.add_item()
                case "2":
                    self.remove_item()
                case "3":
                    self.update_quantity()
                case "4":
                    self.view_cart()
                case "5":
                    self.checkout()
                case "6":
                    print("Exiting...")
                    time.sleep(2)
                    break

    def add_item(self):
        while True:
            name = input("Enter product name: ").strip()

            if not name or len(name) < 2 and len(name) > 20:
                print("Please Enter a valid name length (2,20) chars")
                time.sleep(2)
                continue
            break

        while True:
            try:
                price = int(input("Please enter product price: ").strip())

                if not price or price <= 0:
                    raise ValueError

            except ValueError:
                print("Please enter valid price")
                time.sleep(2)
                continue
            break

        while True:
            try:
                quantity = int(input("Please enter product quantity: ").strip())

                if not quantity or quantity <= 0:
                    raise ValueError

            except ValueError:
                print("Please enter valid quantity")
                time.sleep(2)
                continue
            break

        self.cart[name] = {"name": name, "price": price, "quantity": quantity}
        print("Product added successfully")
        time.sleep(2)

    def remove_item(self):
        while True:
            name = input("Enter product name you want to remove: ").strip()

            if not name:
                print("Product name cannot be empty.")
                time.sleep(2)
                continue

            elif not name in self.cart:
                print("Product name does not exist.")
                time.sleep(2)
                continue
            else:
                break

        del self.cart[name]
        print("Product removed successfully")
        time.sleep(2)

    def update_quantity(self):
        while True:
            name = input("Enter product name you want to update: ").strip()

            if not name:
                print("Product name cannot be empty.")
                time.sleep(2)
                continue

            elif not name in self.cart:
                print("Product name does not exist.")
                time.sleep(2)
                continue

            else:
                break

        while True:
            try:
                quantity = int(input("Enter product's new quantity: ").strip())

                if not quantity or quantity <= 0:
                    raise ValueError

            except ValueError:
                print("Please enter valid quantity")
                time.sleep(2)
                continue
            break

        self.cart[name]["quantity"] = quantity
        print("Product quantity updated successfully")
        time.sleep(2)

    def view_cart(self):
        for product in self.cart.values():
            for key, value in product.items():
                print("-" * 30)
                print(f"{key} --> {value}")
            print("=" * 30)

        input("Press Enter to continue...")

    def checkout(self):
        total_price = 0
        has_discount = total_price > 100

        for product in self.cart.values():
            for key, value in product.items():
                curr_product = 0
                if key == "price":
                    curr_product += value
                elif key == "quantity":
                    curr_product *= value

                total_price += curr_product

                print("-" * 30)
                print(f"{key} --> {value}")
            print("=" * 30)

        if has_discount:
            print("Hurray! You have a discount.")
        print(f"Total price: {total_price * 0.9 if has_discount else total_price}$")

        while True:
            choice = input("Do you want to proceed (y,n): ")

            if choice.lower() not in ["y", "n"]:
                print("Invalid input, please Enter a valid input.")
                time.sleep(1)
                continue

            if choice == "y":
                print("Payment done successfully!")
                time.sleep(2)
            else:
                print("Payment canceled!")

            break

    @staticmethod
    def clear():
        os.system("cls" if os.name == "nt" else "clear")


##################################################################################

import csv
import re
import os


class Contact:
    menu = {
        "1": "Add New contact",
        "2": "View all contacts",
        "3": "Search contact by name",
        "4": "Update contact",
        "5": "Delete contact",
        "6": "Exit",
    }

    def __init__(self):
        self.file_path = "./contacts.csv"
        if not os.path.exists(self.file_path):
            os.system(f"touch {self.file_path}")

    def run(self):
        while True:
            self.clear()
            print("Contact Book Manager: ")
            for key, value in self.menu.items():
                print(f"{key} --> {value}")

            choice = input("Enter a choice from (1,6): ")

            if not choice.isdigit() and choice not in self.menu.keys():
                print("Please Enter a valid input")
                time.sleep(2)
                continue

            self.clear()

            match choice:
                case "1":
                    self.add_item()
                case "2":
                    self.view_all()
                case "3":
                    self.search()
                case "4":
                    self.update_contact()
                case "5":
                    self.delete_contact()
                case "6":
                    print("Exiting...")
                    time.sleep(2)
                    break

    def add_item(self):
        while True:
            name = input("Enter contact name: ").strip()

            if not name or len(name) < 2 and len(name) > 20:
                print("Please Enter a valid name length (2,20) chars")
                time.sleep(2)
                continue
            break

        while True:
            phone = input("Please enter contact phone number: ").strip()

            if not phone or len(name) < 12 and len(phone) > 14:
                print("Please Enter a valid phone number")
                time.sleep(2)
                continue
            break

        while True:
            email = input("Please enter product quantity: ").strip()

            is_valid = re.match(
                r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", email
            )

            if not email or not is_valid:
                print("Please enter valid quantity")
                time.sleep(2)
                continue

            break

        with open(self.file_path, "a") as f:
            writer = csv.writer(f)
            writer.writerow([name, phone, email])
            print("Contact added successfully")
            time.sleep(2)

    def view_all(self):
        with open(self.file_path, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                print("-" * 30)
                print(f"Name: {row[0]}")
                print(f"Phone: {row[1]}")
                print(f"Email: {row[2]}")
                print("=" * 30)

    def search(self):
        name = input("Enter contact name to search: ").strip()
        found = False

        with open(self.file_path, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row[0].lower() == name.lower():
                    print("-" * 30)
                    print(f"Name: {row[0]}")
                    print(f"Phone: {row[1]}")
                    print(f"Email: {row[2]}")
                    print("=" * 30)
                    found = True
                    break

        if not found:
            print("Contact not found.")
            time.sleep(2)

    def update_contact(self):
        name = input("Enter contact name to update: ").strip()
        contacts = []
        found = False

        with open(self.file_path, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row[0].lower() == name.lower():
                    found = True
                    new_name = input(
                        "Enter new name (leave blank to keep current): "
                    ).strip()
                    new_phone = input(
                        "Enter new phone (leave blank to keep current): "
                    ).strip()
                    new_email = input(
                        "Enter new email (leave blank to keep current): "
                    ).strip()

                    contacts.append(
                        [
                            new_name if new_name else row[0],
                            new_phone if new_phone else row[1],
                            new_email if new_email else row[2],
                        ]
                    )
                else:
                    contacts.append(row)

        if found:
            with open(self.file_path, "w") as f:
                writer = csv.writer(f)
                writer.writerows(contacts)
            print("Contact updated successfully.")
        else:
            print("Contact not found.")
        time.sleep(2)

    def delete_contact(self):
        name = input("Enter contact name to delete: ").strip()
        contacts = []
        found = False

        with open(self.file_path, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row[0].lower() == name.lower():
                    found = True
                    continue
                contacts.append(row)

        if found:
            with open(self.file_path, "w") as f:
                writer = csv.writer(f)
                writer.writerows(contacts)
            print("Contact deleted successfully.")
        else:
            print("Contact not found.")
        time.sleep(2)

    @staticmethod
    def clear():
        os.system("cls" if os.name == "nt" else "clear")


##################################################################################


##################################################################################


class StudentGradeManager:
    def __init__(self):
        self.input_file = "students.csv"
        self.output_file = "student_report.csv"
        self.students = []
        self.subject_averages = {}
        self.student_averages = {}
        self.top_performer = ("", 0)

    def run(self):
        with open(self.input_file, "r") as file:
            reader = csv.DictReader(file)
            self.students = list(reader)

        self.calculate_averages()
        self.find_top_performer()
        self.generate_report()
        self.save_report()

    def calculate_averages(self):
        subjects = ["Math", "Science", "English"]

        for student in self.students:
            grades = [float(student[subject]) for subject in subjects]
            self.student_averages[student["Name"]] = round(sum(grades) / len(grades), 2)

        for subject in subjects:
            grades = [float(student[subject]) for student in self.students]
            self.subject_averages[subject] = round(sum(grades) / len(grades), 2)

    def find_top_performer(self):
        self.top_performer = max(self.student_averages.items(), key=lambda x: x[1])

    def generate_report(self):
        print("Student Report Generated")
        for name, avg in self.student_averages.items():
            print(f"{name} - Average: {avg}")

        print("\nClass Averages:")
        for subject, avg in self.subject_averages.items():
            print(f"{subject}: {avg}")

        print(f"\nTop Performer: {self.top_performer[0]} ({self.top_performer[1]})")

    def save_report(self):
        with open(self.output_file, "w", newline="") as file:
            fieldnames = ["Name", "Math", "Science", "English", "Average"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for student in self.students:
                student["Average"] = self.student_averages[student["Name"]]
                writer.writerow(student)

        print(f"\nReport saved to '{self.output_file}'")
