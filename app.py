from flask import Flask, render_template, request

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "Mobile", "price": 25000},
    {"id": 3, "name": "Keyboard", "price": 1500},
    {"id": 4, "name": "Mouse", "price": 800},
    {"id": 5, "name": "Headphone", "price": 2000}
]

@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        search_term = request.form["product"].lower()

        for product in products:

            if product["name"].lower() == search_term:
                result = product
                break

        if result is None:
            result = "NOT_FOUND"

    return render_template(
    "index.html",
    result=result,
    search_term=search_term if request.method == "POST" else ""
)

if __name__ == "__main__":
    app.run(debug=True)