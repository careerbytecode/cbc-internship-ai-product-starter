"""Practice business of the AI Product Builder internship (CareerByteCode). Plain Python 3, nothing to install, offline.
Every set (1-20) is a small business that takes orders by chat: customers write things like "2 veg puffs and one cold coffee
please". You build a small AI product for it: it reads a chat message, turns it into an order with a total, replies to the
customer, and the owner sees every order. messages() are real-looking chats with the right answer, so you can test your code."""
import random

SHOPS = ["Anna Bakery", "Kumar Mobiles", "Green Leaf Cafe", "Sri Textiles", "Book Nook", "Fresh Mart", "Spark Electricals",
         "Glow Salon", "Fit Zone", "Paws Pet Store", "Toy Planet", "Sweet Spot", "Print Hub", "Cycle World", "Herbal Care",
         "Pizza Corner", "Shoe Box", "Craft Studio", "Tech Fix", "Flower Bay"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]
ITEMS = [  # (name, price in rupees); 6 per shop, every name has its own words
    [("veg puff", 25), ("plum cake", 180), ("cold coffee", 60), ("butter bun", 30), ("choco muffin", 55), ("milk bread", 45)],
    [("phone cover", 199), ("screen guard", 149), ("fast charger", 499), ("usb cable", 129), ("earphones", 349), ("power bank", 899)],
    [("masala tea", 20), ("filter coffee", 30), ("veg sandwich", 70), ("lemon juice", 40), ("idli plate", 50), ("onion samosa", 15)],
    [("cotton saree", 899), ("silk dupatta", 499), ("kurta set", 699), ("cotton towel", 149), ("bed sheet", 549), ("hand kerchief", 39)],
    [("story book", 199), ("drawing book", 79), ("gel pen", 15), ("note book", 49), ("colour pencils", 99), ("book cover", 10)],
    [("tomato kilo", 40), ("onion kilo", 35), ("banana dozen", 60), ("milk packet", 30), ("egg tray", 180), ("rice bag", 650)],
    [("led bulb", 99), ("tube light", 249), ("extension board", 399), ("wall switch", 49), ("ceiling fan", 1899), ("night lamp", 149)],
    [("hair cut", 199), ("hair spa", 699), ("face cleanup", 499), ("beard trim", 99), ("head massage", 299), ("nail paint", 149)],
    [("day pass", 150), ("protein shake", 120), ("yoga mat", 499), ("gym towel", 199), ("water bottle", 149), ("skipping rope", 179)],
    [("dog food", 450), ("cat food", 380), ("pet shampoo", 260), ("chew toy", 120), ("pet collar", 199), ("bird seed", 90)],
    [("toy car", 299), ("puzzle box", 249), ("teddy bear", 399), ("building blocks", 599), ("water gun", 149), ("kite set", 99)],
    [("gulab jamun", 15), ("kaju katli", 45), ("rasgulla", 20), ("mysore pak", 25), ("jalebi plate", 40), ("milk peda", 18)],
    [("colour print", 10), ("black print", 2), ("spiral binding", 40), ("photo print", 15), ("visiting cards", 299), ("lamination", 25)],
    [("bike pump", 299), ("cycle bell", 49), ("tube patch", 30), ("brake cable", 89), ("cycle lock", 249), ("seat cover", 199)],
    [("aloe gel", 120), ("neem soap", 45), ("herbal oil", 180), ("tulsi drops", 99), ("amla juice", 150), ("face pack", 130)],
    [("veg pizza", 199), ("cheese pizza", 249), ("garlic bread", 99), ("pasta bowl", 179), ("choco lava", 89), ("cold drink", 40)],
    [("running shoes", 1499), ("school shoes", 799), ("flip flops", 199), ("shoe polish", 60), ("sports socks", 99), ("leather belt", 349)],
    [("clay kit", 299), ("paint brush", 49), ("canvas board", 149), ("glitter pack", 59), ("craft paper", 39), ("glue stick", 25)],
    [("screen repair", 1999), ("battery change", 999), ("phone cleaning", 149), ("software update", 299), ("back glass", 799), ("charging port", 499)],
    [("rose bunch", 199), ("lily bunch", 299), ("flower garland", 149), ("money plant", 129), ("bouquet box", 599), ("orchid pot", 449)]]
NUMS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "a": 1, "an": 1}
KINDS = ["order", "hours", "price", "complaint"]
DELIVERY = 40   # rupees, only for orders below the free-delivery amount


def shop(s):
    s = max(1, min(20, int(s))); r = random.Random(4400 + s)
    return {"set": s, "biz": SHOPS[s - 1], "city": CITIES[s - 1], "kind": "small business that takes orders by chat",
            "items": ITEMS[s - 1], "free_from": r.choice([300, 500, 700, 1000]), "hours": r.choice(["9 AM to 9 PM", "10 AM to 8 PM", "8 AM to 10 PM"])}


def menu(s):
    return dict(shop(s)["items"])


def _order_text(r, lines):
    parts = []
    for name, q in lines:
        qt = str(q) if r.random() < 0.5 else [k for k, v in NUMS.items() if v == q and len(k) > 2][0]
        if q == 1 and r.random() < 0.3:
            qt = "a"
        parts.append(f"{qt} {name}" + ("s" if q > 1 and not name.endswith("s") and r.random() < 0.5 else ""))
    body = ", ".join(parts[:-1]) + (" and " if len(parts) > 1 else "") + parts[-1]
    return r.choice(["Hi, I want {}", "Please send {}", "{} please", "Can I get {}?", "Order: {}", "hello, need {} today", "{} for pickup at 6"]).format(body)


def message(s, k):
    """Chat message number k for set s: (text, kind, answer). answer for an order = {item: qty}, else None."""
    A = shop(s); r = random.Random(s * 100043 + k); kind = KINDS[0] if r.random() < 0.6 else r.choice(KINDS[1:])
    if kind == "order":
        names = r.sample([n for n, _ in A["items"]], r.choice([1, 1, 2, 2, 3]))
        lines = [(n, r.randint(1, 6)) for n in names]
        return _order_text(r, lines), kind, dict(lines)
    item = r.choice(A["items"])[0]
    text = {"hours": r.choice(["What time do you open?", "Are you open on Sunday?", "till what time is the shop open"]),
            "price": r.choice([f"How much is the {item}?", f"price of {item}?", f"what is the rate for {item}"]),
            "complaint": r.choice(["My last order came late and cold", "Wrong item delivered yesterday", "The bill was wrong last time"])}[kind]
    return text, kind, None


def messages(s, part="train"):
    """train = messages 0-39, test = 40-59, new = 60-99."""
    ks = {"train": range(0, 40), "test": range(40, 60), "new": range(60, 100)}[part]
    return [message(s, k) for k in ks]


def visits(s):
    """Two weeks of the shop's order page: (day, button text, visited, ordered) for the A/B test of two button texts."""
    r = random.Random(8800 + s); rate = {"Order now": 0.08, "Get it in 30 minutes": 0.08 + r.choice([0.03, 0.04, 0.05])}
    return [(d, b, 200, sum(r.random() < rate[b] for _ in range(200))) for d in range(14) for b in rate]
