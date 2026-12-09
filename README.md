# Cinema Management System

A console-based cinema management project written in Python. It brings customer ticket booking together with role-based workflows for ticketing clerks, cinema managers, and technicians.

## Features

- Customer registration, sign-in, and account updates
- Movie showtime and seat selection with ticket pricing and discounts
- Booking and receipt records
- Staff workflows for cinema management and equipment readiness/maintenance

## Run locally

1. Install Python 3.
2. Clone this repository and open a terminal in the project directory.
3. Run:

   ```bash
   python Main.py
   ```

The program reads and updates the `.txt` files in the project directory. Keep a backup if you want to restore the original demo data after trying the workflows.

## Demo data and limitations

The bundled staff and customer records are fictional demo data. The application stores passwords in plain text and uses local text files for persistence; it is a coursework prototype and is not suitable for real accounts or production use.
