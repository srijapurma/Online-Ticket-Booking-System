The Online Movie Ticket Booking System is a web-based application designed to simplify and enhance the process of booking movie tickets. It allows users to browse movies, select theatres, choose seats, and confirm bookings seamlessly through an interactive interface.
What makes this project unique is its smart seat recommendation feature, which suggests the best available seats to users based on viewing experience, ensuring optimal comfort and visibility every time they book tickets.
Key Features:
  Movie Listing-Displays a variety of movies with posters and details for user selection.
  Theatre Selection=Users can choose their preferred theatre and show timings.
  Smart Seat Selection-Interactive seat layout, Real-time seat availability, Automatic suggestion of best seats for optimal viewing experience
  User Authentication-User registration and login system, Secure access to booking features
  Booking Confirmation=Displays booking success page, Generates ticket details after confirmation
  Responsive UI-Clean and user-friendly interface using HTML, CSS, and JavaScript.

Unique Feature: Smart Seat Recommendation
Unlike traditional booking systems, this application intelligently recommends seats based on:
  Central viewing position
  Distance from screen
  Availability of adjacent seats
This ensures users always get the best cinematic experience without manually searching for seats.

Technologies Used
Frontend:
 HTML
 CSS
 JavaScript

Backend:
 Python (Flask Framework)

Database:
 SQLite (db.sqlite3)

Other Components:
 QR code generation for tickets
 Static assets (images, styles, scripts)

Booktickets/
│── app.py                # Main Flask application
│── db.sqlite3           # Database file
│
├── templates/           # HTML templates
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── movie.html
│   ├── theatre.html
│   ├── seats.html
│   ├── select.html
│   ├── success.html
│
├── static/
│   ├── style.css        # Styling
│   ├── script.js        # Client-side logic
│   ├── images/          # Movie posters
│   ├── qr/              # Generated QR tickets

How It Works:
 User registers or logs into the system
 Selects a movie from the homepage
 Chooses a theatre and show timing
 System displays seat layout
 Best seats are automatically suggested
 User confirms booking 
 Ticket is generated with confirmation details

Objectives:
 To provide a seamless and user-friendly ticket booking experience
 To reduce user effort in selecting seats
 To enhance satisfaction through intelligent recommendations
 To simulate a real-world booking system using web technologies

Future Enhancements:
 Online payment integration
 Mobile app version
 AI-based personalized recommendations
 Real-time booking updates for multiple users
 Admin dashboard for theatre management

Conclusion:
 This project demonstrates how modern web technologies can be used to build an efficient and user-friendly booking system. The addition of the smart seat recommendation feature sets it apart from traditional systems, making it more intelligent and user-centric.

