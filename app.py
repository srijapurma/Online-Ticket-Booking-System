from flask import Flask, render_template, request, redirect, session
import mysql.connector
import sqlite3
import qrcode
import os

app = Flask(__name__)
app.secret_key = "secret123"

# 🔥 SWITCH DATABASE
USE_SQLITE = True   # True = SQLite | False = MySQL

# ---------------- DATABASE ----------------
def db():
    if USE_SQLITE:
        return sqlite3.connect("db.sqlite3")
    else:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="Srija@3311",
            database="booktickets"
        )

# 🔥 QUERY HELPER
def execute_query(cur, query, params=()):
    if USE_SQLITE:
        query = query.replace("%s", "?")
    cur.execute(query, params)

# ---------------- INIT DB ----------------
def init():
    con = db()
    cur = con.cursor()

    if USE_SQLITE:
        cur.execute("""
        CREATE TABLE IF NOT EXISTS bookings(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            movie TEXT,
            theatre TEXT,
            show_date TEXT,
            show_time TEXT,
            seats TEXT
        )
        """)
        cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            password TEXT
        )
        """)
    else:
        cur.execute("""
        CREATE TABLE IF NOT EXISTS bookings(
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50),
            movie VARCHAR(100),
            theatre VARCHAR(100),
            show_date VARCHAR(50),
            show_time VARCHAR(50),
            seats TEXT
        )
        """)
        cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50),
            password VARCHAR(50)
        )
        """)

    con.commit()
    con.close()

# ---------------- MOVIES ----------------
movies = [
    {"name":"RRR","img":"/static/images/rrr.jpg","trailer":"https://www.youtube.com/embed/UrN4oyanERU","rating":"9.2","likes":"300K","dislikes":"10K","desc":"Epic action drama set in pre-independence era showcasing two revolutionaries.","languages":["Telugu","Hindi"]},
    {"name":"Pushpa","img":"/static/images/pushpa.jpg","trailer":"https://www.youtube.com/embed/Q1NKMPhP8PY","rating":"8.8","likes":"250K","dislikes":"15K","desc":"A laborer rises in the red sandalwood smuggling syndicate.","languages":["Telugu","Hindi"]},
    {"name":"Bahubali-The Epic","img":"/static/images/bahubali.jpg","trailer":"https://www.youtube.com/embed/dRvmrYh6lZc","rating":"9.0","likes":"400K","dislikes":"20K","desc":"A legendary kingdom story filled with war, betrayal and glory.","languages":["Telugu","Hindi"]},
    {"name":"KGF 2","img":"/static/images/kgf.jpg","trailer":"https://www.youtube.com/embed/bDTUFufX-1s","rating":"8.9","likes":"280K","dislikes":"18K","desc":"Rocky builds his empire in the dangerous gold mines.","languages":["Telugu","Hindi"]},
    {"name":"Salaar","img":"/static/images/salaar.jpg","trailer":"https://www.youtube.com/embed/4GPvYMKtrtI","rating":"8.7","likes":"210K","dislikes":"12K","desc":"Two friends turn enemies in a violent world of power.","languages":["Telugu","Hindi"]},
    {"name":"Spider-Man Brand new day","img":"/static/images/spiderman.jpg","trailer":"https://www.youtube.com/embed/aBlsrtxuwss","rating":"9.1","likes":"500K","dislikes":"8K","desc":"Spider-Man faces multiverse chaos and emotional struggles.","languages":["English"]},
    {"name":"Avengers End Game","img":"/static/images/avengers.jpg","trailer":"https://www.youtube.com/embed/TcMBFSGVi1c","rating":"9.3","likes":"600K","dislikes":"5K","desc":"Avengers unite to undo the destruction caused by Thanos.","languages":["English"]},
    {"name":"Devara","img":"/static/images/devara.jpg","trailer":"https://www.youtube.com/embed/rc61YHl1PFY","rating":"8.8","likes":"350K","dislikes":"9K","desc":"A coastal warrior rises against injustice and betrayal.","languages":["Telugu","Hindi"]},
    {"name":"Hi Nanna","img":"/static/images/hinanna.jpg","trailer":"https://www.youtube.com/embed/Iz97_kxHaSc","rating":"9.0","likes":"270K","dislikes":"6K","desc":"A heartfelt emotional bond between father and daughter.","languages":["Telugu","Hindi"]},
    {"name":"Peddi","img":"/static/images/peddi.jpg","trailer":"https://www.youtube.com/embed/xNxu6aykqOA","rating":"8.5","likes":"200K","dislikes":"12K","desc":"A rural village story with emotions and strong characters.","languages":["Telugu","Hindi"]},
    {"name":"Paradise","img":"/static/images/paradise.jpg","trailer":"https://www.youtube.com/embed/r6w60v8dfYU","rating":"8.7","likes":"220K","dislikes":"10K","desc":"A sci-fi thriller exploring futuristic survival and chaos.","languages":["Telugu","Hindi"]},
    {"name":"Dhurandhar 2","img":"/static/images/dhurandhar.jpg","trailer":"https://www.youtube.com/embed/NHk7scrb_9I","rating":"9.1","likes":"320K","dislikes":"7K","desc":"An intense action thriller with high voltage revenge plot.","languages":["Telugu","Hindi"]}
]


