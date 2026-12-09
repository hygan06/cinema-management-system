#---------------Txt_File Function--------------
def read_file(filename):
    with open(filename, "r") as f:
        return [line.strip() for line in f.readlines() if line.strip()]

def write_file(filename,lines):
    with open(filename, "w") as f:
        for line in lines:
            f.write(line + "\n")

def add_file(filename,line):
    with open(filename, "a") as f:
        f.write(line + "\n")
#-------------------Print helper--------------------------
def p_showtime():#Print Showtime
    schedules = read_file("showtime.txt")
    print("\n----Showtime_List----")
    print("")
    for s in schedules:
        print(s)
    print("------------------")

def p_movies():#Print Movie
    movies = read_file("movie.txt")
    print("")
    for m in movies:
        print(m)
    print("")
    print("------------------")
#---------------ID & Error_Function------------------------
def generate_showtime_id(schedules):#Auto Add Showtime ID
    max_id = 0
    for s in schedules:
        parts = s.split(",", 1)#Only Remain ShowtimeID
        if parts[0].startswith("ST"):
            try:
                num = int(parts[0][2:])#Take the data that After the"ST"
                if num > max_id:
                    max_id = num #Make sure max_id is the largest id
            except ValueError:
                continue
    return f"ST{max_id+1:02d}"#ID=Maximum ID+1="ST_ _"

def valid_date():#Check if is valid date
    t = 1
    while t == 1:
        date_str = input("Enter date (YYYY-MM-DD): ").strip()
        parts = date_str.split("-")

        # Basic format check
        if len(parts) == 3 and all(p.isdigit() for p in parts):
            year, month, day = parts
            if len(year) == 4 and len(month) == 2 and len(day) == 2:
                year, month, day = int(year), int(month), int(day)

                if year >= 2025 and 1 <= month <= 12 and 1 <= day <= 31:
                    # Leap year check
                    if year % 4 != 0:
                        month_days = {1:31, 2:28, 3:31, 4:30, 5:31, 6:30,
                                      7:31, 8:31, 9:30, 10:31, 11:30, 12:31}
                    else:
                        month_days = {1:31, 2:29, 3:31, 4:30, 5:31, 6:30,
                                      7:31, 8:31, 9:30, 10:31, 11:30, 12:31}

                    if day <= month_days.get(month, 31):
                        t = 0
                        return date_str

        print("Invalid date format. Example: 2025-10-01")

def valid_time():#Check if is valid time
    t = 1
    while t == 1:
        time_str = input("Enter time (HH:MM): ").strip()
        parts = time_str.split(":")
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            hh, mm = parts
            if len(hh) == 2 and len(mm) == 2:
                hh, mm = int(hh), int(mm)
                if 0 <= hh <= 23 and 0 <= mm <= 59:
                    t = 0
                    return time_str
        print("Invalid time format. Example: 18:00")

def renumber_ticket_prices(prices):#Auto Generate the First Number as: 1,2,3
    new_list = []
    for i, line in enumerate(prices, start=1):
        parts = line.split(",")
        if len(parts) == 3:
            _, category, price = parts
            new_list.append(f"{i},{category},{price}")
    return new_list

def load_showtime_mapping():#Read showtime.txt and found out the movie
    try:
        showtimes = read_file("showtime.txt")
    except FileNotFoundError:
        return {}
    mapping = {}#Only Save showtimeID and MovieID in a disctionary
    for s in showtimes:
        parts = s.split(",")
        if len(parts) >= 2:
            st_id, mv_id = parts[0], parts[1]
            mapping[st_id] = mv_id
    return mapping
