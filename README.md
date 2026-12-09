# CineFlex Cinema Management System

A Python console application for cinema operations, built as a university group project. It brings customer ticket booking together with staff workflows for cinema management and equipment support.

## Features

- Customer registration and sign-in
- Browse movies and showtimes
- Choose seats and create ticket bookings
- Apply discount rules and record payments
- Staff menus for ticketing, cinema management, and technician issue tracking
- Flat-file persistence using CSV-like text files

## Run locally

Requires Python 3. No third-party packages are required.

```powershell
python Main.py
```

Run the command from the repository folder because the application reads and writes its `.txt` data files relative to the current working directory.

## Demo accounts

The included data files contain synthetic demo records. For example:

- Customer: `demo_customer` / `demo123`
- Ticketing clerk: `Demo Clerk` / `demo123`
- Cinema manager: `Demo Manager` / `demo123`
- Technician: `Demo Technician` / `demo123`

These credentials are for local demonstration only. The application stores passwords in plaintext and is not suitable for real accounts or deployment.

## Project structure

| File | Purpose |
| --- | --- |
| `Main.py` | Application entry point and role routing |
| `Main_menu.py` | Role selection, authentication, and initial menus |
| `customer.py` | Customer registration and booking flows |
| `ticket.py` | Ticketing clerk workflows |
| `CinemaM.py` | Cinema manager workflows |
| `Technician.py` | Equipment and maintenance issue workflows |
| `*.txt` | Demo records and local application data |

## Technical notes

This project demonstrates procedural Python, modular program structure, console interaction, file I/O, validation loops, and role-based menus. Data is stored in plain text files, so the project is intended as a learning/demo application rather than a production booking service.

## Project origin

Prepared as a portfolio presentation of the CT108-3-1 PYP Group 61 coursework. The application files are retained as the group project source; demo personal data and credentials have been replaced for safe sharing.
