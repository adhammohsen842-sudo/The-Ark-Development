# The Ark Development Conference Website

A beautiful conference ticket management system for "The Ark Development" conference with nationality-based pricing.

## Features

✅ **User Registration & Login**
- Full name, username, email, and password
- Nationality selection (Egyptian or Non-Egyptian)
- Password hashing for security

✅ **Nationality-Based Pricing**
- Egyptian: 1150 EGP
- Non-Egyptian: $25 USD

✅ **Conference Ticket Purchase**
- Unique ticket numbers generated for each purchase
- Ticket history tracking
- Price automatically adjusted based on nationality

✅ **Beautiful UI**
- Pyramid design on homepage
- Egyptian city skyline with buildings on dashboard
- Responsive design for all devices
- Modern animations and transitions

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Navigate to the project directory:**
   ```
   cd d:\company\ark-development
   ```

2. **Create a virtual environment (optional but recommended):**
   ```
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```
   python app.py
   ```

5. **Access the website:**
   Open your web browser and go to: `http://localhost:5000`

## Default Credentials (for testing)

The database will be created automatically on first run.

## Project Structure

```
ark-development/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/             # HTML templates
│   ├── layout.html       # Base template with navigation
│   ├── index.html        # Homepage with pyramids
│   ├── register.html     # Registration form
│   ├── login.html        # Login form
│   ├── dashboard.html    # User dashboard with Egyptian buildings
│   └── buy_ticket.html   # Ticket purchase page
└── static/
    └── css/
        └── style.css     # All styling and designs
```

## Usage

1. **Homepage** - View pricing and navigate to register/login
2. **Register** - Create a new account with nationality selection
3. **Login** - Access your dashboard with your credentials
4. **Dashboard** - See your profile and purchased tickets
5. **Buy Ticket** - Purchase conference tickets

## Price Calculation

When purchasing a ticket:
- The system automatically detects your nationality
- Egyptian users are charged 1150 EGP
- Non-Egyptian users are charged $25 USD
- A unique ticket number is generated for each purchase

## Database

The application uses SQLite with the following tables:
- **Users**: Stores user accounts with nationality information
- **Tickets**: Stores purchased tickets with pricing and dates

Database file: `ark_development.db` (created automatically)

## Features Included

- ✅ User Authentication (Login/Register)
- ✅ Nationality Field
- ✅ Pyramid Homepage Design
- ✅ Egyptian City Dashboard
- ✅ Ticket Purchasing System
- ✅ Dynamic Pricing
- ✅ Unique Ticket Numbers
- ✅ Flash Messages (Success/Error)
- ✅ Responsive Design
- ✅ Session Management

## Security Notes

- Passwords are hashed using Werkzeug security
- Sessions are managed with Flask-Login
- Database credentials are handled securely
- **Important**: Change the SECRET_KEY in app.py for production use!

## Chrome Testing

To test locally:
1. Run `python app.py`
2. Open browser to `http://localhost:5000`
3. Register with test credentials
4. Purchase a ticket
5. View your dashboard

## Support

For any issues or questions, modify the app.py file as needed for your requirements.

---

**Built with Flask, SQLAlchemy, and HTML/CSS**