#---------------------Movie_Function-----------------------
def add_movie():  # Add Movie Info with Auto Movie ID
    # Read existing movies
    try:
        movies = read_file("movie.txt")
    except FileNotFoundError:
        write_file("movie.txt", [])
        movies = []

    # --- Auto-generate Movie ID ---
    max_id = 0
    for m in movies:
        parts = m.split(",", 1)
        if parts[0].startswith("MV"):
            try:
                num = int(parts[0][2:])
                if num > max_id:
                    max_id = num
            except ValueError:
                continue
    movie_id = f"MV{max_id + 1:02d}"
    print(f"Auto-generated Movie ID: {movie_id}")

    # --- Enter Movie Title ---
    t = 0
    while t == 0:
        title = input("Enter Movie Title (only letters/numbers, single space allowed): ").strip()
        valid = True
        if title == "":
            valid = False
        else:
            parts = title.split(" ")
            for p in parts:
                if p == "" or not p.isalnum():  # only letters or numbers
                    valid = False
                    break
        if valid:
            t = 1
        else:
            print("Title can only contain letters and numbers, with a single space between words (e.g. Marvel 3).")

    # --- Enter Duration ---
    t = 0
    while t == 0:
        duration = input("Enter Duration (only numbers, e.g. 120): ").strip()
        if duration.isdigit() and 1 <= len(duration) <= 3:
            duration = duration + "min"   # auto add "min"
            t = 1
        else:
            print("Duration must be 1-3 digits (e.g. 120).")

    # --- Save to movie.txt ---
    record = f"{movie_id},{title},{duration}"
    add_file("movie.txt", record)
    print(f"Movie {movie_id} added successfully!")

def view_movies():#View Movie Info
    movies = read_file("movie.txt")
    if not movies:
        print("No movies available.")
        return
    print("\n--- Movie Listings ---")
    print("")
    for m in movies:
        print(m)
    print("")
    print("-----------------------")

def edit_movie():#Edit Movie Info
    movies = read_file("movie.txt")
    if not movies:
        print("No movies available.")
        return

    print("\n--- Current Movies ---")
    p_movies()

    #Check if target Movie ID exists
    t=1
    movie_id = ""
    while t == 1:
        movie_id = input("Enter Movie ID to edit (e.g. MV01): ")
        if any(m.split(",")[0] == movie_id for m in movies if m.strip()):
            t=0
        else:
            print(f"Movie ID '{movie_id}' not found. Please try again.\n")

    updated = []
    for m in movies:
        parts = m.split(",")
        if parts[0] == movie_id:
            print(f"Current data: {m}")

            #Check New Title
            t=1
            while t == 1:
                title = input("Enter new Title (letters/numbers only, single space allowed): ")
                valid = True
                if title.strip() == "":
                    valid = False
                else:
                    parts_title = title.split(" ")
                    for p in parts_title:
                        if p == "":  # avoid multiple spaces
                            valid = False
                            break
                        if not p.isalnum():  # must be letters or numbers
                            valid = False
                            break
                if valid:
                    t=0
                else:
                    print("Title can only contain letters and numbers, with a single space between words (e.g. Marvel 3).")

            #Check New Duration
            t=1
            while t == 1:
                duration = input("Enter new Duration (only numbers, e.g. 120): ")
                if duration.isdigit() and 1 <= len(duration) <= 3:
                    duration = duration + "min"
                    t=0
                else:
                    print("Duration must be 1-3 digits (e.g. 120).")

            updated.append(f"{movie_id},{title},{duration}")
        else:
            updated.append(m)

    write_file("movie.txt", updated)
    print(f"Movie {movie_id} updated successfully!")

def remove_movie():#Remove Movie
    movies = read_file("movie.txt")
    if not movies:
        print("No movies to remove.")
        return

    print("\n--- Current Movies ---")
    for m in movies:
        print(m)

    #Loop until a valid Movie ID is entered
    t=1
    movie_id = ""
    while t == 1:
        movie_id = input("Enter Movie ID to remove: ")
        if any(m.split(",")[0] == movie_id for m in movies if m.strip()):
            t=0
        else:
            print(f"Movie ID '{movie_id}' not found. Please try again.\n")

    # 🔹 Remove the movie
    new_list = [m for m in movies if not m.startswith(movie_id + ",")]

    write_file("movie.txt", new_list)
    print(f"Movie {movie_id} removed successfully ^w^!")
