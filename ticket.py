import time
l=0
MOVIES_FILE = "movie.txt"
SHOWTIMES_FILE = "showtime.txt"
SEATS_FILE = "seat.txt"
BOOKINGS_FILE = "booking.txt"
RECEIPTS_FILE = "receipt.txt"
TICKETSPRICE_FILE = "ticket.txt"

def load_csv(filename):
    try:
        with open(filename, "r") as f:
            return [line.strip().split(",") for line in f if line.strip()]
    except FileNotFoundError:
        return []

def save_csv(filename, data):
    #"w" means write only
    with open(filename, "w") as f:
        for row in data:
            #add a new row to the file
            #"," means use , to separate
            f.write(",".join(row) + "\n")

def book_ticket():
    movies = load_csv(MOVIES_FILE)
    if not movies:
        print("No movies available.")
        return None
    while l==0:
        print("\nAvailable Movies:")
        #enumerate is the function that adds a counter to an iterable and returns it
        for i, movie in enumerate(movies):
            #example of movie: [movie_id, movie_name, movie_times]
            print(f"{i + 1}. {movie[1]}  \n   {movie[2]}")
        print(f'{i+2}. Exit')
    
        try:
            #minus 1 because index starts from 0
            choice = int(input("Select a movie to book by number: ")) - 1
        #ValueError means the input wrongly like alphabet run the except row
        except ValueError:
            print('Please Enter Your Choice With Number')
            continue
        #the choice must be in the range
        if 0 <= choice < len(movies):
                movie_name = movies[choice][0]
                break
        elif choice == i+1:
            print('Thank your for viewing.')
            return
        else:
            print("Invalid selection.")
            continue

    show_id = display_showtimes_for_movie(movie_name)
    if not show_id:
        return None

    seat_number = display_available_seats(show_id)
    if not seat_number:
        return None

    customer_name = 'Walk-In-Customer'

    seats = load_csv(SEATS_FILE)
    for seat in seats:
        #example of seat: [show_id, seat_number, status]
        if seat[0] == show_id and seat[1] == seat_number:
            seat[2] = "booked"
            break
    save_csv(SEATS_FILE, seats)

    bookings = load_csv(BOOKINGS_FILE)
    #the B means the booking ID start with B
    booking_id = f"B{len(bookings) + 1}"
    bookings.append([booking_id, customer_name, show_id, seat_number])
    save_csv(BOOKINGS_FILE, bookings)

    print(f" Ticket booked successfully. Booking ID: {booking_id}")

    process_payment((booking_id, customer_name, show_id, seat_number))

    return booking_id, customer_name, show_id, seat_number

def display_showtimes_for_movie(movie_name):
    showtimes = load_csv(SHOWTIMES_FILE)
    #Collect all elements that meet the conditions into a new list and assign it to filtered.
    filtered = [s for s in showtimes if s[1] == movie_name]
    if not filtered:
        print("No showtimes available for this movie.")
        return None
    
    while l==0:
        print("\nAvailable Showtimes:")
        #enumerate is the function that adds a counter to an iterable and returns it
        for i, show in enumerate(filtered):
            print(f"{i + 1}. Show ID: {show[0]}, Date: {show[2]}, Time: {show[3]}, Auditorium: {show[4]}")
        print(f'{i+2}. Exit')
        
        try:
            choice = int(input("Select a showtime by number: ")) - 1
        #ValueError means the input wrongly like alphabet run the except row
        except ValueError:
            print("Please Enter Your Choice With Number.")
            continue
        #the choice must be in the range
        if 0 <= choice < len(filtered):
            return filtered[choice][0]
        elif choice == i+1:
            print('Thank your for viewing.')
            return None
        else:
            print("Invalid selection.")
            continue

