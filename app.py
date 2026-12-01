from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>DevOps Store</title>
        <style>
            body{
                font-family:Arial;
                margin:0;
                background:#f5f5f5;
            }

            .navbar{
                background:#131921;
                color:white;
                padding:20px;
                text-align:center;
            }

            .products{
                display:flex;
                justify-content:center;
                gap:20px;
                padding:40px;
                flex-wrap:wrap;
            }

            .card{
                background:white;
                width:250px;
                padding:20px;
                border-radius:10px;
                box-shadow:0px 4px 10px rgba(0,0,0,0.2);
                text-align:center;
            }

            img{
                width:100%;
                border-radius:10px;
            }

            .price{
                color:green;
                font-size:22px;
                font-weight:bold;
            }

            button{
                background:#ff9900;
                border:none;
                padding:10px 20px;
                border-radius:5px;
                cursor:pointer;
            }

            button:hover{
                background:#e68a00;
            }
        </style>
    </head>
    <body>

        <div class="navbar">
            <h1>🛒 DevOps Shopping Store</h1>
            <p>Hosted on EKS using Jenkins + Helm + NGINX Ingress</p>
        </div>

        <div class="products">

            <div class="card">
                <h2>Laptop</h2>
                <p>Gaming Laptop</p>
                <p class="price">$999</p>
                <button>Add To Cart</button>
            </div>

            <div class="card">
                <h2>Mobile</h2>
                <p>Latest Smartphone</p>
                <p class="price">$699</p>
                <button>Add To Cart</button>
            </div>

            <div class="card">
                <h2>Headphones</h2>
                <p>Wireless Headphones</p>
                <p class="price">$149</p>
                <button>Add To Cart</button>
            </div>

            <div class="card">
                <h2>Smart Watch</h2>
                <p>Fitness Smart Watch</p>
                <p class="price">$199</p>
                <button>Add To Cart</button>
            </div>

        </div>

    </body>
    </html>
    """

# Multiply API
@app.route("/multiply/<int:a>/<int:b>")
def multiply(a, b):
    return {"result": a * b}, 200

# Health Check
@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)