#----------------Showtime_Function-------------------------
def add_showtime():#Add Showtime
    schedules = read_file("showtime.txt")
    movies = read_file("movie.txt")
    valid_movie_ids = [m.split(",")[0] for m in movies if m.strip()]

    if not valid_movie_ids:
        print("No movies available. Please add movies first.")
        return

    p_movies()

    # Input movie ID
    t = 1
    while t == 1:
        movie_id = input("Enter Movie ID: ").strip()
        if movie_id in valid_movie_ids:
            t = 0
        else:
            print("Movie ID does not exist. Try again.")

    # Input valid date
    date_str = valid_date()

    # Input valid time
    time_str = valid_time()

    # Input valid hall
    t = 1
    while t == 1:
        auditorium = input("Enter Auditorium (number only 1-8): ").strip()
        if auditorium.isdigit():
            num = int(auditorium)
            if 1 <= num <= 8:
                auditorium = f"Hall {num}"
                t = 0
            else:
                print("Auditorium must be between 1 and 8.")
        else:
            print("Invalid input. Enter numbers only.")

    # Generate new showtime ID
    showtime_id = generate_showtime_id(schedules)
    record = f"{showtime_id},{movie_id},{date_str},{time_str},{auditorium}"

    # Check for duplicates
    duplicate = False
    for s in schedules:
        parts = s.split(",")
        if len(parts) == 5 and parts[1] == movie_id and parts[2] == date_str and parts[3] == time_str and parts[4] == auditorium:
            duplicate = True
            break

    if duplicate:
        print("This showtime already exists. Please enter a new one.")
    else:
        add_file("showtime.txt", record)
        print(f"Showtime {showtime_id} added successfully.")
        print("------------------------------------------------")

def edit_showtime():#Edit Showtime Info
    schedules = read_file("showtime.txt")
    movies = read_file("movie.txt")
    valid_movie_ids = [m.split(",")[0] for m in movies if m.strip()]

    if not schedules:
        print("No showtimes available.")
        return

    print("\n--- Current Showtimes ---")
    for s in schedules:
        print(s)

    # Select correct showtime ID
    t = 1
    while t == 1:
        target_id = input("Enter Showtime ID (e.g. ST06) you want to edit: ").strip()
        if any(s.split(",")[0] == target_id for s in schedules if s.strip()):
            t = 0
        else:
            print("Showtime ID not found. Try again.")

    updated = []

    for s in schedules:
        parts = s.split(",")
        if len(parts) == 5:
            showtime_id, movie_id, date_str, time_str, auditorium = parts
            if showtime_id == target_id:
                print(f"Current Showtime: {s}")

                # Select new movie ID
                p_movies()
                t = 1
                while t == 1:
                    new_movieid = input("Enter new Movie ID: ").strip()
                    if new_movieid in valid_movie_ids:
                        t = 0
                    else:
                        print("Movie ID not found. Try again.")

                # Select new date
                new_date = valid_date()

                # Select new time
                new_time = valid_time()

                # Select new auditorium
                t = 1
                while t == 1:
                    new_aud = input("Enter new Auditorium (1-8 only): ").strip()
                    if new_aud.isdigit():
                        num = int(new_aud)
                        if 1 <= num <= 8:
                            new_aud = f"Hall {num}"
                            t = 0
                        else:
                            print("Auditorium must be between 1 and 8.")
                    else:
                        print("Invalid input. Enter numbers only.")

                updated.append(f"{showtime_id},{new_movieid},{new_date},{new_time},{new_aud}")
            else:
                updated.append(s)
        else:
            updated.append(s)

    write_file("showtime.txt", updated)
    print("Showtime updated successfully.")
    print("--------------------------------------")

