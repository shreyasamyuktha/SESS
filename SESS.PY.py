import pandas as pd
import matplotlib.pyplot as plt
FILE_NAME = "events.csv"
def load_events():
    try:
        df = pd.read_csv(FILE_NAME)
        return df.to_dict(orient="records")
    except:
        return []
def save_events(events):
    df = pd.DataFrame(events)
    df.to_csv(FILE_NAME, index=False)
def validate_time(start, end):
    try:
        sh, sm = map(int, start.split(":"))
        eh, em = map(int, end.split(":"))
        return (eh, em) > (sh, sm)
    except:
        return False
def add_event(events):
    name = input("Event Name: ")
    date = input("Date (YYYY-MM-DD): ")
    start = input("Start Time: ")
    end = input("End Time: ")
    dept = input("Department: ")
    etype = input("Event Type: ")
    if not validate_time(start, end):
        print("Invalid time!")
        return
    event = {
        "name": name,
        "date": date,
        "start": start,
        "end": end,
        "department": dept,
        "type": etype
    }
    events.append(event)
    print("Event added successfully!")
def view_events(events):
    if not events:
        print("No events found.")
        return
    for e in events:
        print(e)
def search_events(events):
    key = input("Search by name/department: ").lower()
    found = [e for e in events if key in e["name"].lower() or key in e["department"].lower()]
    if found:
        for e in found:
            print(e)
    else:
        print("No matching events.")
def show_stats(events):
    if not events:
        print("No data for analysis.")
        return
    df = pd.DataFrame(events)
    print("\nEvent Count by Type:\n")
    print(df["type"].value_counts())
    df["type"].value_counts().plot(kind="bar")
    plt.title("Event Types")
    plt.xlabel("Type")
    plt.ylabel("Count")
    plt.show()

def main():
    events = load_events()
    while True:
        print("\n--- SESS MENU ---")
        print("1. Add Event")
        print("2. View Events")
        print("3. Search Events")
        print("4. Show Analytics")
        print("5. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_event(events)
        elif choice == "2":
            view_events(events)
        elif choice == "3":
            search_events(events)
        elif choice == "4":
            show_stats(events)
        elif choice == "5":
            save_events(events)
            print("Data saved. Exiting...")
            break
        else:
            print("Invalid choice!")
main()