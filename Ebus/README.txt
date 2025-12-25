README

# EBUS – ONLINE BUS BOOKING & MANAGEMENT SYSTEM

EBUS is a Django-based web application designed to manage an online bus booking system with role-based access for Admin, Driver, and User.

This project is developed as an academic and learning-based application using Django framework.

---

## PROJECT FEATURES

1. User Registration and Login
2. Driver Registration with Admin Approval
3. Admin Dashboard for Managing Drivers and Users
4. Ride Booking System for Users
5. Secure Login and Logout
6. Role-Based Access Control

---

## USER ROLES

ADMIN:

* Login to admin dashboard
* Approve or reject drivers
* View users, drivers, and bookings
* Secure logout

DRIVER:

* Register as a driver
* Submit license and contact details
* Await admin approval
* View assigned rides after approval

USER:

* Register and login
* View available rides
* Book rides
* View booking history
* Manage profile

---

## TECHNOLOGIES USED

Backend   : Django (Python)
Frontend  : HTML, CSS, Bootstrap
Database  : SQLite
Auth      : Django Authentication System

---

## PROJECT STRUCTURE

EBUS/
|
|-- Ebus/                Main project settings
|-- EbusUser/            User module
|-- EbusDriver/          Driver module
|-- templates/           HTML templates
|-- static/              CSS, Images
|-- manage.py
|-- README.txt

---

## INSTALLATION STEPS

1. Clone the repository
   git clone -> https://github.com/swetamohapatra98/Ebus-Management-Sytem.git
   cd EBUS

2. Create virtual environment
   python -m venv env
   env\Scripts\activate   (Windows)

3. Install required packages
   pip install -r requirements.txt

4. Configure database in settings.py

   For SQLite (default):
   ENGINE: django.db.backends.sqlite3

   For MySQL:
   ENGINE   : django.db.backends.mysql
   DATABASE : ebus_db
   USER     : root
   PASSWORD : your_password

5. Apply migrations
   python manage.py makemigrations
   python manage.py migrate

6. Create superuser
   python manage.py createsuperuser

7. Run server
   python manage.py runserver
   
8. For logging in as admin

	Admin login:

	username=admin
	password=admin

---

## IMPORTANT URLS

Login          : EbusAdmin or EbusDriver or EbusUser /login/
Logout         : EbusAdmin or EbusDriver or EbusUser /logout/
Admin Panel    : EbusAdmin/drivers/  -> it contains which driver login status approved or not
User Dashboard : EbusUser/dashboard/
Driver Panel   : 	EbusDriver/dashboard/

---

## FUTURE ENHANCEMENTS

* Online payment integration
* Live bus tracking
* Seat selection system
* Email and SMS notifications
* REST API integration

---

## DEVELOPER DETAILS

Name : Sweta Mohapatra
Full Stack Web Developer Intern

---

## LICENSE

This project is developed for educational purposes only