def display_available_seats(show_id):
    showtimes = load_csv(SHOWTIMES_FILE)
    hall = next((s[4] for s in showtimes if s[0] == show_id), None)
    if not hall:
        print("Hall not found for this showtime.")
        return None

    seats = load_csv(SEATS_FILE)
    hall_seats = [s[0] for s in seats if len(s) > 1 and s[1].strip() == hall.strip()]
    if not hall_seats:
        print(f"No seats found for {hall}.")
        return None

    bookings = load_csv(BOOKINGS_FILE)
    booked = [b[3] for b in bookings if b[2] == show_id]

    #let user can input many times until they choose correctly or exit
    while l==0:
        print(f"\n--- Seats for Show {show_id} ({hall}) ---")
        #enumerate is the function that adds a counter to an iterable and returns it
        for i, seat in enumerate(hall_seats):
            status = "BOOKED" if seat in booked else "AVAILABLE"
            print(f"{i+1}. Seat: {seat} [{status}]")
        print(f"{len(hall_seats)+1}. Exit")

        try:
            choice = int(input("Select a seat by number: ")) - 1
        #ValueError means the input wrongly like alphabet run the except row
        except ValueError:
            #repeat the while loop
            print("Invalid input. Please enter a number.")
            continue

        if 0 <= choice < len(hall_seats):
            seat_number = hall_seats[choice]
            if seat_number in booked:
                print("This seat is already booked. Please choose another one.")
                continue
            return seat_number
        elif choice == len(hall_seats):
            print("Exiting seat selection.")
            return None
        else:
            print("Invalid selection. Please try again.")

def process_payment(booking_info):
    booking_id, customer_name, show_id, seat_number = booking_info
    ticket_prices = load_csv(TICKETSPRICE_FILE)

    while l==0:
        #enumerate is the function that adds a counter to an iterable and returns it
        for i, ticket in enumerate(ticket_prices):
            print(f"{i + 1}. Ticket Type: {ticket[0]} - {ticket[1]}")
        print(f"{len(ticket_prices)+1}. Exit")
        try:
            choice = int(input(f"Please choose your ticket type (1-{len(ticket_prices)}): ")) - 1
        #ValueError means the input wrongly like alphabet run the except row
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        #the choice not more than the choices we given
        if 0 <= choice < len(ticket_prices):
            ticket_type = ticket_prices[choice][0]
            price_selected = ticket_prices[choice][2]
            break
        elif choice == i + 1:
            print("Thank you for viewing.")

            bookings = load_csv(BOOKINGS_FILE)
            for b in bookings:
                if b[0] == booking_id:
                    bookings.remove(b) 
                    break
            save_csv(BOOKINGS_FILE, bookings)
            return
        else:
            print("Invalid selection.")
            continue
    while l==0:
        #strip() means clear the space if the user key in
        #capitalize() means make the c in uppercase and the other in lowercase
        payment_method = input("Enter payment method (Cash/Card): ").strip().capitalize()
        if payment_method in ['Card','Cash']:
            break
        else:
            print('Invalid Input! Please Enter Card or Cash')
            continue
    #show the time right now with (year-month-day hour:minutes:seconds)
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    receipt = [booking_id, customer_name, show_id, seat_number, price_selected, payment_method, timestamp]
    receipts = load_csv(RECEIPTS_FILE)
    #append() means add the new info to the receipt.txt
    receipts.append(receipt)
    save_csv(RECEIPTS_FILE, receipts)
    print("Payment processed and receipt generated.")

    while l==0:
        choice = input("Would you like to view your receipt? (Y/N): ").upper()
        if choice == "Y":
            print("\n--- Receipt ---")
            print(f"Booking ID: {booking_id}")
            print(f"Customer Name: {customer_name}")
            print(f"Show ID: {show_id}")
            print(f"Seat Number: {seat_number}")
            print(f"Ticket Type: {ticket_type}")
            print(f"Price: {price_selected}")
            print(f"Payment Method: {payment_method}")
            print(f"Timestamp: {timestamp}")
            print("---------------")
            break
        elif choice == "N":
            print("Thank you for your purchase!")
            return
        else:
            print("Invalid input. Receipt not displayed.")
            continue

