
from flask import Flask, request
from html import escape

app = Flask(__name__)

# ---------------- MOVIES ----------------

movies = {
    "Mysaa": 200,
    "VISA: Vintara Saradaga": 180,
    "Veera Manikanta": 150,
    "Premaku Namaskaram": 160,
    "Dear Astronaut": 180,
    "Kshanam Oka Maranam": 170,
    "Jumanji: Open World": 250,
    "King": 220,
    "Dune: Part Three": 250,
    "Avengers: Doomsday": 280,
    "RRR": 200,
    "Pushpa 2": 220,
    "Kalki 2898 AD": 220,
    "Devara": 180
}

movie_languages = {
    "Mysaa": "Telugu / Hindi / Tamil",
    "VISA: Vintara Saradaga": "Telugu",
    "Veera Manikanta": "Telugu",
    "Premaku Namaskaram": "Telugu",
    "Dear Astronaut": "Telugu",
    "Kshanam Oka Maranam": "Telugu",
    "Jumanji: Open World": "English / Hindi / Telugu",
    "King": "Hindi / Tamil / Telugu",
    "Dune: Part Three": "English / Hindi",
    "Avengers: Doomsday": "English / Hindi",
    "RRR": "Telugu / Hindi",
    "Pushpa 2": "Telugu / Hindi",
    "Kalki 2898 AD": "Telugu / Hindi",
    "Devara": "Telugu / Hindi"
}

# ---------------- THEATRES & LOCATIONS ----------------

theatres = {
    "Hyderabad": [
        "PVR Inorbit Mall",
        "AMB Cinemas",
        "Prasads Multiplex",
        "Asian Cinemas",
        "Cinepolis"
    ],
    "Vijayawada": [
        "PVR Ripples Mall",
        "INOX LEPL",
        "Raj Yuvraj Theatre"
    ],
    "Visakhapatnam": [
        "INOX CMR Central",
        "Varun Inox",
        "Sangam Theatre"
    ],
    "Bengaluru": [
        "PVR Orion Mall",
        "INOX Garuda Mall",
        "Cinepolis Forum"
    ]
}

# ---------------- FOOD MENU ----------------

foods = {
    "Hyderabadi Biryani": 220,
    "Chicken Dum Biryani": 250,
    "Mutton Biryani": 320,
    "Chicken 65": 180,
    "Chicken Fried Rice": 160,
    "Paneer Biryani": 180,
    "Veg Fried Rice": 120,
    "Masala Dosa": 80,
    "Plain Dosa": 60,
    "Idli Sambar": 50,
    "Poori": 70,
    "Andhra Meals": 150,
    "Curd Rice": 80,
    "Punugulu": 60,
    "Mirchi Bajji": 50,
    "Pesarattu": 90,
    "Gongura Chicken": 240,
    "Chapati Curry": 100,
    "Veg Meals": 120,
    "Double Ka Meetha": 90,
    "Qubani Ka Meetha": 110,
    "Irani Chai": 30
}

food_icons = {
    "Hyderabadi Biryani": "🍛",
    "Chicken Dum Biryani": "🍗",
    "Mutton Biryani": "🍖",
    "Chicken 65": "🍗",
    "Chicken Fried Rice": "🍚",
    "Paneer Biryani": "🍲",
    "Veg Fried Rice": "🥗",
    "Masala Dosa": "🥞",
    "Plain Dosa": "🥞",
    "Idli Sambar": "🥘",
    "Poori": "🫓",
    "Andhra Meals": "🍱",
    "Curd Rice": "🍚",
    "Punugulu": "🧆",
    "Mirchi Bajji": "🌶️",
    "Pesarattu": "🥞",
    "Gongura Chicken": "🍗",
    "Chapati Curry": "🫓",
    "Veg Meals": "🥗",
    "Double Ka Meetha": "🍮",
    "Qubani Ka Meetha": "🍑",
    "Irani Chai": "☕"
}

# ---------------- PLACES TO VISIT ----------------

