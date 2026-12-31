from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>GSG Movie Tickets</title>
        <style>
            body {
                background: #101827;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 30px;
            }
            .box {
                background: #1f2937;
                padding: 25px;
                margin: 20px auto;
                max-width: 400px;
                border-radius: 12px;
            }
            input, select, button {
                padding: 12px;
                margin: 10px;
                width: 85%;
                border-radius: 5px;
            }
            button {
                background: #e50914;
                color: white;
                border: none;
                cursor: pointer;
            }
            h1 { color: #ffcc00; }
        </style>
    </head>

    <body>
        <h1>GSG MOVIE TICKETS</h1>
        <h3>Book Your Favourite Movie Online!</h3>

        <div class="box">
            <form action="/book" method="POST">

                <h2>Select Your Movie</h2>

                <select name="movie" required>
                    <option value="Pushpa 2">Pushpa 2 - Rs.180</option>
                    <option value="RRR">RRR - Rs.200</option>
                    <option value="Devara">Devara - Rs.160</option>
                    <option value="Kalki 2898 AD">Kalki 2898 AD - Rs.220</option>
                </select>

                <input type="text" name="customer"
                       placeholder="Enter Your Name" required>

                <input type="number" name="tickets"
                       placeholder="Number of Tickets"
                       min="1" max="10" required>

                <select name="time">
                    <option>10:00 AM</option>
                    <option>2:00 PM</option>
                    <option>6:00 PM</option>
                    <option>9:00 PM</option>
                </select>

                <button type="submit">BOOK TICKETS</button>

            </form>
        </div>
    </body>
    </html>
    """


@app.route("/book", methods=["POST"])
def book():

    movie = request.form["movie"]
    customer = request.form["customer"]
    tickets = int(request.form["tickets"])
    time = request.form["time"]

    prices = {
        "Pushpa 2": 180,
        "RRR": 200,
        "Devara": 160,
        "Kalki 2898 AD": 220
    }

    total = prices[movie] * tickets

    return f"""
    <html>
    <body style="background:#101827;color:white;
                 text-align:center;font-family:Arial;padding:50px">

        <h1 style="color:#22c55e">Booking Successful!</h1>

        <h2>Welcome, {customer}!</h2>

        <h3>Movie: {movie}</h3>
        <h3>Tickets: {tickets}</h3>
        <h3>Showtime: {time}</h3>

        <h2>Total Amount: Rs.{total}</h2>

        <a href="/" style="color:yellow">Book Another Movie</a>

    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
