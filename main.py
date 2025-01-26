import csv

class Record:
    def __init__(self, week_end, week_end_last_year, region, crude_volumes, percent_capacity,
                 avg_4_week, avg_4_week_last_year, ytd_avg, ytd_avg_last_year, unit):
        self.week_end = week_end
        self.week_end_last_year = week_end_last_year
        self.region = region
        self.crude_volumes = crude_volumes
        self.percent_capacity = percent_capacity
        self.avg_4_week = avg_4_week
        self.avg_4_week_last_year = avg_4_week_last_year
        self.ytd_avg = ytd_avg
        self.ytd_avg_last_year = ytd_avg_last_year
        self.unit = unit

    def __str__(self):
        return f"{self.week_end}, {self.week_end_last_year}, {self.region}, {self.crude_volumes}, " \
               f"{self.percent_capacity}, {self.avg_4_week}, {self.avg_4_week_last_year}, " \
               f"{self.ytd_avg}, {self.ytd_avg_last_year}, {self.unit}"


# CRUD Operations
def create_record(records):
    
    """Create a new record and add it to the list."""
    
    print("Enter the details for the new record:")
    week_end = input("Week End (YYYY-MM-DD): ")
    week_end_last_year = input("Week End Last Year (YYYY-MM-DD): ")
    region = input("Region: ")
    crude_volumes = float(input("Crude Volumes: "))
    percent_capacity = float(input("Percent of Capacity: "))
    avg_4_week = float(input("4 Week Average: "))
    avg_4_week_last_year = float(input("4 Week Average Last Year: "))
    ytd_avg = float(input("YTD Average: "))
    ytd_avg_last_year = float(input("YTD Average Last Year: "))
    unit = input("Unit: ")

    new_record = Record(week_end, week_end_last_year, region, crude_volumes, percent_capacity, avg_4_week,
                        avg_4_week_last_year, ytd_avg, ytd_avg_last_year, unit)
    records.append(new_record)
    print("\nRecord added successfully!")


def read_records(records):
    """Display all records."""
    print("\nAll Records:")
    for i, record in enumerate(records):
        print(f"{i + 1}. {record}")


def update_record(records):
    """Update an existing record."""
    read_records(records)
    index = int(input("\nEnter the record number to update (e.g., 1, 2, 3): ")) - 1

    if 0 <= index < len(records):
        print("Enter new details for the record (leave blank to keep the current value):")
        record = records[index]

        record.week_end = input(f"Week End (current: {record.week_end}): ") or record.week_end
        record.week_end_last_year = input(f"Week End Last Year (current: {record.week_end_last_year}): ") or record.week_end_last_year
        record.region = input(f"Region (current: {record.region}): ") or record.region
        record.crude_volumes = float(input(f"Crude Volumes (current: {record.crude_volumes}): ") or record.crude_volumes)
        record.percent_capacity = float(input(f"Percent of Capacity (current: {record.percent_capacity}): ") or record.percent_capacity)
        record.avg_4_week = float(input(f"4 Week Average (current: {record.avg_4_week}): ") or record.avg_4_week)
        record.avg_4_week_last_year = float(input(f"4 Week Average Last Year (current: {record.avg_4_week_last_year}): ") or record.avg_4_week_last_year)
        record.ytd_avg = float(input(f"YTD Average (current: {record.ytd_avg}): ") or record.ytd_avg)
        record.ytd_avg_last_year = float(input(f"YTD Average Last Year (current: {record.ytd_avg_last_year}): ") or record.ytd_avg_last_year)
        record.unit = input(f"Unit (current: {record.unit}): ") or record.unit

        print("\nRecord updated successfully!")
    else:
        print("Invalid record number!")


def delete_record(records):
    """Delete a record from the list."""
    read_records(records)
    index = int(input("\nEnter the record number to delete (e.g., 1, 2, 3): ")) - 1

    if 0 <= index < len(records):
        records.pop(index)
        print("\nRecord deleted successfully!")
    else:
        print("Invalid record number!")


def display_menu():
    """Display the menu of operations."""
    print("Sriram Manivannan")
    print("\nMenu:")
    print("1. Create a new record")
    print("2. Read all records")
    print("3. Update a record")
    print("4. Delete a record")
    print("5. Exit")


def main():
    records = []

    # Read the dataset and populate initial records
    try:
        with open("crude-runs-weekly.csv", "r") as file:
            csv_reader = csv.reader(file)
            headers = next(csv_reader)  # Skip the headers row

            for row in csv_reader:
                record = Record(
                    week_end=row[0],
                    week_end_last_year=row[1],
                    region=row[2],
                    crude_volumes=float(row[3]),
                    percent_capacity=float(row[4]),
                    avg_4_week=float(row[5]),
                    avg_4_week_last_year=float(row[6]),
                    ytd_avg=float(row[7]),
                    ytd_avg_last_year=float(row[8]),
                    unit=row[9]
                )
                records.append(record)

    except FileNotFoundError:
        print("Error: File not found. Make sure 'crude-runs-weekly.csv' is in the project folder.")
        return

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            create_record(records)
        elif choice == "2":
            read_records(records)
        elif choice == "3":
            update_record(records)
        elif choice == "4":
            delete_record(records)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please select a valid option.")


if __name__ == "__main__":
    main()