places = [
    {
        "name": "Charminar",
        "city": "Hyderabad",
        "category": "Historical",
        "icon": "🕌",
        "description": "Explore Hyderabad's famous historical monument and nearby markets.",
        "budget": "₹200 - ₹500"
    },
    {
        "name": "Golconda Fort",
        "city": "Hyderabad",
        "category": "Historical",
        "icon": "🏰",
        "description": "Discover the historic fort, architecture and beautiful city views.",
        "budget": "₹300 - ₹700"
    },
    {
        "name": "Ramoji Film City",
        "city": "Hyderabad",
        "category": "Entertainment",
        "icon": "🎬",
        "description": "Enjoy film sets, entertainment shows and family attractions.",
        "budget": "₹1,000 - ₹2,500"
    },
    {
        "name": "Hussain Sagar",
        "city": "Hyderabad",
        "category": "Lake",
        "icon": "🌊",
        "description": "Enjoy the lake views and boating near the Buddha statue.",
        "budget": "₹200 - ₹600"
    },
    {
        "name": "Araku Valley",
        "city": "Visakhapatnam",
        "category": "Hill Station",
        "icon": "⛰️",
        "description": "Explore green valleys, coffee plantations and scenic viewpoints.",
        "budget": "₹2,000 - ₹4,000"
    },
    {
        "name": "RK Beach",
        "city": "Visakhapatnam",
        "category": "Beach",
        "icon": "🏖️",
        "description": "Relax at the beach and enjoy beautiful coastal views.",
        "budget": "₹200 - ₹500"
    },
    {
        "name": "Borra Caves",
        "city": "Visakhapatnam",
        "category": "Nature",
        "icon": "🪨",
        "description": "Explore impressive limestone caves in the Eastern Ghats.",
        "budget": "₹500 - ₹1,000"
    },
    {
        "name": "Kanaka Durga Temple",
        "city": "Vijayawada",
        "category": "Temple",
        "icon": "🙏",
        "description": "Visit the famous temple overlooking the Krishna River.",
        "budget": "₹200 - ₹500"
    },
    {
        "name": "Bhavani Island",
        "city": "Vijayawada",
        "category": "Adventure",
        "icon": "🏝️",
        "description": "Enjoy boating, greenery and recreational activities.",
        "budget": "₹500 - ₹1,000"
    },
    {
        "name": "Tirumala",
        "city": "Tirupati",
        "category": "Temple",
        "icon": "🙏",
        "description": "Visit the famous Sri Venkateswara Swamy Temple.",
        "budget": "₹500 - ₹2,000"
    },
    {
        "name": "Goa Beaches",
        "city": "Goa",
        "category": "Beach",
        "icon": "🏖️",
        "description": "Experience beaches, water activities and coastal attractions.",
        "budget": "₹2,000 - ₹5,000"
    },
    {
        "name": "Munnar",
        "city": "Kerala",
        "category": "Hill Station",
        "icon": "🌄",
        "description": "Enjoy tea gardens, mountains and beautiful nature.",
        "budget": "₹2,000 - ₹5,000"
    },
    {
        "name": "Mysore Palace",
        "city": "Mysuru",
        "category": "Historical",
        "icon": "🏛️",
        "description": "Explore the royal palace and its beautiful architecture.",
        "budget": "₹300 - ₹800"
    },
    {
        "name": "Nandi Hills",
        "city": "Bengaluru",
        "category": "Hill Station",
        "icon": "🌄",
        "description": "Enjoy sunrise views and a peaceful hilltop experience.",
        "budget": "₹300 - ₹800"
    }
]

# ---------------- DESIGN ----------------

STYLE = """
<style>
* {
    box-sizing: border-box;
    scroll-behavior: smooth;
}

body {
    margin: 0;
    background: #0b1120;
    color: white;
    font-family: Arial, sans-serif;
}

header {
    text-align: center;
    padding: 48px 15px;
    background: linear-gradient(120deg, #172554, #581c87, #9d174d);
}

header h1 {
    font-size: 36px;
    margin: 5px;
    color: #facc15;
}

header p {
    color: #e2e8f0;
}

nav {
    background: #111827;
    padding: 17px 10px;
    text-align: center;
    position: sticky;
    top: 0;
    z-index: 10;
    border-bottom: 1px solid #334155;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 0 13px;
    font-weight: bold;
    font-size: 14px;
}

nav a:hover {
    color: #facc15;
}

.container {
    max-width: 1150px;
    margin: 35px auto;
    padding: 15px;
}

.hero {
    background: linear-gradient(120deg, #1e3a8a, #6b21a8);
    padding: 35px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 40px;
}

.hero h2 {
    font-size: 30px;
    color: #facc15;
}

.hero p {
    color: #e2e8f0;
}

.section-title {
    text-align: center;
    color: #facc15;
    font-size: 28px;
    margin: 45px 0 25px;
}

.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 22px;
}

.card {
    background: #1e293b;
    border-radius: 15px;
    padding: 23px;
    border: 1px solid #334155;
    box-shadow: 0 8px 25px #0005;
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-5px);
    border-color: #facc15;
}

.card h3 {
    color: #facc15;
    margin-top: 10px;
}

.icon {
    font-size: 43px;
}

.price {
    color: #4ade80;
    font-size: 21px;
    font-weight: bold;
}

.tag {
    display: inline-block;
    background: #334155;
    padding: 6px 10px;
    border-radius: 20px;
    color: #cbd5e1;
    font-size: 12px;
    margin: 5px 0;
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

.place-button {
    background: #2563eb;
}

.place-button:hover {
    background: #1d4ed8;
}

.result {
    max-width: 550px;
    margin: 70px auto;
    padding: 35px;
    background: #1e293b;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #475569;
}

.result h1 {
    color: #4ade80;
}

.result a {
    color: #facc15;
}

.result p {
    color: #cbd5e1;
    line-height: 1.7;
}

footer {
    text-align: center;
    background: #111827;
    padding: 25px;
    color: #94a3b8;
    margin-top: 50px;
}

@media(max-width: 650px) {
    header h1 {
        font-size: 25px;
    }

    nav a {
        display: inline-block;
        margin: 7px;
        font-size: 12px;
    }

    .hero h2 {
        font-size: 23px;
    }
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
            <p>Movies | Local Foods | Travel | Explore Places</p>
        </header>

        <nav>
            <a href="/">Home</a>
            <a href="/#movies">Movies</a>
            <a href="/#foods">Foods</a>
            <a href="/#places">Places</a>
        </nav>

        {content}

        <footer>
            © 2027 GSG Entertainment & Foods |
            Made with ❤️
        </footer>

    </body>
    </html>
    """


