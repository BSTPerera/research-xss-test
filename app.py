from flask import Flask, render_template, request

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "Premium Wireless Headphones", "price": 299.99, "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500"},
    {"id": 2, "name": "Mechanical Keyboard", "price": 159.50, "image": "https://images.unsplash.com/photo-1511467687858-23d96c32e4ae?w=500"},
    {"id": 3, "name": "4K Designer Monitor", "price": 599.00, "image": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500"},
    {"id": 4, "name": "Ergonomic Desk Chair", "price": 349.00, "image": "https://images.unsplash.com/photo-1592078615290-033ee584e267?w=500"},
]

@app.route('/')
def home():
    query = request.args.get('q', '')
    
    # Filter products if query exists
    if query:
        # VULNERABILITY: In a real-world templating engine like Jinja2, auto-escaping is usually on.
        # However, developers often disable it for "rich text" search results or use 'safe' filter incorrectly.
        # To simulate a REAL WORLD vulnerability, we will pass the query to the template
        # and explicitly treat it as "safe" in the template to mimic a developer mistake
        # allowing HTML injection (XSS).
        pass
        
    return render_template('home.html', products=PRODUCTS, query=query)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
