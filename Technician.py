def read_file(filename):
    try:
        with open(filename, "r") as f:
            return [line.strip() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        return []

def write_file(filename, lines):
    with open(filename, "w") as f:
        for line in lines:
            f.write(line + "\n")

def add_file(filename, line):
    with open(filename, "a") as f:
        f.write(line + "\n")
#--------------Sub Function----------------------------
def parse_showtime(record):#Split Showtime
    parts = record.split(",")#Split the record between and add ","(list)
    if len(parts) == 5:#Check iF data Is in 5 parts
        st_id, movie_id, date, time, hall = parts
        return st_id, movie_id, date, time, hall
    return None #If Format Wrong,Return None(Prevent code error)

def sort_showtimes(schedules):#Sort Date and Time
    return sorted(
        schedules,
        key=lambda s: (parse_showtime(s)[2], #Find out the second record=Date
                       parse_showtime(s)[3]),#Third Record=Time
        reverse=True#Sort as reversed
    )#Sorted a Schedules list for Sort use

def p_movies():#Print Movie
    movies = read_file("movie.txt")#Read File
    print("")#Space one line
    for m in movies:
        print(m)#Print Movie list in movie.txt
    print("")
    print("------------------")#UI segment line
#--------------View Showtime Function------------------
def view_all_schedules():#View All Showtime
    schedules = read_file("showtime.txt")
    if not schedules:#If No Record 
        print("No upcoming schedules.")
        return

    print("\n--- All Upcoming Movie Schedules ---")#Then Only Print the Sort List
    for s in schedules:
        st_id, movie_id, date, time, hall = parse_showtime(s)
        print(f"{st_id} | {movie_id} | {date} {time} | {hall}")
    print("--------------------------------")

def view_movie_schedules():#View by MovieID
    schedules = read_file("showtime.txt")
    if not schedules:
        print("No upcoming schedules.")
        return

   # --- Print Movie List ---
    print("\n--- Available Movies ---")
    p_movies()#Print Movie List Function

    # ---Enter MovieID ---
    t=1
    while t == 1:#Loop
        movie_id = input("Enter Movie ID (e.g. MV01): ").strip()#Ensure No space In the front or Back
        filtered = [s for s in schedules #Select the MovieID and Find out the target MovieID
                    if parse_showtime(s) and parse_showtime(s)[1] == movie_id]
        if not filtered:#If no showtime for that Target MovieID
            print(f"No schedules found for {movie_id}. Please try again.")
        else:
            t=0#End Loop

    # --- Sort and Print ---
    sorted_list = sorted(
        filtered,
        key=lambda s: (parse_showtime(s)[2], parse_showtime(s)[3], parse_showtime(s)[4])
    )
    sorted_list.sort(key=lambda s: parse_showtime(s)[2], reverse=True)

    print(f"\n--- Schedules for Movie {movie_id} ---")
    for s in sorted_list:
        st_id, movie_id, date, time, hall = parse_showtime(s)
        print(f"{st_id} | {movie_id} | {date} {time} | {hall}")
    print("--------------------------------")

def view_date_schedules():#View by Date
    schedules = read_file("showtime.txt")
    if not schedules:
        print("No upcoming schedules.")
        return

    # ---Show Invalid Date---
    dates = sorted({parse_showtime(s)[2] for s in schedules if parse_showtime(s)})
    print("\n--- Available Dates ---")
    for d in dates:
        print(d)
    print("------------------------")

    # ---Enter Date---
    t=1
    while t == 1:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        filtered = [s for s in schedules if parse_showtime(s) and parse_showtime(s)[2] == date]
        if not filtered:
            print(f"No schedules found on {date}. Please try again.")
        else:
            t=0

    # --- time asc, hall asc ---
    sorted_list = sorted(
        filtered,
        key=lambda s: (parse_showtime(s)[3], parse_showtime(s)[4])
    )

    # ---Print---
    print(f"\n---- Schedules on {date} ----")
    for s in sorted_list:
        st_id, movie_id, d, t, hall = parse_showtime(s)
        print(f"{st_id} | {movie_id} | {d} {t} | {hall}")
    print("--------------------------------")

    # --- Choose to Enter Time or Return---
    t=1
    while t == 1:
        choice = input("Enter time (HH:MM) to view details, or '0' to return: ").strip()
        if choice == "0":
            t=0
        found = False
        for s in sorted_list:
            st_id, movie_id, d, t, hall = parse_showtime(s)
            if t == choice:
                print(f"Showtime Found: {st_id} | {movie_id} | {d} {t} | {hall}")
                found = True
        if not found:
            print("No showtime found at that time. Try again.")

def view_hall_schedules():#View by Hall
    schedules = read_file("showtime.txt")
    if not schedules:
        print("No upcoming schedules.")
        return

    t=1
    while t == 1:
        hall_num = input("Enter Hall number (1-8): ").strip()
        if hall_num.isdigit() and 1 <= int(hall_num) <= 8:
            t=0
        else:
            print("Invalid input. Please enter a number between 1 and 8.")

    hall_target = f"Hall {hall_num}"
    filtered = [s for s in schedules if parse_showtime(s) and parse_showtime(s)[4] == hall_target]

    if not filtered:
        print(f"No schedules found for {hall_target}.")
        return

    # Sort by date desc, then time asc
    sorted_list = sorted(
        filtered,
        key=lambda s: (parse_showtime(s)[2], parse_showtime(s)[3]),
        reverse=True
    )

    print(f"\n--- Schedules for {hall_target} ---")
    for s in sorted_list:
        st_id, movie_id, date, time, hall = parse_showtime(s)
        print(f"{st_id} | {movie_id} | {date} {time} | {hall}")
    print("--------------------------------")
#-------------Report Technician Function----------------
def add_device():#Add Cinema Device
    t=1
    while t == 1:
        device = input("Enter new device name: ").strip()
        if device.replace(" ", "").isalpha():#Filter out the space and check all the Data is Alphabet or not
            add_file("devices.txt", device)
            print(f"Device '{device}' added successfully.")
            t=0
        else:
            print("Invalid device name. Use alphabets only. Try again.")

def remove_device():#Remove Cinema Device
    devices = read_file("devices.txt")
    if not devices:
        print("No devices available.")
        return

    print("\n--- Devices List ---")
    for i, d in enumerate(devices, start=1):#Enumerate is Auto Add a Number For Each Devices
        print(f"{i}. {d}")
    print("--------------------")

    t=1
    while t == 1:
        choice = input("Select device number to remove: ").strip()
        if choice.isdigit():
            choice = int(choice)#Change and compare
            if 1 <= choice <= len(devices):#Check the input number is between the range of te devices Number
                removed = devices.pop(choice - 1)#Python is start from 0 but the Devices Number Start From 1,So need to -1 to find the target devices
                write_file("devices.txt", devices)#Delete The target Devices
                print(f"Device '{removed}' removed.")
                t=0 #After Delete End Loop
            else:
                print("Invalid choice. Please select from the list.")
        else:
            print("Invalid input. Enter numbers only.")

def report_issue():#Add the Current Issues
    devices = read_file("devices.txt")
    if not devices:
        print("No devices available. Add devices first.")
        return

    #Show Devices list
    print("\n--- Available Devices ---")
    for i, d in enumerate(devices, start=1):
        print(f"{i}. {d}")
    print("-------------------------")

    #Enter Hall (Number Only)
    t=1
    while t == 1:
        hall_num = input("Enter Hall number (1-8): ").strip()
        if hall_num.isdigit() and 1 <= int(hall_num) <= 8:
            hall = f"Hall {hall_num}"
            t=0
        else:
            print("Invalid hall number. Please enter 1-8.")

    #Choose Devices By Enter Number
    device = ""#is a string
    t=1
    while t == 1:
        choice = input("Select device number: ").strip()
        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= len(devices):
                device = devices[choice - 1]
                t=0
            else:
                print("Invalid choice. Please select from the list.")
        else:
            print("Invalid input. Enter numbers only.")

    #Enter Issues
    t=1
    while t == 1:
        issue = input("Enter issue description: ").strip()
        if issue:
            t=0
        else:
            print("Issue description cannot be empty.")

    # Enter Date
    t=1
    while t == 1:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        parts = date.split("-")
        if (
            len(parts) == 3
            and parts[0].isdigit()#Year
            and parts[1].isdigit()#Month
            and parts[2].isdigit()#Date
            and 1 <= int(parts[1]) <= 12 #Month not Over 12
            and 1 <= int(parts[2]) <= 31 #Date not over 31
        ):
            t=0
        else:
            print("Invalid date format. Example: 2025-10-01.")

    #Save to File
    record = f"{hall},{device},{issue},Pending,{date}"
    add_file("issues.txt", record)
    add_file("history_issues.txt", record)
    print("Issue reported successfully.")
#--------------Manage Issues Function------------------
def view_issues():#View Current Issues For People who Maintaince the devices
    records = read_file("issues.txt")
    if not records:
        print("No issues recorded.")
        return

    print("\n--- Current Issues ---")
    for i, r in enumerate(records, start=1):
        try:
            hall, device, issue, status, date = r.split(",")
            print(f"{i}. {hall} | {device} | {issue} | {status} | {date}")
        except:
            continue #Prevent Code Error
    print("----------------------")

def view_history_issues():#View All the Devices Issues History
    records = read_file("history_issues.txt")
    if not records:
        print("No history issues recorded.")
        return

    sorted_list = sorted(
        records,
        key=lambda r: (
            int(r.split(",")[0].split()[1]),
            r.split(",")[1],
            r.split(",")[4]
        )
    )

    print("\n--- History of Issues ---")
    for r in sorted_list:
        try:
            hall, device, issue, status, date = r.split(",")
            print(f"{hall} | {device} | {issue} | {status} | {date}")
        except:
            continue
    print("-------------------------")

def mark_issue_status(new_status):#Change Issues Status as Resolved
    issues = read_file("issues.txt")
    if not issues:
        print("No issues found.")
        return

    #Show the Current Issues
    print("\n--- Current Issues ---")
    for i, r in enumerate(issues, start=1):
        print(f"{i}. {r}")
    print("----------------------")

    #Choose The Target Issues
    t=1
    while t == 1:
        choice = input("Select issue number to update: ").strip()
        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= len(issues):
                t=0
            else:
                print("Invalid choice. Try again.")
        else:
            print("Invalid input. Enter a number.")

    #Enter Date
    t=1
    while t == 1:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        parts = date.split("-")
        if (
            len(parts) == 3
            and parts[0].isdigit()
            and parts[1].isdigit()
            and parts[2].isdigit()
            and 1 <= int(parts[1]) <= 12
            and 1 <= int(parts[2]) <= 31
        ):
            t=0
        else:
            print("Invalid date format. Example: 2025-10-01.")

    #Split Record
    parts = issues[choice - 1].split(",")
    if len(parts) == 5:
        hall, device, issue, _, old_date = parts
        updated_record = f"{hall},{device},{issue},{new_status},{date}"

        # If resolved,Remove from the current Issues
        if new_status == "Resolved":
            issues.pop(choice - 1)
        else:
            issues[choice - 1] = updated_record

        #Update File
        write_file("issues.txt", issues)
        add_file("history_issues.txt", updated_record)
        print(f"Issue updated: {updated_record}")
#-------------Confirm Readiness Function----------------
def confirm_readiness():#A list For Staff to Check the Devices Function
    schedules = read_file("showtime.txt")
    devices = read_file("devices.txt")

    if not schedules or not devices:
        print("No showtimes or devices available.")
        return

    print("\n--- Showtimes ---")
    for i, s in enumerate(schedules, start=1):
        print(f"{i}. {s}")
    print("-----------------")

    # Select showtime
    st_id = ""
    t = 1
    while t == 1:
        choice = input("Select showtime number: ").strip()
        try:
            choice = int(choice)
            if 1 <= choice <= len(schedules):
                st_id = schedules[choice - 1].split(",")[0]
                t = 0
            else:
                print("Invalid choice. Try again.")
        except:
            print("Invalid input. Enter a number.")

    # --- Error Checking: Prevent duplicate readiness for same showtime ---
    existing_records = read_file("readiness.txt")
    if any(r.startswith(st_id + ",") for r in existing_records):
        print(f"Readiness for {st_id} already exists. Cannot duplicate.")
        return

    # --- Confirm readiness for each device ---
    readiness = []
    for d in devices:
        t2 = 1
        while t2 == 1:
            status = input(f"Is {d} ready? (y/n): ").strip().lower()
            if status == "y":
                readiness.append(f"{st_id},{d},Ready")
                t2 = 0
            elif status == "n":
                readiness.append(f"{st_id},{d},Not Ready")
                t2 = 0
            else:
                print("Invalid input. Enter y or n.")

    # --- Save readiness results ---
    existing_records.extend(readiness)
    write_file("readiness.txt", existing_records)
    print("Readiness confirmed successfully.")

def check_readiness():#Before Let Customers Go in to Hall,Staff Need to check that Hall Status
    showtimes = read_file("showtime.txt")
    records = read_file("readiness.txt")

    if not showtimes:
        print("No showtime data available.")
        return
    if not records:
        print("No readiness data available.")
        return

    #Show All showtime
    print("\n--- All Showtimes ---")
    for s in showtimes:
        try:
            st_id, movie_id, date, time, hall = s.split(",")
            print(f"{st_id} | {movie_id} | {date} {time} | {hall}")
        except:
            continue
    print("----------------------")

    #Enter Showtime ID
    st_id = ""
    t = 1
    while t == 1:
        choice = input("Enter Showtime ID to check (e.g. ST01): ").strip()
        ids = [s.split(",")[0] for s in showtimes]
        if choice in ids:
            st_id = choice
            t = 0
        else:
            print("Invalid Showtime ID. Try again.")

    st_records = [r for r in records if r.startswith(st_id + ",")]

    if not st_records:
        print(f"No readiness data found for {st_id}.")
        return

    #Show All the devices status
    print(f"\n--- Readiness for {st_id} ---")
    all_ready = True
    for r in st_records:
        try:
            _, device, status = r.split(",")
            print(f"{device} → {status}")
            if status != "Ready":
                all_ready = False
        except:
            continue

    if all_ready:
        print("All devices are ready.")
    else:
        print("Some devices are not ready.")

def delete_readiness():  # Delete readiness records for a showtime
    try:
        records = read_file("readiness.txt")
    except FileNotFoundError:
        print("No readiness records found.")
        return

    if not records:
        print("No readiness records available.")
        return

    # Show all existing showtimes that have readiness
    showtime_ids = sorted(set(r.split(",")[0] for r in records))
    print("\n--- Existing Readiness Records ---")
    for i, st_id in enumerate(showtime_ids, start=1):
        print(f"{i}. {st_id}")
    print("----------------------------------")

    # Ask user to choose which showtime to delete
    t = 1
    while t == 1:
        choice = input("Select showtime number to delete: ").strip()
        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= len(showtime_ids):
                target_st = showtime_ids[choice - 1]
                t = 0
            else:
                print("Invalid number. Please select from the list.")
        else:
            print("Invalid input. Enter a number.")

    # Confirm delete
    print(f"\nYou selected {target_st}.")
    confirm = input("Are you sure you want to delete this readiness record? (y/n): ").strip().lower()
    if confirm != "y":
        print("Delete cancelled.")
        return

    # Remove all records with that showtime
    new_records = [r for r in records if not r.startswith(target_st + ",")]
    write_file("readiness.txt", new_records)

    print(f"Readiness records for {target_st} deleted successfully.")
#----------------Hall Seat function---------------------
def add_seat():  # Add new seat
    try:
        seats = read_file("seat.txt")
    except FileNotFoundError:
        write_file("seat.txt", [])
        seats = []

    # Enter Seat (Alphabet + Number)
    t = 1
    while t == 1:
        new_seat = input("Enter new seat (e.g. A1): ").strip().upper()
        if new_seat and new_seat[0].isalpha() and new_seat[0].isupper() and new_seat[1:].isdigit():
            t = 0
        else:
            print("Invalid seat format. Example: A1, B10.")

    # Enter Hall
    t = 1
    while t == 1:
        hall_num = input("Enter Hall number (1-8): ").strip()
        if hall_num.isdigit():
            hall_num = int(hall_num)
            if 1 <= hall_num <= 8:
                hall = f"Hall {hall_num}"
                t = 0
            else:
                print("Hall must be between 1 and 8.")
        else:
            print("Invalid input. Enter numbers only (1–8).")

    record = f"{new_seat},{hall}"

    if record in seats:
        print("This seat already exists.")
        return

    seats.append(record)

    # Filter valid records
    valid_seats = []
    for s in seats:
        parts = s.split(",")
        if len(parts) == 2 and parts[1].startswith("Hall"):
            valid_seats.append(s)

    #Sort by Hall number, then by seat letter and number
    valid_seats = sorted(
        valid_seats,
        key=lambda x: (
            int(x.split(",")[1].split()[1]),              # Hall number
            x.split(",")[0][0],                           # Seat letter (A, B, C...)
            int(''.join([ch for ch in x.split(",")[0] if ch.isdigit()]))  # Seat number
        )
    )

    write_file("seat.txt", valid_seats)
    print(f"Seat {new_seat} added successfully to {hall}.")

def view_seats(): #View all Seat and Hall
    seats = read_file("seat.txt")
    if not seats:
        print("No seats available.")
        return

    hall = input("Enter Hall number (1-8): ").strip()
    if not hall.isdigit() or not (1 <= int(hall) <= 8):
        print("Invalid hall number.")
        return
    hall_name = f"Hall {hall}"

    #Filter Space
    filtered = [s for s in seats if s.strip().endswith(hall_name)]
    if not filtered:
        print(f"No seats in {hall_name}.")
        return

    print(f"\n--- Seats in {hall_name} ---")
    for s in filtered:
        seat, hall = s.strip().split(",")
        print(seat)
    print("----------------------------")

def delete_seat():#Delete Hall Seat
    seats = read_file("seat.txt")
    if not seats:
        print("No seats available.")
        return

    hall = input("Enter Hall number (1-8): ").strip()
    if not hall.isdigit() or not (1 <= int(hall) <= 8):
        print("Invalid hall number.")
        return
    hall_name = f"Hall {hall}"

    hall_seats = [s for s in seats if s.endswith(hall_name)]
    if not hall_seats:
        print(f"No seats found for {hall_name}.")
        return

    print(f"\n--- Seats in {hall_name} ---")
    for i, s in enumerate(hall_seats, start=1):
        seat, _ = s.split(",")
        print(f"{i}. {seat}")
    print("----------------------------")

    t=1
    while t == 1:
        choice = input("Select seat number to delete: ").strip()
        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= len(hall_seats):
                removed = hall_seats[choice - 1]
                seats.remove(removed)
                write_file("seat.txt", seats)
                print(f"Seat {removed} removed successfully.")
                t=0
            else:
                print("Invalid choice. Try again.")
        else:
            print("Invalid input. Enter a number.")
#---------------Sub_Menu--------------------------------
def schedules_menu():#View Schedules Menu
    t=1
    while t == 1:
        print("\n--- Schedules Menu ---")
        print("1. View All Schedules")
        print("2. View Schedules by MovieID")
        print("3. View Schedules by Date")
        print("4. View Schedules by Hall")
        print("0. Back to Technician Menu")
        print("-------------------------")

        choice = input("Enter choice: ")
        if choice == "1":
            view_all_schedules()
        elif choice == "2":
            view_movie_schedules()
        elif choice == "3":
            view_date_schedules()
        elif choice == "4":
            view_hall_schedules()
        elif choice == "0":
            print("Returning to Technician menu...")
            t=0
        else:
            print("Invalid choice.")

def report_issues_menu():#Report Issues Menu
    t=1
    while t == 1:
        print("\n--- Report Technical Issues ---")
        print("1. Add Device")
        print("2. Remove Device")
        print("3. Enter Issue")
        print("0. Back")
        print("-------------------------------")

        choice = input("Enter your choice(0-3): ").strip()
        if choice == "1":
            add_device()
        elif choice == "2":
            remove_device()
        elif choice == "3":
            report_issue()
        elif choice == "0":
            t=0
        else:
            print("Invalid choice. Try again.")

def manage_issues_menu():#Manage Issues Menu 
    t=1
    while t == 1:
        print("\n--- Manage Issues ---")
        print("1. View Current Issues")
        print("2. Mark Issue as Under Maintenance")
        print("3. Mark Issue as Resolved")
        print("4. View History of Issues")
        print("0. Back")
        print("----------------------")

        choice = input("Enter your choice(0-4): ").strip()
        if choice == "1":
            view_issues()
        elif choice == "2":
            mark_issue_status("Under Maintenance")
        elif choice == "3":
            mark_issue_status("Resolved")
        elif choice == "4":
            view_history_issues()
        elif choice == "0":
            t=0
        else:
            print("Invalid choice. Try again.")


def confirm_readiness_menu():#Check Hall Status Menu
    t=1
    while t == 1:
        print("\n--- Confirm Readiness ---")
        print("1. Confirm readiness before showtime")
        print("2. View readiness of a showtime")
        print("3. Delete readiness of a showtime")
        print("0. Back")
        print("-------------------------")

        choice = input("Enter your choice(0-2): ").strip()
        if choice == "1":
            confirm_readiness()
        elif choice == "2":
            check_readiness()
        elif choice == "3":
            delete_readiness()
        elif choice == "0":
            t=0
        else:
            print("Invalid choice. Try again.")

def hall_seat_menu():#Hall Seat Menu
    t=1
    while t == 1:
        print("\n-------- Seat Menu --------")
        print("1. Add Seat")
        print("2. View Seat")
        print("3. Delete Seat")
        print("0. Back to Technician Menu")
        print("---------------------------------")

        choice = input("Enter your choice(0-3): ")

        if choice == "1":
            add_seat()
        elif choice == "2":
            view_seats()
        elif choice == "3":
            delete_seat()
        elif choice == "0":
            t=0
        else:
            print("Invalid choice, try again.")
#-----------------Main Menu-----------------------------
def technician_menu():#Technician Main Menu
    t=1
    while t == 1:
        print("\n-------- Technician Menu --------")
        print("1. View Upcoming Movie Schedules")
        print("2. Report technical issue")
        print("3. Confirm readiness of equipment")
        print("4. Update issue status")
        print("5. Manage Hall Seats")
        print("0. Back to Main Menu")
        print("---------------------------------")

        choice = input("Enter your choice(0-5): ")

        if choice == "1":
            schedules_menu()
        elif choice == "2":
            report_issues_menu()
        elif choice == "3":
            confirm_readiness_menu()
        elif choice == "4":
            manage_issues_menu()
        elif choice == "5":
            hall_seat_menu()
        elif choice == "0":
            t = 0
        else:
            print("Invalid choice, try again.")
    return t
#-------------------------------------------------------
