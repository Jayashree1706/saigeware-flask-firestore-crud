# Saigeware Flask + Firestore CRUD API

A RESTful API built with **Python Flask** and **Firebase Firestore** supporting complete CRUD operations on a Customer collection.

## Technology Stack
- Python
- Flask
- Firebase Firestore

## Project Structure

# saigeware-flask-firestore-crud
This project is a Flask-based web application developed in Python and integrated with Firebase Firestore for real-time cloud data management. It provides secure API services, efficient data storage, and seamless communication between the application and database, ensuring scalability, reliability, and ease of use.

## Setup Instructions

1. Clone the repository:
   git clone https://github.com/Jayashree1706/saigeware-flask-firestore-crud.git

2. Navigate to the project folder:
   cd saigeware-flask-firestore-crud

3. Install dependencies:
   pip install -r requirements.txt

4. Run the application:
   python app.py

   ## Firestore Configuration

1. Create a Firebase project in Firebase Console.
2. Enable Firestore Database.
3. Generate a Service Account Key.
4. Download the JSON credentials file.
5. Place the credentials file in the project directory.
6. Update firebase_config.py with the correct Firebase credentials.

## API Endpoints

### Create Customer
POST /customers

### Get All Customers
GET /customers

### Get Customer by ID
GET /customers/<id>

### Update Customer
PUT /customers/<id>

### Delete Customer
DELETE /customers/<id>