from flask import Flask, render_template, request

app = Flask(__name__)

menu = {
    "PasteSteak": 550,
    "PasteBalls": 400,
    "PasteGang": 350
}

@app.route('/')
def index():
    return render_template('index.html', menu=menu)

@app.route('/ordering')
def ordering():
    return render_template('ordering.html', menu=menu)

@app.route('/order', methods=['POST'])
def order():
    ordered_items = request.form.getlist('items')
    total = sum(menu[item] for item in ordered_items)
    
    result = "Order Summary:\n"
    for item in ordered_items:
        result += f"{item}: ₱{menu[item]}\n"
    result += f"\nTotal Amount: ₱{total}"
    
    return f"<pre>{result}</pre><a href='/ordering'>Back</a>"

if __name__ == '__main__':
    app.run(debug=True)

