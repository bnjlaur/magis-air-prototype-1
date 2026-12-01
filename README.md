Magis Air — Airline Management & Flight Booking Prototype

Course: CSCI 41 — Information Management
Group: Group 7 (YardStickers)
Tech Stack: Python, Django, PostgreSQL, HTML/CSS

1. Create the Database
   Open your SQL software (pgAdmin, DBeaver, or psql) and run:
   CREATE DATABASE magis_air;

2. Run the SQL Scripts
   First, run setup_database.sql (located in the database folder) to create the tables and constraints.
   Next, run insert_data.sql (located in the database folder) to populate the initial data.

3. Set Up Virtual Environment and Install Requirements
   Open the command prompt in the project root directory (where manage.py is located) and run:
      python -m venv myenv
      .\myenv\Scripts\activate
      pip install -r requirements.txt
   
   (On macOS/Linux, use: python -m venv myenv and source myenv/bin/activate)

4. Set Up the .env File
   Create a .env file in the root directory (alongside manage.py) and place the following inside:
      SECRET_KEY=_____
      DB_NAME=magis_air
      DB_USER=(Replace DB_PASSWORD with your own local PostgreSQL password.)
      DB_PASSWORD=(Replace DB_PASSWORD with your own local PostgreSQL password.)
      DB_HOST=localhost
      DB_PORT=5432
      
   To acquire a SECRET_KEY, run this command in the command prompt and paste the generated key into SECRET_KEY=:
      python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

5. Create a Superuser (For Staff-Restricted Functions)
   To use the functions of the prototype that require login, create a superuser through the command prompt:
      python manage.py createsuperuser
      
6. Run the Server and Test
   Start the Django development server:
   python manage.py runserver