def remove_showtime():#Delete Showtime
    schedules = read_file("showtime.txt")
    if not schedules:
        print("No showtimes available.")
        return

    print("\n--- Current Showtimes ---")
    for s in schedules:
        print(s)

    t=1
    target_id = ""

    while t == 1:
        target_id = input("Enter Showtime ID (e.g. ST06) to remove: ")
        for s in schedules:
            parts = s.split(",")
            if parts and parts[0] == target_id:
                t=0
                break
        if t == 1:
            print(f"Showtime ID '{target_id}' not found. Please try again.\n")

    #Delete target Showtime
    new_list = []
    for s in schedules:
        parts = s.split(",")
        if len(parts) == 5:
            showtime_id, movie_id, date_str, time_str, auditorium = parts
            if showtime_id == target_id:
                print(f"Removing: {s}")
                continue
        new_list.append(s)

    write_file("showtime.txt", new_list)
    print(f"Showtime {target_id} removed successfully ^w^!")
    print("----------------------------------------------")

def view_showtime():#View Showtime
    showtime = read_file("showtime.txt")
    if not showtime:
        print("No movies available.")
        return
    print("\n----Showtime_List----")
    print("")
    for s in showtime :
        print(s)
    print("")
    print("-----------------------")
#----------------------Ticket_Discount_Function-------------
def view_ticket_prices():#View Ticket Price
    prices = read_file("ticket.txt")
    if not prices:
        print("No ticket prices set yet.")
        return
    print("\n--- Ticket Prices ---")
    for p in prices:
        print(p)
    print("----------------------")

def add_ticket_price():#Add Ticket Price
    try:
        prices = read_file("ticket.txt")
    except FileNotFoundError:
        write_file("ticket.txt", [])
        prices = []

    #Enter category (alphabets only)
    t = 1
    while t == 1:
        category = input("Enter ticket category (e.g. Student): ").strip()
        if category.replace(" ", "").isalpha():
            t = 0
        else:
            print("Invalid category. Use alphabets only.")

    #Enter price (numbers only)
    t = 1
    while t == 1:
        price = input("Enter price (numbers only): ").strip()
        if price.isdigit():
            t = 0
        else:
            print("Invalid price. Use numbers only.")

    #Generate ID and record
    new_id = len(prices) + 1
    record = f"{new_id},{category},RM {price}"
    prices.append(record)

    # Renumber and save
    prices = renumber_ticket_prices(prices)
    write_file("ticket.txt", prices)
    print("Ticket price added successfully.")

def delete_ticket_price():#Delete Ticket Price
    prices = read_file("ticket.txt")
    if not prices:
        print("No ticket prices record to delete.")
        return

    view_ticket_prices()

    t=1
    while t == 1:
        target = input("Enter ticket number to delete: ").strip()
        if target.isdigit():
            target = int(target)
            if 1 <= target <= len(prices):
                t=0
            else:
                print("Invalid number. Please select from the list.")
        else:
            print("Invalid input. Enter numbers only.")

    new_list = []
    for i, line in enumerate(prices, start=1):
        if i == target:
            print(f"Removing: {line}")
            continue
        new_list.append(line)

    new_list = renumber_ticket_prices(new_list)
    write_file("ticket.txt", new_list)
    print("Ticket price removed successfully.")

def edit_ticket_price(): #Edit Ticket Price
    prices = read_file("ticket.txt")
    if not prices:
        print("No ticket prices to edit.")
        return

    view_ticket_prices()

    t=1
    while t == 1:
        target = input("Enter ticket number to edit: ").strip()
        if target.isdigit():
            target = int(target)
            if 1 <= target <= len(prices):
                t=0
            else:
                print("Invalid number. Please select from the list.")
        else:
            print("Invalid input. Enter numbers only.")

    new_list = []
    for i, line in enumerate(prices, start=1):
        if i == target:
            parts = line.split(",")
            _, category, _ = parts
            print(f"Editing {line}")

            t=1
            while t == 1:
                new_price = input(f"Enter new price for {category} (numbers only): ").strip()
                if new_price.isdigit():
                    t=0
                else:
                    print("Invalid price. Enter numbers only.")

            new_list.append(f"{i},{category},RM {new_price}")
        else:
            new_list.append(line)

    write_file("ticket.txt", new_list)
    print("Ticket price updated successfully.")

