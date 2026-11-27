
from flask import Flask, request, render_template_string

app = Flask(__name__)

def unitPriceCalc(unit):
    if unit <= 100:
        return unit * 5
    elif unit <= 200:
        return 500 + ((unit - 100) * 7)
    else:
        return 1200 + ((unit - 200) * 10)


@app.route("/", methods=["GET", "POST"])
def home():
    amount = None
    unit = ""
    error = None

    if request.method == "POST":
        try:
            unit = request.form.get("units", "").strip()

            if not unit or int(unit) < 0:
                raise ValueError

            unit = int(unit)
            amount = unitPriceCalc(unit)

        except ValueError:
            error = "Please enter a valid number of units."

    return render_template_string("""
    <html>
    <head>
        <title>EB Calculator</title>
    </head>
    <body style="text-align:center; font-family:Arial; padding:50px;">
        <h1>⚡ EB Calculator</h1>

        <form method="POST">
            <input type="number" name="units"
                   placeholder="Enter units"
                   min="0" required
                   value="{{ unit if unit != '' else '' }}">

            <button type="submit">Calculate</button>
        </form>

        {% if amount is not none %}
            <h2>EB Amount: ₹{{ amount }}</h2>
            <p>Units consumed: {{ unit }}</p>
        {% endif %}

        {% if error %}
            <h3 style="color:red">{{ error }}</h3>
        {% endif %}
    </body>
    </html>
    """, amount=amount, unit=unit, error=error)
