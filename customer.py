import time
l=0
SHOWTIMES_FILE = "showtime.txt"
SEATS_FILE = "seat.txt"
BOOKINGS_FILE = "booking.txt"
RECEIPTS_FILE = "receipt.txt"
MOVIES_FILE = "movie.txt"
TICKETSPRICE_FILE = "ticket.txt"
DISCOUNT_FILE = "discount.txt"

def load_csv(filename):
    try:
        with open(filename, "r") as f:
            return [line.strip().split(",") for line in f if line.strip()]
    except FileNotFoundError:
        return []

def load_discounts(filename="discount.txt"):
    discounts = {}
    try:
        with open(filename, "r") as f:
            for line in f:
                if line.strip():
                    qty, percent = line.strip().split(",")
                    qty = int(qty)
                    percent = float(percent.replace("%", "")) / 100
                    discounts[qty] = percent
    except FileNotFoundError:
        return {}
    return discounts

def get_customer_ticket_count(customer_name):
    receipts = load_csv(RECEIPTS_FILE)
    #means count how many times the customer_name appear in the receipts
    count = sum(1 for r in receipts if r[1] == customer_name)
    return count

def save_csv(filename, data):
    #"w" means write only
    with open(filename, "w") as f:
        for row in data:
            #add a new row to the file
            #"," means use , to separate
            f.write(",".join(map(str, row)) + "\n")

def register():
    print('----Register An Account----')
    username=input('Enter username: ')
    password=input('Enter password (password must more than 6 characters): ')
    while l==0:
        if len(password) >= 6:
            break
        else:
            print('Password must be at least 6 characters long!')
            password=input('Enter password: ')
    email=input('Enter email (Gmail): ')
    while l==0:
        if email.endswith('@gmail.com') and '@' in email and len(email) > 10:
            break
        else:
            print('Invalid email!')
            email=input('Enter email: ')
    phone=input('Enter phone number: ')  
    while l==0:
        #isdigit() means the input is digit or not
        if phone.isdigit():
            break
        else:
            print('Please enter a valid phone number!')
            phone=input('Enter phone number: ')   
        
    try:
        with open('customers.txt', 'r') as f:
            for line in f:
                #check the username already exist or not
                if line.strip().split(',')[0] == username:
                    print('Username already exists. Please try another one.')
                    return
    #if cant find the file
    except FileNotFoundError:
        pass  
    try:
        #'a' means add at the roll behind
        with open('customers.txt', 'a') as f:
            f.write(f"{username},{password},{email},{phone}\n")
        print('Account registered successfully!')
    #show what error occur
    except Exception as e:
        print('Error saving account:', e)
    print('---Account Details---')
    print(f'Username: {username} \nPassword: {password}\nEmail: {email}\nPhone Number: {phone}')
    print('---------------------')
    
