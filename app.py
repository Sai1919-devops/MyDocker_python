
from flask import Flask, request
from html import escape

app = Flask(__name__)

movies = {
    "Pushpa 2": 180,
    "RRR": 200,
    "Devara": 160,
    "Kalki 2898 AD": 220
}

foods = {
    "Hyderabadi Biryani": 220,
    "Masala Dosa": 80,
    "Idli Sambar": 50,
    "Andhra Meals": 150,
    "Punugulu": 60,
    "Mirchi Bajji": 50,
    "Chicken Fried Rice": 160,
    "Paneer Biryani": 180
}

STYLE = """
<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #0b1120;
    color: #fff;
    font-family: Arial, sans-serif;
}

header {
    text-align: center;
    padding: 35px 15px;
    background: linear-gradient(120deg, #172554, #581c87);
}

header h1 {
    font-size: 36px;
    margin: 5px;
    color: #facc15;
}

header p {
    color: #ddd;
}

nav {
    background: #111827;
    padding: 16px;
    text-align: center;
    position: sticky;
    top: 0;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 0 18px;
    font-weight: bold;
}

nav a:hover {
    color: #facc15;
}

.container {
    max-width: 1050px;
    margin: 35px auto;
    padding: 15px;
}

.section-title {
    text-align: center;
    color: #facc15;
    font-size: 27px;
    margin-bottom: 25px;
}

.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 22px;
}

.card {
    background: #1e293b;
    border-radius: 15px;
    padding: 25px;
    border: 1px solid #334155;
    box-shadow: 0 8px 25px #0005;
}

.card h3 {
    color: #facc15;
    margin-top: 0;
}

.food-icon {
    font-size: 42px;
    margin-bottom: 10px;
}

.price {
    color: #4ade80;
    font-size: 20px;
    font-weight: bold;
}

input, select {
    width: 100%;
    padding: 13px;
    margin: 9px 0 15px;
    border: 1px solid #475569;
    border-radius: 7px;
    background: #0f172a;
    color: white;
}

label {
    color: #cbd5e1;
    font-size: 14px;
}

button {
    width: 100%;
    padding: 14px;
    border: none;
    border-radius: 8px;
    background: #e11d48;
    color: white;
    font-weight: bold;
    cursor: pointer;
    font-size: 15px;
}

button:hover {
    background: #be123c;
}

.food-button {
    background: #16a34a;
}

.food-button:hover {
    background: #15803d;
}

.result {
    max-width: 500px;
    margin: 70px auto;
    padding: 35px;
    background: #1e293b;
    border-radius: 15px;
    text-align: center;
}

.result h1 {
    color: #4ade80;
}

.result a {
    color: #facc15;
}

footer {
    text-align: center;
    background: #111827;
    padding: 25px;
    color: #94a3b8;
    margin-top: 50px;
}

@media(max-width: 600px) {
    header h1 { font-size: 27px; }
    nav a { margin: 0 8px; font-size: 13px; }
}
</style>
"""

def page(content):
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>GSG Entertainment & Foods</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        {STYLE}
    </head>
    <body>
        <header>
            <h1>GSG ENTERTAINMENT & FOODS</h1>
            <p>Book Movies | Order Local Foods | Enjoy More!</p>
        </header>

        <nav>
            <a href="/">Home</a>
            <a href="/#movies">Movies</a>
            <a href="/#foods">Local Foods</a>
        </nav>

        {content}

        <footer>
            © 2027 GSG Entertainment & Foods | Made with ❤️
        </footer>
    </body>
    </html>
    """


@app.route("/")
def home():

    movie_options = "".join(
        f'<option value="{name}">{name} - ₹{price}</option>'
        for name, price in movies.items()
    )

    food_cards = ""

    icons = {
        "Hyderabadi Biryani": "🍛",
        "Masala Dosa": "🥞",
        "Idli Sambar": "🥘",
        "Andhra Meals": "🍱",
        "Punugulu": "🧆",
        "Mirchi Bajji": "🌶️",
        "Chicken Fried Rice": "🍚",
        "Paneer Biryani": "🍲"
    }

    for name, price in foods.items():
        food_cards += f"""
        <div class="card">
            <div class="food-icon">{icons[name]}</div>
            <h3>{name}</h3>
            <p class="price">₹{price}</p>

            <form action="/order" method="POST">
                <input type="hidden" name="food" value="{name}">

                <label>Your Name</label>
                <input type="text" name="customer"
                       placeholder="Enter your name" required>

                <label>Quantity</label>
                <input type="number" name="quantity"
                       min="1" max="20" value="1" required>

                <button class="food-button" type="submit">
                    ORDER NOW
                </button>
            </form>
        </div>
        """

    content = f"""
    <div class="container" id="movies">

        <h2 class="section-title">🎬 Book Your Movie Tickets</h2>

        <div class="cards">
            <div class="card">
                <h3>Movie Ticket Booking</h3>

                <form action="/book" method="POST">

                    <label>Select Movie</label>
                    <select name="movie" required>
                        {movie_options}
                    </select>

                    <label>Your Name</label>
                    <input type="text" name="customer"
                           placeholder="Enter your name" required>

                    <label>Number of Tickets</label>
                    <input type="number" name="tickets"
                           min="1" max="10" value="1" required>

                    <label>Showtime</label>
                    <select name="time">
                        <option>10:00 AM</option>
                        <option>2:00 PM</option>
                        <option>6:00 PM</option>
                        <option>9:00 PM</option>
                    </select>

                    <button type="submit">BOOK TICKETS</button>
                </form>
            </div>
        </div>

        <h2 class="section-title" id="foods">
            🍽️ Local Foods Ordering
        </h2>

        <div class="cards">
            {food_cards}
        </div>
    </div>
    """

    return page(content)


@app.route("/book", methods=["POST"])
def book():

    movie = request.form.get("movie", "")
    customer = escape(request.form.get("customer", "").strip())
    time = escape(request.form.get("time", ""))

    try:
        tickets = int(request.form.get("tickets", 0))
    except ValueError:
        return "Invalid ticket quantity", 400

    if movie not in movies or not customer or not 1 <= tickets <= 10:
        return "Invalid booking details", 400

    total = movies[movie] * tickets

    content = f"""
    <div class="result">
        <h1>Booking Successful! 🎉</h1>
        <h2>Welcome, {customer}!</h2>
        <p>Movie: {escape(movie)}</p>
        <p>Tickets: {tickets}</p>
        <p>Showtime: {time}</p>
        <h2>Total Amount: ₹{total}</h2>
        <a href="/">← Back to Home</a>
    </div>
    """

    return page(content)


@app.route("/order", methods=["POST"])
def order():

    food = request.form.get("food", "")
    customer = escape(request.form.get("customer", "").strip())

    try:
        quantity = int(request.form.get("quantity", 0))
    except ValueError:
        return "Invalid quantity", 400

    if food not in foods or not customer or not 1 <= quantity <= 20:
        return "Invalid order details", 400

    total = foods[food] * quantity

    content = f"""
    <div class="result">
        <h1>Order Placed Successfully! 🎉</h1>
        <h2>Thank you, {customer}!</h2>
        <p>Food Item: {escape(food)}</p>
        <p>Quantity: {quantity}</p>
        <h2>Total Amount: ₹{total}</h2>
        <p>Your food order has been received.</p>
        <a href="/">← Order More / Back to Home</a>
    </div>
    """

    return page(content)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
