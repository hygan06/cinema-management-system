def role():
    role_file = open('role.txt','r') # open role.txt file to read
    role = role_file.readline()#reads a single line of role.txt
    role_list = role.split(',') #split them into lists
    role_file.close() #close role.txt


    
    print(f'Available roles: {role_list}')
    current_role = ''
    while current_role not in role_list: #use while loop to let users input in the correct format
        current_role = input('Select your role: ').lower().lstrip().rstrip()
        if current_role == 'exit':
            raise SystemExit('Exiting....') # stops the execution of program 
        elif current_role not in role_list: #When the input not inside the roles list
            print('Please select the roles in the list. ') #Inform user the role chose is not available
        else:
            return current_role,role_list
#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def staff_login(current_role):
    password = ''
    login_status = 0
    staff_list = []
    staff_file = open('staff.txt','r') # open staff.txt file to read
    staff_line = staff_file.readlines() # read the whole text file and insert every newline as a value in a list
    for staff_lines in staff_line:
        staff_list.append(staff_lines.strip().split(',')) #nested list
    staff_file.close() # stop reading staff.txt file
    count = 0 #assign a variable for giving while loop line 31 a variable for condition checking
    while login_status == 0:        
        if count >= len(staff_list):
            print('Invalid username. \nPlease try again. ') #Inform user invalid username
        count = 0 # renew sentinel value
        username = input('Enter your username: ').lstrip().rstrip()
        if username.lower() == 'exit':
            return username #exit staff_login() function
        for staff in staff_list: #look through every sublists
            if current_role == staff[0]:
                if username.title() == staff[1]: #change format of input to titile(Capitalize the first word of the string and after spaces)
                    while password != staff[2]:
                        password = input('Enter your password: ')
                        if password != staff[2]:
                            print('Incorrect password. \nPlease try again. ')
                    else:
                        print(f'Welcome, {staff[1]}. ')
                        login_status = 1 #update control
                        return staff
                else:
                    count +=1 #Count times looking through the staff_list
                    
            else:
                count += 1
#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def cus_login():
    login_status = 0
    password = ''
    customer_list = []
    customer_file = open('customers.txt','r') # open staff.txt file to read
    customer_line = customer_file.readlines() # read the whole text file and insert every newline as a value in a list
    for customer_lines in customer_line:
        customer_list.append(customer_lines.strip().split(',')) #nested list
    customer_file.close() # stop reading staff.txt file
    count = 0 #assign a variable for giving while loop line 31 a variable for condition checking
    while login_status == 0:
        if count >= len(customer_list):
            print('Invalid username. \nPlease try again. ') #Inform user invalid username
        count = 0 # renew sentinel value
        username = input('Enter your username: ').lstrip().rstrip()
        if username.lower() == 'exit':
            return username
        for customer in customer_list: #look through every sublists
            if username == customer[0]: #
                while password != customer[1]:
                    password = input('Enter your password: ')
                    if password != customer[1]:
                        print('Incorrect password. \nPlease try again. ')
                else:
                    print(f'Welcome, {customer[0]}. ')
                    login_status = 1 #update control
                    return customer
            else:
                count +=1 #Count times looking through the customer_list
                        
            
#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def main_menu():
    import customer  # Import functions from customer.py into this python file
    choice = ('yes','no')  
    l = 0 #sentinel value for while loop at line 99
    check_account = ''
    while check_account not in choice : #Loops when the input is not yes or no
        check_account = input('Do you have a account?(yes/no)').lower().strip()
        if check_account == choice[0]:
            print('Nice!')
        elif check_account == choice[1]:
            print('Lets go register an account')
            while l == 0:
                l = customer.register() #register() function from customer.py(filename.function)
        elif check_account == 'exit':
            confirm = ''
            while confirm not in choice:
                confirm = input("Are you sure you want to exit? (yes/no): ").lower().strip()
            if confirm == choice[0]:
                print('Thank you for using XXX Cinema. Goodbye!')
                raise SystemExit('Exiting....') # stops the execution of program
            elif confirm == choice[1]:
                continue
            else:
                print('Please enter yes or no. ')

        else:
            print('Please input yes or no. ')  

    try:
        role_test = open('role.txt','r')
        role_test.close()
    except FileNotFoundError: #runs indented block when a specific error occured instead prompt error
        print ('The roles file is not founded. Please check corresponding files.')
        raise SystemExit('Exiting....') # stops the execution of program
    else:
        current_role = 'exit'
        while current_role == 'exit': #looping when user wants to exit
            current_role,role_list = role()
            if current_role == role_list[3]:
                try:
                    customer_test = open('customers.txt','r')
                    customer_test.close()
                except FileNotFoundError:
                    print ('The customers file is not founded. Please check corresponding files.')
                    raise SystemExit('Exiting....') # stops the execution of program
                else:
                    user = cus_login()
                    
                
            else:
                try:
                    staff_test = open('staff.txt','r') #Locate file and read it
                    staff_test.close()
                except FileNotFoundError: #Error prompt of invalid file
                    print('The staff file is not founded. Please check corresponding files.')
                    raise SystemExit('Exiting....') # stops the execution of program
                else:
                    user = staff_login(current_role) #store current_role variable into staff_login
            current_role = user #assign value for while loop at line 93
        return user,role_list #return needed variables to the main.py file







