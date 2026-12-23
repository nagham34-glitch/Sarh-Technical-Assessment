# SARH – Request Management Portal

A bilingual request management web application built with Python, Flask, and SQLite.

## Features

- Submit requests through a web form.
- Store submissions in an SQLite database.
- View submitted requests in an admin dashboard.
- Support Arabic and English interfaces.
- Responsive user interface.
- Validate user input before saving requests.
- Display requests from newest to oldest.

## Technologies Used

- Python
- Flask 3.1.3
- SQLite
- HTML
- CSS
- unittest

## Requirements

- Python 3.10 or later
- pip

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/nagham34-glitch/Sarh-Technical-Assessment.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Sarh-Technical-Assessment
   ```

3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate the virtual environment.

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Run the Application

Start the Flask application:

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000

Admin dashboard:

http://127.0.0.1:5000/admin

## Run Tests

Run the automated validation tests:

```bash
python -m unittest discover -s tests -v
```

## Input Validation

The application validates:

- Required name, email, request type, and message.
- Name length (maximum 100 characters).
- Email format.
- Allowed request types.
- Message length (maximum 2000 characters).

Invalid submissions are rejected and are not saved to the database.

## Database

The application uses SQLite.

The database table is initialized automatically when the application starts.

## Project Structure
```text
Sarh-Technical-Assessment/
│
├── static/
│   ├── fonts/
│   └── style.css
│
├── templates/
│   ├── admin.html
│   └── form.html
│
├── tests/
│   └── test_validation.py
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore
```