# ---------------- HOME PAGE ----------------

@app.route("/")
def home():

    # Movie cards

    movie_cards = ""

    for name, price in movies.items():

        movie_cards += f"""
        <div class="card">
            <div class="icon">🎬</div>

            <h3>{escape(name)}</h3>

            <span class="tag">
                {escape(movie_languages[name])}
            </span>

            <p class="price">₹{price} / ticket</p>

            <form action="/book" method="POST">

                <input type="hidden"
                       name="movie"
                       value="{escape(name, quote=True)}">

                <label>Your Name</label>
                <input type="text"
                       name="customer"
                       placeholder="Enter your name"
                       maxlength="60"
                       required>

                <label>Select City</label>
                <select name="city" required>
                    {''.join(
                        f'<option value="{escape(city, quote=True)}">{escape(city)}</option>'
                        for city in theatres
                    )}
                </select>

                <label>Select Theatre</label>
                <select name="theatre" required>
                    {''.join(
                        f'<option value="{escape(theatre, quote=True)}">{escape(theatre)}</option>'
                        for city in theatres
                        for theatre in theatres[city]
                    )}
                </select>

                <label>Number of Tickets</label>
                <input type="number"
                       name="tickets"
                       min="1"
                       max="10"
                       value="1"
                       required>

                <label>Showtime</label>
                <select name="time" required>
                    <option>10:00 AM</option>
                    <option>1:00 PM</option>
                    <option>4:00 PM</option>
                    <option>7:00 PM</option>
                    <option>10:00 PM</option>
                </select>

                <button type="submit">BOOK TICKETS</button>

            </form>
        </div>
        """

    # Food cards

    food_cards = ""

    for name, price in foods.items():

        food_cards += f"""
        <div class="card">

            <div class="icon">{food_icons[name]}</div>

            <h3>{escape(name)}</h3>

            <p class="price">₹{price}</p>

            <form action="/order" method="POST">

                <input type="hidden"
                       name="food"
                       value="{escape(name, quote=True)}">

                <label>Your Name</label>
                <input type="text"
                       name="customer"
                       placeholder="Enter your name"
                       maxlength="60"
                       required>

                <label>Delivery Location</label>
                <select name="location" required>
                    <option value="Hyderabad">Hyderabad</option>
                    <option value="Vijayawada">Vijayawada</option>
                    <option value="Visakhapatnam">Visakhapatnam</option>
                    <option value="Bengaluru">Bengaluru</option>
                </select>

                <label>Quantity</label>
                <input type="number"
                       name="quantity"
                       min="1"
                       max="20"
                       value="1"
                       required>

                <label>Delivery Address</label>
                <input type="text"
                       name="address"
                       placeholder="Enter your address"
                       maxlength="200"
                       required>

                <button class="food-button" type="submit">
                    ORDER NOW
                </button>

            </form>

        </div>
        """

    # Places cards

    place_cards = ""

    for place in places:

        place_cards += f"""
        <div class="card">

            <div class="icon">{place['icon']}</div>

            <h3>{escape(place['name'])}</h3>

            <span class="tag">
                {escape(place['category'])}
            </span>

            <p>📍 {escape(place['city'])}</p>

            <p>{escape(place['description'])}</p>

            <p class="price">
                {escape(place['budget'])}
            </p>

            <form action="/explore" method="POST">

                <input type="hidden"
                       name="place"
                       value="{escape(place['name'], quote=True)}">

                <button class="place-button" type="submit">
                    EXPLORE PLACE
                </button>

            </form>

        </div>
        """

    content = f"""

    <div class="container">

        <div class="hero">

            <h2>Welcome to GSG! 🎉</h2>

            <p>
                Your one-stop destination for movie bookings,
                delicious local foods and amazing travel places.
            </p>

            <p>
                Enjoy Entertainment. Taste Local Food.
                Explore the World.
            </p>

        </div>

        <h2 class="section-title" id="movies">
            🎬 Latest Movies & Ticket Booking
        </h2>

        <div class="cards">
            {movie_cards}
        </div>

        <h2 class="section-title" id="foods">
            🍽️ Order Your Favourite Local Foods
        </h2>

        <div class="cards">
            {food_cards}
        </div>

        <h2 class="section-title" id="places">
            🌍 Explore Tourist Places
        </h2>

        <div class="cards">
            {place_cards}
        </div>

    </div>
    """

    return page(content)


