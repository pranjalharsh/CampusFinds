# CAMPUS FINDS - College Lost and Found System
# Run with: python app.py

import csv
import os

FILE = "campus_items.csv"


# ACTIVITY 6: OBJECT MODELING
class Item:
    def __init__(self, name, category, location):
        self.name = name
        self.category = category
        self.location = location

    def show(self):
        print(self.name, "|", self.category, "|", self.location)


class LostItem(Item):
    def __init__(self, name, category, location):
        super().__init__(name, category, location)
        self.status = "Lost"


class FoundItem(Item):
    def __init__(self, name, category, location):
        super().__init__(name, category, location)
        self.status = "Found"


class CampusFinds:
    def __init__(self):
        self.items = []
        self.load_items()

    # Read saved records from the CSV file
    def load_items(self):
        if os.path.exists(FILE):
            with open(FILE, "r", newline="") as f:
                for row in csv.DictReader(f):
                    if row["status"] == "Lost":
                        item = LostItem(row["name"], row["category"], row["location"])
                    else:
                        item = FoundItem(row["name"], row["category"], row["location"])
                    self.items.append(item)

    # Save all records to the CSV file
    def save_items(self):
        with open(FILE, "w", newline="") as f:
            fields = ["name", "category", "location", "status"]
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            for item in self.items:
                writer.writerow({
                    "name": item.name,
                    "category": item.category,
                    "location": item.location,
                    "status": item.status
                })

    def add(self, item):
        self.items.append(item)
        self.save_items()

    # ACTIVITY 4: Bubble Sort
    def sort_items(self):
        for i in range(len(self.items)):
            for j in range(len(self.items) - i - 1):
                if self.items[j].name.lower() > self.items[j + 1].name.lower():
                    self.items[j], self.items[j + 1] = self.items[j + 1], self.items[j]

    # ACTIVITY 4: Group records into category cards
    def category_cards(self):
        groups = {}
        for item in self.items:
            groups.setdefault(item.category, []).append(item)
        return groups

    # ACTIVITY 7: Data interpretation
    def report(self):
        lost = sum(item.status == "Lost" for item in self.items)
        found = sum(item.status == "Found" for item in self.items)
        locations = {}

        print("\n--- DATA REPORT ---")
        print("Total items:", len(self.items))
        print("Lost items :", lost)
        print("Found items:", found)

        print("\nItems by category:")
        for category, records in self.category_cards().items():
            print(category, ":", len(records))

        print("\nItems by location:")
        for item in self.items:
            locations[item.location] = locations.get(item.location, 0) + 1
        for location, count in locations.items():
            print(location, ":", count)


# ACTIVITY 3: Problem decomposition using separate functions
def add_item(system, status):
    print("\nReport", status, "item")
    name = input("Item name: ")
    category = input("Category: ")
    location = input("Location: ")

    item = LostItem(name, category, location) if status == "Lost" else FoundItem(name, category, location)
    system.add(item)
    print("Item saved successfully!")


def view_items(system):
    if not system.items:
        print("No items reported.")
    for item in system.items:
        item.show()
        print("Status:", item.status)


def search_item(system):
    word = input("Search by item name or category: ").lower()
    matches = [item for item in system.items
               if word in item.name.lower() or word in item.category.lower()]
    if not matches:
        print("No matching item found.")
    for item in matches:
        item.show()
        print("Status:", item.status)


def main():
    system = CampusFinds()

    while True:
        print("\n===== CAMPUS FINDS =====")
        print("1. Report Lost Item")
        print("2. Report Found Item")
        print("3. View All Items")
        print("4. Search Item")
        print("5. Sort Items by Name")
        print("6. Group Items by Category")
        print("7. Data Report")
        print("8. Exit")

        choice = input("Enter choice: ")

        # ACTIVITY 5: Decision tree using if/elif/else
        if choice == "1":
            add_item(system, "Lost")
        elif choice == "2":
            add_item(system, "Found")
        elif choice == "3":
            view_items(system)
        elif choice == "4":
            search_item(system)
        elif choice == "5":
            system.sort_items()
            print("Items sorted alphabetically.")
            view_items(system)
        elif choice == "6":
            for category, records in system.category_cards().items():
                print("\n[" + category + "]")
                for item in records:
                    print("-", item.name, "-", item.status)
        elif choice == "7":
            system.report()
        elif choice == "8":
            print("Thank you for using Campus Finds!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
