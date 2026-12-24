
# SARH - Request Management Portal

A bilingual request management web application built with Python, Flask, and SQLite.

## Features

- Submit requests through a web form.
- Store submissions in an SQLite database.
- View submitted requests in an admin dashboard.
- Support Arabic and English interfaces with RTL and LTR layouts.
- Responsive user interface.
- Validate user input before saving requests.
- Display requests from newest to oldest.
- Provide sample data for testing.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- unittest

## Design Decisions

- **Python:** Used for its simplicity and suitability for backend development.
- **Flask:** Selected because it is lightweight and provides the functionality required without unnecessary complexity.
- **SQLite:** Selected because the application is small and does not require a separate database server.
- **unittest:** Used for automated validation tests without requiring an additional testing framework.

A larger framework such as Django or an external database server would introduce additional complexity that is not necessary for this project's scope.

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

Open the application:

http://127.0.0.1:5000

Admin dashboard:

http://127.0.0.1:5000/admin

## Sample Data

To populate an empty database with sample requests, run:

```bash
python seed.py
```

The script adds three sample requests only if the database is empty. It does not duplicate sample data when requests already exist.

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

The database table is initialized automatically when the application starts. The database file is created locally and is excluded from version control.

## Limitations and Future Improvements

- The admin dashboard does not currently include authentication.
- The application is intended as a small assessment project, not a production deployment.
- Future improvements could include admin authentication, pagination, and more advanced request management.

## Project Structure

```text
Sarh-Technical-Assessment/
|
|-- static/
|   |-- fonts/
|   |-- style.css
|
|-- templates/
|   |-- admin.html
|   |-- form.html
|
|-- tests/
|   |-- test_validation.py
|
|-- app.py
|-- database.py
|-- seed.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## Work Reflection

- The project was completed over several work sessions.
- I implemented the request form and database integration.
- I worked on supporting both Arabic and English interfaces.
- I focused on input validation and preventing invalid submissions.
- I tested the application using automated unit tests.
- I also verified the installation and execution process using a clean Git clone.
- One challenge was ensuring the application worked correctly in a fresh environment.
- This project helped me improve my understanding of Flask, SQLite, and application testing.
## Deliberately Omitted

- **Admin authentication:** Login functionality was intentionally excluded because the assessment specifies that no login is required. The application is a local demo, not a production system.
- **Request filtering:** A filter by request type was not added to keep the application focused on the core requirements. Validation unit tests were prioritized as the optional extra.