def view_discount_rules():#View Discount Rules
    try:
        rules = read_file("discount.txt")
    except FileNotFoundError:
        print("No discount rules found.")
        return

    if not rules:
        print("No discount rules available.")
        return

    print("\n--- Discount Rules ---")
    for r in rules:
        times, discount = r.split(",")
        print(f"Purchase {times} → {discount} off")
    print("-----------------------")

def add_discount_rule():#Add Discount Rule
    try:
        rules = read_file("discount.txt")
    except FileNotFoundError:
        write_file("discount.txt", [])
        rules = []

    # Enter purchase count
    t=1
    while t == 1:
        times = input("Enter purchase count (e.g. 5): ").strip()
        if times.isdigit():
            t=0
        else:
            print("Invalid input. Enter numbers only.")

    # Enter discount percent
    t=1
    while t == 1:
        discount = input("Enter discount percent (e.g. 10): ").strip()
        if discount.isdigit():
            t=0
        else:
            print("Invalid input. Enter numbers only.")

    # Save rule
    rules.append(f"{times},{discount}%")
    write_file("discount.txt", rules)
    print("Discount rule added successfully.")

def delete_discount_rule():#Delete Discount Rule
    try:
        rules = read_file("discount.txt")
    except FileNotFoundError:
        print("No discount rules found.")
        return

    if not rules:
        print("No discount rules available.")
        return

    t=1
    while t == 1:
        view_discount_rules()
        target = input("Enter purchase count to delete: ").strip()
        if target.isdigit() and any(r.split(",")[0] == target for r in rules):
            t=0
        else:
            print("Invalid input. Please enter a purchase count from the list.")

    new_list = [r for r in rules if r.split(",")[0] != target]
    write_file("discount.txt", new_list)
    print("Discount rule deleted successfully.")

def edit_discount_rule():  # Edit Discount Rule
    try:
        rules = read_file("discount.txt")
    except FileNotFoundError:
        print("No discount rules found.")
        return

    if not rules:
        print("No discount rules available.")
        return

    # Select rule to edit
    t = 1
    while t == 1:
        view_discount_rules()
        target = input("Enter purchase count to edit: ").strip()
        if target.isdigit() and any(r.split(",")[0] == target for r in rules):
            t = 0
        else:
            print("Invalid input. Please enter a purchase count from the list.")

    # Edit the selected rule
    new_list = []
    for r in rules:
        parts = r.split(",")
        if parts[0] == target:
            print(f"Editing rule: [{r}]")

            t2 = 1
            while t2 == 1:
                new_discount = input("Enter new discount percent (numbers only): ").strip()
                if new_discount.isdigit():
                    new_list.append(f"{target},{new_discount}%")
                    t2 = 0
                else:
                    print("Invalid input. Enter numbers only.")
        else:
            new_list.append(r)

    write_file("discount.txt", new_list)
    print("Discount rule updated successfully.")
#-------------Report and Summaries Function-----------------
def booking_report_all():#Review all booking report
    try:
        receipts = read_file("receipt.txt")
    except FileNotFoundError:
        print("No receipts found.")
        return

    if not receipts:
        print("No receipts available.")
        return

    total_bookings = len(receipts)
    showtime_count = {}
    payment_summary = {"cash": 0.0, "card": 0.0}
    revenue_by_showtime = {}
    total_revenue = 0.0

    for r in receipts:
        parts = r.split(",")
        if len(parts) != 7:
            continue
        _, _, showtime_id, _, price, payment, _ = parts
        price = float(price.strip('RM'))

        showtime_count[showtime_id] = showtime_count.get(showtime_id, 0) + 1
        total_revenue += price
        if payment.lower() in payment_summary:
            payment_summary[payment.lower()] += price
        revenue_by_showtime[showtime_id] = revenue_by_showtime.get(showtime_id, 0) + price

    print("\n--- Overall Booking Reports ---")
    print(f"Total Bookings: {total_bookings}")
    print("\nBookings per Showtime:")
    for st, count in showtime_count.items():
        print(f"  {st}: {count} bookings")

    print("\n--- Revenue Summary ---")
    print(f"Total Revenue: RM {total_revenue:.2f}")
    print("By Payment Method:")
    for method, amount in payment_summary.items():
        print(f"  {method.capitalize()}: RM {amount:.2f}")

    print("\nRevenue by Showtime:")
    for st, amount in revenue_by_showtime.items():
        print(f"  {st}: RM {amount:.2f}")

    print("--------------------------")