def update():
    print('----Update Account Details----')
    username = input('Enter your username: ')
    try:
        with open('customers.txt', 'r') as f:
            lines = f.readlines()
        new_lines = []
        for line in lines:
            fields = line.strip().split(',')
            if fields[0] == username:
                #if user cant input the correct password in 3 times, exit the update process
                for attempt in range(3):
                    current_password = input('Please enter your password: ')
                    if fields[1] == current_password:
                        break
                    else:
                        print(f'Incorrect password. You have {2-attempt} attempts left.')
                else:
                    print('Too many incorrect attempts. Exiting update process.')
                    return

                choice = input('What do you want to update? \n1. Password \n2. Email \n3. Phone Number\n4. Exit\nPlease enter your choice (1-4): ')
                if choice == '1':
                    new_password = input('Enter new password: ')
                    while l==0:
                        if len(new_password) >= 6:
                            break
                        else:
                            print('Password must be at least 6 characters long!')
                            new_password=input('Enter new password: ')
                    fields[1] = new_password
                    print('Password updated successfully!')

                elif choice == '2':
                    new_email = input('Enter new email: ')
                    while l==0:
                        if new_email.endswith('@gmail.com') and '@' in new_email and len(new_email) > 10:
                            break
                        else:
                            print('Invalid email!')
                            new_email=input('Enter new email(Gmail): ')
                    fields[2] = new_email
                    print('Email updated successfully!')

                elif choice == '3':
                    new_phone = input('Enter new phone number: ')
                    while l==0:
                        #isdigit() means the input is digit or not
                        if new_phone.isdigit():
                            break
                        else:
                            print('Please enter a valid phone number!')
                            new_phone=input('Enter new phone number: ')
                    fields[3] = new_phone
                    print('Phone number updated successfully!')

                elif choice == '4':
                    print('Exiting update process.')
                    return

                else:
                    print('Please enter the number 1-3!')
                    return

                print('Account Details:' \
                #.format() will sequentially fill these {} with the corresponding values.
                '\nUsername: {} \nPassword: {} \nEmail: {} \nPhone Number: {}'.format(fields[0],fields[1],fields[2],fields[3]))
                print()
                # update the line in the new_lines list
                new_lines.append(','.join(fields) + '\n')
                # add back all other lines unchanged
                # write all lines back to the file
                with open('customers.txt', 'w') as f:
                    f.writelines(new_lines)
                
                print('Account updated successfully!')
                return

            # if username not found, keep the line unchanged
            new_lines.append(line)

        #for-else structure: else runs if no break occurs
        else:
            print('Username not found!')

    except FileNotFoundError:
        print('No customer data found. Please register first.')

def view():
    movies = load_csv(MOVIES_FILE)
    if not movies:
        print("No movies available.")
        return None
    
    while l==0:
        print("\nAvailable Movies:")
        #enumerate is the function that adds a counter to an iterable and returns it
        for i, movie in enumerate(movies):
            print(f"{i + 1}. {movie[1] }  \n   {movie[2]}")
        print(f'{i+2}. Exit')
        try:
            #minus 1 because index starts from 0
            choice = int(input("Select a movie to book by number: ")) - 1
        #if the input is not a number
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
    
    account_id = input("Enter Your Account ID: ")
    try:
        with open("customers.txt", "r") as f:
            for line in f:
                if line.strip().split(",")[0] == account_id:
                    # found the account
                    break
            else:
                # for-else construct: else runs if no break occurs
                print("Account ID Not Found! Please register first.")
                register()
                return
    except FileNotFoundError:
        print("Account ID Not Found! Please register first.")
        return

    bookings = load_csv(BOOKINGS_FILE)
    booking_id = f"B{len(bookings) + 1}"
    bookings.append([booking_id, account_id, show_id, seat_number])
    save_csv(BOOKINGS_FILE, bookings)

    print(f"Ticket booked successfully. Booking ID: {booking_id}")
    process_payment((booking_id, account_id, show_id, seat_number))
    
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

