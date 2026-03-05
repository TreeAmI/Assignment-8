from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# --- 1. Database Configuration ---
# Sets up the file path for the SQLite database file
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the SQLAlchemy object
db = SQLAlchemy(app)

# --- 2. Define the Employee Model ---
# This class defines the structure of the SQL table
class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)

    def __repr__(self):
        return f'<Employee {self.name}>'

# Create the database file and tables if they don't exist
with app.app_context():
    db.create_all()

# --- 3. Routes ---

# Route to display the HTML form
@app.route('/')
def index():
    return render_template('index.html')

# Route to handle form submission (The CRUD Create function)
@app.route('/submit', methods=['POST'])
def handle_submission():
    # STEP A: Collect the form data from the POST request
    # 'name' and 'email' must match the 'name' attribute in your HTML <input> tags
    name_input = request.form.get('name')
    email_input = request.form.get('email')

    # STEP B: Use an if statement to verify required fields are filled
    # This ensures no empty rows are saved to the database
    if not name_input or not email_input:
        return "Error: All fields are required!", 400

    # STEP C: Create a new instance of the Employee model
    new_employee = Employee(name=name_input, email=email_input)

    # STEP D: Save the data into the database
    try:
        db.session.add(new_employee)   # Stage the record
        db.session.commit()            # Save the record permanently
        return redirect(url_for('index')) # Redirect back to the form page
    except Exception as e:
        return f"There was an error saving to the database: {e}"

if __name__ == '__main__':
    app.run(debug=True)