def booking_report_by_movie():#Booking report filtered by MovieID
    mapping = load_showtime_mapping()
    if not mapping:
        print("No showtime data found.")
        return

    try:
        receipts = read_file("receipt.txt")
    except FileNotFoundError:
        print("No receipts found.")
        return

    if not receipts:
        print("No receipts available.")
        return

    # --- List Available Movies ---
    all_movies = sorted(set(mapping.values()))
    print("\nAvailable Movies:")
    for mv in all_movies:
        print(mv)
    print("-----------------")

    # --- Input MovieID with error checking ---
    t=1
    while t == 1:
        target_movie = input("Enter MovieID (e.g. MV01): ").strip()
        if target_movie in all_movies:
            t=0
        else:
            print("Invalid MovieID. Please enter one from the list.")

    # --- Filter receipts ---
    total_revenue = 0.0
    count = 0

    print(f"\n--- Booking Report for {target_movie} ---")
    for r in receipts:
        parts = r.split(",")
        if len(parts) >= 3:
            receipt_id, user, st_id = parts[0], parts[1], parts[2]
            if mapping.get(st_id) == target_movie:
                print(r)
                count += 1
                try:
                    total_revenue += float(parts[4])
                except:
                    pass

    print("---------------------------------------")
    print(f"Total Bookings: {count}")
    print(f"Total Revenue: RM {total_revenue:.2f}")


    # --- receipts ---
    total_bookings = 0
    total_revenue = 0.0
    payment_summary = {"cash": 0.0, "card": 0.0}
    revenue_by_showtime = {}

    for r in receipts:
        parts = r.split(",")
        if len(parts) != 7:
            continue
        _, _, showtime_id, _, price, payment, _ = parts
        if showtime_id in mapping and mapping[showtime_id] == target_movie:
            price = float(price.strip('RM'))
            total_bookings += 1
            total_revenue += price
            if payment.lower() in payment_summary:
                payment_summary[payment.lower()] += price
            revenue_by_showtime[showtime_id] = revenue_by_showtime.get(showtime_id, 0) + price

    print(f"\n--- Reports for Movie {target_movie} ---")
    print(f"Total Bookings: {total_bookings}")
    print("\n--- Revenue Summary ---")
    print(f"Total Revenue: RM {total_revenue:.2f}")
    print("By Payment Method:")
    for method, amount in payment_summary.items():
        print(f"  {method.capitalize()}: RM {amount:.2f}")

    print("\nRevenue by Showtime:")
    for st, amount in revenue_by_showtime.items():
        print(f"  {st}: RM {amount:.2f}")

    print("--------------------------")
#--------------------Sub_Menu-------------------------------
def manage_movie_menu():#Movie Menu
    t=1
    while t == 1:
        print("\n----- Manage Movie Menu -----")
        print("1. Add Movie")
        print("2. View Movies")
        print("3. Edit Movie")
        print("4. Remove Movie")
        print("0. Back to Cinema Manager Menu")
        print("-------------------------------")

        choice = input("Enter your choice(0-4): ")

        if choice == "1":
            add_movie()
        elif choice == "2":
            view_movies()
        elif choice == "3":
            edit_movie()
        elif choice == "4":
            remove_movie()
        elif choice == "0":
            print("Back to Menu ing.....")
            t=0
        else:
            print("Invalid choice. Try again.")