def history():
    print('----View Booking History----')
    user = input('Enter your username: ')
    bookings = load_csv(BOOKINGS_FILE)
    receipts = load_csv(RECEIPTS_FILE)
    showtimes = load_csv(SHOWTIMES_FILE)

    user_bookings = [b for b in bookings if len(b) and b[1] == user]
    if not user_bookings:
        print("No bookings found for this user.")
        return

    print('Booking History:')
    for i, b in enumerate(user_bookings):
        booking_id = b[0]
        show_id = b[2]
        seat = b[3]
        # check showtime info
        show_info = next((s for s in showtimes if len(s) and s[0] == show_id), None)
        if show_info:
            movie_name = show_info[1]
            time = show_info[2]
            auditorium = show_info[3]
        else:
            movie_name = "Unknown"
            time = "Unknown"
            auditorium = "Unknown"
        # check receipt info
        receipt_info = next((r for r in receipts if len(r) and r[0] == booking_id), None)
        if receipt_info:
            price = receipt_info[4]
            payment_method = receipt_info[5]
            timestamp = receipt_info[6]
        else:
            price = "N/A"
            payment_method = "N/A"
            timestamp = "N/A"
        print(f"{i+1}. Movie: {movie_name}, Showtime: {time}, Auditorium: {auditorium}, Seat: {seat}")
        print(f"   Booking ID: {booking_id}\n   Price: {price}\n   Payment: {payment_method}\n   Time: {timestamp}")
        print('-----------------------------')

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

    account_id = input("Enter Your Account ID: ")
    try:
        with open("customers.txt", "r") as f:
            for line in f:
                if line.strip().split(",")[0] == account_id:
                    # found the account
                    break
            else:
                # for-else construct: else runs if no break occurs
                print("Account ID Not Found! Please register first.")
                register()
                return
    except FileNotFoundError:
        print("Account ID Not Found! Please register first.")
        return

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

    account_id = input("Enter Your Account ID: ")
    try:
        with open("customers.txt", "r") as f:
            for line in f:
                if line.strip().split(",")[0] == account_id:
                    # found the account
                    break
            else:
                # for-else construct: else runs if no break occurs
                print("Account ID Not Found! Please register first.")
                register()
                return
    except FileNotFoundError:
        print("Account ID Not Found! Please register first.")
        return

    bookings = load_csv(BOOKINGS_FILE)
    booking_id = f"B{len(bookings) + 1}"
    bookings.append([booking_id, account_id, show_id, seat_number])
    save_csv(BOOKINGS_FILE, bookings)

    print(f"Ticket booked successfully. Booking ID: {booking_id}")
    process_payment((booking_id, account_id, show_id, seat_number))

def process_payment(booking_info):
    booking_id, customer_name, show_id, seat_number = booking_info
    ticket_prices = load_csv(TICKETSPRICE_FILE)
    discounts = load_discounts(DISCOUNT_FILE)
    ticket_count = get_customer_ticket_count(customer_name) + 1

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
            price_selected = float(ticket_prices[choice][2].replace("RM", "").strip())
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

    discount_rate = 0
    if ticket_count in discounts:
        discount_rate = discounts[ticket_count]
        print(f"Congratulations! You received a {int(discount_rate * 100)}% discount for your {ticket_count}th ticket!")

    final_price = price_selected * (1 - discount_rate)
    final_price = round(final_price, 2)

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

    receipt = [booking_id, customer_name, show_id, seat_number, f"{final_price:.2f}", payment_method, timestamp]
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
            if discount_rate > 0:
                print(f"Discount Applied: {int(discount_rate * 100)}%")
                print(f"Final Price: {final_price}")
                print(f"Payment Method: {payment_method}")
                print(f"Timestamp: {timestamp}")
                print("---------------")
            break
        elif choice == "N":
            print("Thank you for your purchase!")
            return
            break
        elif choice == "N":
            print("Thank you for your purchase!")
            return
        else:
            print("Invalid input. Receipt not displayed.")
            continue

def customer_menu():
    l=0
    while l==0:    
        print('------------------------------------ Welcome to XXX Cinema------------------------------------ ')
        print('1. Register An Account' \
        '\n2. Update Account Details' \
        '\n3. View Movies' \
        '\n4. Cancel Tickets/ Modify Booking' \
        '\n5. View Booking History' \
        '\n6. Search Movie' \
        '\n7. Filter by Time'\
        '\n8. Return to Main Menu' )
        try:
            choice=int(input('Please enter your choice (1-8): '))
        except ValueError:
            print('Invalid input. Please enter a number.')
            continue
        if choice==1:
            register()
        elif choice==2:
            update()
        elif choice==3:
            view()
        elif choice==4:
            cancel_or_modify_booking()
        elif choice==5:
            history()
        elif choice==6:
            search_movie()
        elif choice==7:
            filter_showtimes_by_date()
        elif choice==8:
            while l==0:
                confirm = input("Are you sure you want to exit? (Y/N): ").upper()
                if confirm == "Y":
                    print("Exiting........")
                    print('Thank you for using XXX Cinema. Goodbye!')
                    l=1
                elif confirm == "N":
                    break
                else:
                    print("Invalid input!")
        else:
            print('Please enter the number 1-8!')
            continue

