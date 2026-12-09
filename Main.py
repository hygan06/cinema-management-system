import CinemaM,Main_menu,ticket,Technician,customer # Import functions into this python file
login = 0
while login != 1: # run specific functions based on roles(filename.function)
    user, role_list = Main_menu.main_menu()
    if user[0] == role_list[0]:
        login = ticket.ticketing_clerk_menu()
    elif user[0] == role_list[1]:
        login = CinemaM.cinema_manager_menu()
    elif user[0] == role_list[2]:
        login = Technician.technician_menu()
    else:
        login = customer.customer_menu()