def manage_showtime_menu():#Showtime Menu
    t=1
    while t == 1:
        print("\n---- Manage Showtime Menu ----")
        print("1. Add Showtime")
        print("2. View Showtime")
        print("3. Delete Showtime")
        print("4. Edit Showtime")
        print("0. Back to Cinema Manager Menu")
        print("--------------------------------")

        choice = input("Enter your choice(0-4): ")
        
        if choice == "1":
            add_showtime()
        elif choice == "2":
            view_showtime()
        elif choice == "3":
            remove_showtime()
        elif choice == "4":
            edit_showtime()
        elif choice == "0":
            print("Back to Menu ing.....")
            t=0
        else:
            print("Invalid choice. Try again.")

def manage_ticket_price_menu():#Ticket Price Menu
    t=1
    while t == 1:
        print("\n--- Manage Ticket Price Menu ---")
        print("1. View Ticket Price")
        print("2. Add Ticket Price")
        print("3. Delete Ticket Price")
        print("4. Edit Ticket Price")
        print("0. Back to Ticket Price/Discount Menu")
        print("-----------------------------------")

        choice = input("Enter your choice(0-4): ")
        
        if choice == "1":
            view_ticket_prices()
        elif choice == "2":
            add_ticket_price()
        elif choice == "3":
            delete_ticket_price()
        elif choice == "4":
            edit_ticket_price()

        elif choice == "0":
            print("Logging out...")
            t=0
        else:
            print("Invalid choice. Try again.")

def manage_discount_menu():#Discount Menu
    t=1
    while t == 1:
        print("\n--- Manage Discount Menu ---")
        print("1. View discount rules")
        print("2. Add discount rule")
        print("3. Delete discount rule")
        print("4. Edit discount rule")
        print("0. Back to Ticket Price/Discount Menu")
        print("-----------------------------------")

        choice = input("Enter your choice(0-4): ")

        if choice == "1":
            view_discount_rules()
        elif choice == "2":
            add_discount_rule()
        elif choice == "3":
            delete_discount_rule()
        elif choice == "4":
            edit_discount_rule()

        elif choice == "0":
            print("Logging out...")
            t=0
        else:
            print("Invalid choice. Try again.")

def manage_ticketprice_discount_menu():#Ticket Price and Discount Menu
    t=1
    while t == 1:
        print("\n--- Manage Ticket Price/Discount Menu ---")
        print("1. Manage Ticket Price Systems")
        print("2. Manage Discount Systems")
        print("0. Back to Cinema Manager Menu")
        print("-----------------------------------")

        choice = input("Enter your choice(0-2): ")

        if choice == "1":
            manage_ticket_price_menu()
        elif choice == "2":
            manage_discount_menu()
        elif choice == "0":
            print("Logging out...")
            t=0
        else:
            print("Invalid choice. Try again.")

def manage_booking_reports_menu():#Report and Summaries Menu
    t=1
    while t == 1:
        print("\n--- Booking Reports & Revenue Summaries ---")
        print("1. View All Reports")
        print("2. View Reports by MovieID")
        print("0. Back to Manager Menu")

        choice = input("Enter your choice(0-2): ")

        if choice == "1":
            booking_report_all()
        elif choice == "2":
            booking_report_by_movie()
        elif choice == "0":
            t=0
        else:
            print("Invalid choice. Try again.")
#------------------------Main_CM_Menu------------------------------
def cinema_manager_menu():#Cinema Manager Main Menu
    t=1
    while t == 1:
        print("\n---- Cinema Manager Menu ----")
        print("1. Movie System")
        print("2. Showtime System")
        print("3. Ticket & Discount System")
        print("4. Reports & Summaries System")
        print("0. Back to Main Menu")
        print("-------------------------------")

        choice = input("Enter your choice(0-4): ")

        if choice == "1":
            manage_movie_menu()
        elif choice == "2":
            manage_showtime_menu()
        elif choice == "3":
            manage_ticketprice_discount_menu()
        elif choice == "4":
            manage_booking_reports_menu()
        elif choice == "0":
            print("Back to Main Menu...")
            t=0
        else:
            print("Invalid choice. Try again.")
    return t