# ---------------- SMART SEAT ----------------
def get_best_seats(count, booked):
    rows = ["G","H","F","I","E"]
    left_block = list(range(1,15))
    right_block = list(range(15,29))

    for r in rows:
        full_row = left_block + right_block
        center = len(full_row)//2

        for offset in range(len(full_row)):
            start = center - offset
            if start < 0:
                continue

            group = full_row[start:start+count]
            if len(group) < count:
                continue

            if group[0] <= 14 and group[-1] >= 15:
                continue

            seats = [f"{r}{c}" for c in group]

            if all(seat not in booked for seat in seats):
                return [(r, c) for c in group]

    return []

# ---------------- AUTH ----------------
@app.route('/login', methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        con = db()
        cur = con.cursor()

        execute_query(cur, "SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
        user = cur.fetchone()

        if user:
            session["user"] = username
            return redirect("/")

    return render_template("login.html")

@app.route('/register', methods=["GET","POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        con = db()
        cur = con.cursor()

        execute_query(cur, "INSERT INTO users(username,password) VALUES(%s,%s)", (username, password))
        con.commit()

        return redirect("/login")

    return render_template("register.html")

@app.route('/logout')
def logout():
    session.pop("user", None)
    return redirect("/login")

# ---------------- HOME ----------------
@app.route('/')
def home():
    if "user" not in session:
        return redirect("/login")
    return render_template("index.html", movies=movies)

# ---------------- MOVIE ----------------
@app.route('/movie/<name>')
def movie_page(name):
    movie = next((m for m in movies if m["name"] == name), None)
    return render_template("movie.html", movie=movie)

@app.route('/select/<name>')
def select_page(name):
    movie = next((m for m in movies if m["name"] == name), None)
    return render_template("select.html", movie=movie)

# ---------------- THEATRE ----------------
@app.route('/theatre/<name>')
def theatre_page(name):
    movie = next((m for m in movies if m["name"] == name), None)

    selected_date = request.args.get("date", "MON 30 MAR")
    lang = request.args.get("lang", "Hindi") 
    lang = request.args.get("lang", "Telugu")   
    format_type = request.args.get("format", "2D")

    theatres = [
         {"name":"AMB Cinemas: Gachibowli","times":["05:30 PM","06:00 PM","06:05 PM","10:10 PM"]},
        {"name":"Prasads Multiplex","times":["06:25 PM","07:10 PM","10:40 PM"]},
        {"name":"PVR Nexus Mall Kukatpally","times":["05:45 PM","06:00 PM","06:15 PM","10:45 PM"]},
        {"name":"Cinepolis DSL Mall","times":["04:30 PM","07:00 PM","09:30 PM"]}, 
        {"name":"Sandhya 70MM","times":["11:00 AM","03:00 PM","07:00 PM"]}, 
        {"name":"Sudharshan Theatre","times":["12:00 PM","04:00 PM","08:00 PM"]},
        {"name":"MJR Cinemas","times":["01:00 PM","05:00 PM","09:00 PM"]}
    ]

    dates = ["MON 30 MAR","TUE 31 MAR","WED 1 APR","THUR 2 APR"]

    return render_template("theatre.html", movie=movie, theatres=theatres,
                           dates=dates, selected_date=selected_date,
                           lang=lang, format=format_type)

# ---------------- SEATS ----------------
@app.route('/seats')
def seats():
    count = int(request.args.get("count", 2))
    movie = request.args.get("movie")
    show_date = request.args.get("date")
    show_time = request.args.get("time")
    theatre = request.args.get("theatre")

    con = db()
    cur = con.cursor()

    execute_query(cur,
        "SELECT seats FROM bookings WHERE movie=%s AND show_date=%s AND show_time=%s",
        (movie, show_date, show_time)
    )

    data = cur.fetchall()

    booked = set()
    for row in data:
        if row[0]:
            for s in row[0].split(","):
                booked.add(s)

    best = get_best_seats(count, booked)

    return render_template("seats.html",
        booked=booked, best=best, count=count,
        movie=movie, show_date=show_date,
        show_time=show_time, theatre=theatre )

# ---------------- BOOK ----------------
@app.route('/book', methods=["POST"])
def book():
    selected = request.form.getlist("seats")
    movie = request.form.get("movie")
    show_date = request.form.get("date")
    show_time = request.form.get("time")
    theatre = request.form.get("theatre")
    username = session.get("user")
    lang = request.form.get("lang") or "Telugu"
    format_type = request.form.get("format") or "2D"

    con = db()
    cur = con.cursor()

    execute_query(cur,
        "INSERT INTO bookings(username, movie, theatre, show_date, show_time, seats) VALUES(%s,%s,%s,%s,%s,%s)",
        (username, movie, theatre, show_date, show_time,  ",".join(selected))
    )

    con.commit()

    qr_data = f"{movie} | {theatre} | {show_time}"
    img = qrcode.make(qr_data)

    if not os.path.exists("static/qr"):
        os.makedirs("static/qr")

    file_path = f"static/qr/{movie}.png"
    img.save(file_path)

    return render_template("success.html",
        seats=selected, movie=movie,
        show_date=show_date, show_time=show_time,
        theatre=theatre, qr=file_path , lang=lang , format=format_type )

# ---------------- RUN ----------------
init()
app.run(debug=True)