def cancel_or_modify_booking():
    bookings = load_csv(BOOKINGS_FILE)
    while l==0:
        booking_id = input("Enter Booking ID to cancel/modify or type EXIT to return: ").upper()
        if booking_id == "EXIT":
            print("Returning to previous menu.")
            return

        for booking in bookings:
            if booking[0] == booking_id:
                print(f"Booking found: {booking}")
                choice1 = input("Enter 'C' to cancel or 'M' to modify: ").upper()

                if choice1 == "C":
                    confirm = input('Are you sure you want to cancel this booking? (Y/N): ').upper()
                    if confirm == 'Y':
                        bookings.remove(booking)
                        save_csv(BOOKINGS_FILE, bookings)
                        print("Booking cancelled.")
                        return
                    else:
                        print('Booking not cancelled.')
                        continue

                elif choice1 == "M":
                    new_seat = display_available_seats(booking[2])
                    if not new_seat:
                        print("Seat selection failed or cancelled.")
                        return

                    # check if the new seat is already booked
                    all_booked = [b[3] for b in bookings if b[2] == booking[2]]
                    if new_seat in all_booked:
                        print("New seat not available.")
                        return

                    # modify booking
                    print(f"Selected new seat: {new_seat}")
                    booking[3] = new_seat
                    save_csv(BOOKINGS_FILE, bookings)
                    print("Booking modified.")
                    return

                else:
                    print("Invalid choice.")
                    return
        else:
            print("Booking ID not found.")

def view_seating_and_screenings():
    showtimes = load_csv(SHOWTIMES_FILE)
    movies = load_csv(MOVIES_FILE)
    seats_template = load_csv(SEATS_FILE)
    bookings = load_csv(BOOKINGS_FILE)

    if not showtimes:
        print("No showtimes available.")
        return

    #make a dictionary for movie info, key is movie_id, value is (title, duration)
    movie_info = {m[0]: (m[1], m[2]) for m in movies}

    print("\n---- Available Screenings ----")
    for idx, show in enumerate(showtimes):
        movie_id = show[1]
        title, duration = movie_info.get(movie_id, ("Unknown", ""))
        print(f"{idx+1}. Show ID: {show[0]}\
            \n   Movie: {title} ({duration})\
            \n   Time: {show[3]}\
            \n   Auditorium: {show[4]}\
            \n---------------------------------------------------------------------")
    print(f"{len(showtimes)+1}. Exit")

    while True:
        choice = input("\nEnter Show ID or number to view seats (or type EXIT): ").upper()
        if choice == "EXIT" or choice == str(len(showtimes) + 1):
            print("Thank you for viewing.")
            return

        if choice.isdigit() and 1 <= int(choice) <= len(showtimes):
            show_id = showtimes[int(choice)-1][0]  #get the show_id based on the number
            break

        #if user inputs a show_id directly, check if it's valid
        valid_ids = [s[0].upper() for s in showtimes]
        if choice in valid_ids:
            show_id = choice
            break

        print("Invalid Input! Please enter a valid Show ID or number.")

    #find the hall for the selected show_id
    hall = None
    for s in showtimes:
        if s[0] == show_id:
            hall = s[4]
            break
    if not hall:
        print("Invalid Show ID.")
        return

    #seats in the hall
    hall_seats = [s[0] for s in seats_template if s[1] == hall]
    if not hall_seats:
        print(f"No seats found for {hall}.")
        return

    #booked seats
    booked = [b[3] for b in bookings if b[2] == show_id]

    #available seats
    available = [seat for seat in hall_seats if seat not in booked]

    #result
    print(f"\n---- Seating for {show_id} ({hall}) ----")
    print(f"Total Seats: {len(hall_seats)}")
    print(f"Booked Seats ({len(booked)}): {', '.join(booked) if booked else 'None'}")
    print(f"Available Seats ({len(available)}): {', '.join(available) if available else 'None'}")
    print('-----------------------------------')