# ---------------- MOVIE BOOKING ----------------

@app.route("/book", methods=["POST"])
def book():

    movie = request.form.get("movie", "")
    customer = request.form.get("customer", "").strip()
    city = request.form.get("city", "")
    theatre = request.form.get("theatre", "")
    time = request.form.get("time", "")

    try:
        tickets = int(request.form.get("tickets", 0))
    except ValueError:
        return "Invalid ticket quantity", 400

    valid_times = [
        "10:00 AM",
        "1:00 PM",
        "4:00 PM",
        "7:00 PM",
        "10:00 PM"
    ]

    if (
        movie not in movies
        or not customer
        or len(customer) > 60
        or city not in theatres
        or theatre not in theatres.get(city, [])
        or time not in valid_times
        or not 1 <= tickets <= 10
    ):
        return "Invalid booking details", 400

    total = movies[movie] * tickets

    content = f"""
    <div class="result">

        <h1>Booking Successful! 🎉</h1>

        <h2>Welcome, {escape(customer)}!</h2>

        <p>Movie: {escape(movie)}</p>
        <p>City: {escape(city)}</p>
        <p>Theatre: {escape(theatre)}</p>
        <p>Tickets: {tickets}</p>
        <p>Showtime: {escape(time)}</p>

        <h2 class="price">Total: ₹{total}</h2>

        <p>Enjoy your movie! 🍿</p>

        <a href="/">← Back to Home</a>

    </div>
    """

    return page(content)


# ---------------- FOOD ORDER ----------------

@app.route("/order", methods=["POST"])
def order():

    food = request.form.get("food", "")
    customer = request.form.get("customer", "").strip()
    location = request.form.get("location", "")
    address = request.form.get("address", "").strip()

    try:
        quantity = int(request.form.get("quantity", 0))
    except ValueError:
        return "Invalid quantity", 400

    valid_locations = [
        "Hyderabad",
        "Vijayawada",
        "Visakhapatnam",
        "Bengaluru"
    ]

    if (
        food not in foods
        or not customer
        or len(customer) > 60
        or location not in valid_locations
        or not address
        or len(address) > 200
        or not 1 <= quantity <= 20
    ):
        return "Invalid order details", 400

    total = foods[food] * quantity

    content = f"""
    <div class="result">

        <h1>Order Placed Successfully! 🎉</h1>

        <h2>Thank you, {escape(customer)}!</h2>

        <p>Food Item: {escape(food)}</p>
        <p>Quantity: {quantity}</p>
        <p>Delivery City: {escape(location)}</p>
        <p>Delivery Address: {escape(address)}</p>

        <h2 class="price">Total: ₹{total}</h2>

        <p>Your food order has been received.</p>

        <a href="/">← Order More</a>

    </div>
    """

    return page(content)


# ---------------- EXPLORE PLACES ----------------

@app.route("/explore", methods=["POST"])
def explore():

    place_name = request.form.get("place", "")

    selected_place = next(
        (p for p in places if p["name"] == place_name),
        None
    )

    if not selected_place:
        return "Place not found", 404

    map_query = (
        selected_place["name"] + ", " +
        selected_place["city"]
    )

    content = f"""
    <div class="result">

        <div class="icon">{selected_place['icon']}</div>

        <h1>{escape(selected_place['name'])}</h1>

        <h3>{escape(selected_place['category'])}</h3>

        <p>📍 Location: {escape(selected_place['city'])}</p>

        <p>{escape(selected_place['description'])}</p>

        <h2 class="price">
            Estimated Budget: {escape(selected_place['budget'])}
        </h2>

        <p>Plan your next trip and enjoy exploring!</p>

        <a href="https://www.google.com/maps/search/?api=1&query={escape(map_query, quote=True)}"
           target="_blank">
            📍 View on Google Maps
        </a>

        <br><br>

        <a href="/">← Back to Home</a>

    </div>
    """

    return page(content)


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
