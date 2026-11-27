
from flask import Flask, request, render_template_string

app = Flask(__name__)

def unitPriceCalc(unit):
    if unit <= 100:
        return unit * 5
    elif unit <= 200:
        return (100 * 5) + ((unit - 100) * 7)
    else:
        return (100 * 5) + (100 * 7) + ((unit - 200) * 10)

@app.route("/", methods=["GET", "POST"])
def home():
    amount = None

    if request.method == "POST":
        unit = int(request.form["units"])
        amount = unitPriceCalc(unit)

    return render_template_string("""
    <h1>⚡ EB Calculator</h1>
    <form method="POST">
        <input type="number" name="units"
               min="0" placeholder="Enter units" required>
        <button type="submit">Calculate</button>
    </form>
    {% if amount is not none %}
        <h2>EB Amount: ₹{{ amount }}</h2>
    {% endif %}
    """)

