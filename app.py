from flask import Flask, render_template, request

app = Flask(__name__)

products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 50000,
        "keywords": ["laptop", "notebook", "computer"]
    },
    {
        "id": 2,
        "name": "Mobile",
        "price": 25000,
        "keywords": ["mobile", "phone", "mobile phone", "smartphone", "iphone"]
    },
    {
        "id": 3,
        "name": "Keyboard",
        "price": 1500,
        "keywords": ["keyboard"]
    },
    {
        "id": 4,
        "name": "Mouse",
        "price": 800,
        "keywords": ["mouse"]
    },
    {
        "id": 5,
        "name": "Headphone",
        "price": 2000,
        "keywords": ["headphone", "headphones", "earphones", "headset"]
    }
]

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    search_term = ""

    if request.method == "POST":
        search_term = request.form["product"].lower()
        for product in products:
            if any(search_term in keyword for keyword in product["keywords"]):
                result = product
                break
        if result is None:
            result = "NOT_FOUND"

    return render_template(
        "index.html",
        result=result,
        products=products,
        search_term=search_term
    )

if __name__ == "__main__":
    app.run()