def search_movie():
    movies = load_csv(MOVIES_FILE)
    if not movies:
        print("No movies available.")
        return

    keyword = input("Enter movie name or keyword to search: ").lower()
    results = [m for m in movies if keyword in m[1].lower()]
    if not results:
        print("No matching movies found.")
        return
    while l==0:
        print("\nSearch Results:")
        for i, movie in enumerate(results):
            print(f"{i + 1}. {movie[1]} - {movie[2]}")
        print(f"{i+2}. Exit")

        try:
            choice = int(input("Select a movie to proceed with booking or exit: ")) - 1
        except ValueError:
            print("Invalid input.")
            continue

        if 0 <= choice < len(results):
            movie_id = results[choice][0]
            break
        elif choice == i+1:
            print("Thank you for viewing.")
            return
        else:
            print("Invalid selection.")
            continue
    show_id = display_showtimes_for_movie(movie_id)
    if not show_id:
        return

    seat_number = display_available_seats(show_id)
    if not seat_number:
        return

    account_id = input("Please Enter Your Name: ")

    bookings = load_csv(BOOKINGS_FILE)
    booking_id = f"B{len(bookings) + 1}"
    bookings.append([booking_id, account_id, show_id, seat_number])
    save_csv(BOOKINGS_FILE, bookings)

    print(f"Ticket booked successfully. Booking ID: {booking_id}")
    process_payment((booking_id, account_id, show_id, seat_number))

def filter_showtimes_by_date():
    showtimes = load_csv(SHOWTIMES_FILE)
    if not showtimes:
        print("No showtimes available.")
        return

    date_input = input("Enter date (YYYY-MM-DD): ")
    filtered = [s for s in showtimes if s[2] == date_input]

    while l==0:
        if filtered:
            print("\nShowtimes on", date_input)
            for i, show in enumerate(filtered):
                print(f"{i+1}. Show ID: {show[0]}, Movie: {show[1]}, Time: {show[3]}, Auditorium: {show[4]}")
            print(f'{i+2}. Exit')
        else:
            print("No showtimes found for this date.")
            return None

        try:
            choice = int(input("Select a movie to proceed with booking or exit: ")) - 1
        except ValueError:
            print("Invalid input.")
            continue

        if 0 <= choice < len(filtered):
            movie_id = filtered[choice][1]
            break
        elif choice == i+1:
            print("Thank you for viewing.")
            return
        else:
            print("Invalid selection.")
            continue

    show_id = display_showtimes_for_movie(movie_id)
    if not show_id:
        return

    seat_number = display_available_seats(show_id)
    if not seat_number:
        return

    account_id = input("Please Enter Your Name: ")

    bookings = load_csv(BOOKINGS_FILE)
    booking_id = f"B{len(bookings) + 1}"
    bookings.append([booking_id, account_id, show_id, seat_number])
    save_csv(BOOKINGS_FILE, bookings)

    print(f"Ticket booked successfully. Booking ID: {booking_id}")
    process_payment((booking_id, account_id, show_id, seat_number))

def ticketing_clerk_menu():
    l=0
    while l==0:
        print("\n------------------------------------ Ticketing Clerk Menu------------------------------------ "\
        "\n1. Book Ticket"
        "\n2. Cancel/Modify Booking"
        "\n3. View Seating and Screening Details"
        "\n4. Search Movie" \
        "\n5. Filter by Time"
        "\n6. Return to Main Menu")
        try:
            choice = input("Enter your choice(1-6): ")
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if choice == "1":
            book_ticket()
        elif choice == "2":
            cancel_or_modify_booking()
        elif choice == "3":
            view_seating_and_screenings()
        elif choice == "4":
            search_movie()
        elif choice == "5":
            filter_showtimes_by_date()
        elif choice == "6":
            while l==0:
                confirm = input("Are you sure you want to exit? (Y/N): ").upper()
                if confirm == "Y":
                    print("Exiting Ticketing Clerk Menu.")
                    l=1
                elif confirm == "N":
                    break
                else:
                    print("Invalid input. Returning to menu.")
                    continue
        else:
            print("Invalid choice. Please try again.")

