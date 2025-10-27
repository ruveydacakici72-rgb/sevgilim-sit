from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string('''
        <html>
        <head>
            <title>Clash Royale Temalı Site</title>
            <style>
                body { 
                    background-color: #ffcccb; 
                    text-align: center; 
                    font-family: Arial; 
                    margin-top: 100px;
                }
                button {
                    padding: 15px 30px;
                    background-color: #ff4081;
                    border: none;
                    border-radius: 15px;
                    color: white;
                    font-size: 18px;
                    cursor: pointer;
                    transition: transform 0.2s;
                }
                button:hover {
                    transform: scale(1.1);
                }
            </style>
        </head>
        <body>
            <h1>💘 Clash Royale Aşk Sitesi 💘</h1>
            <button onclick="showLove()">Tıkla</button>
            <p id="msg" style="font-size:20px;margin-top:20px;"></p>
            <script>
                function showLove() {
                    document.getElementById("msg").innerHTML = "Kocama aşığım 💞";
                }
            </script>
        </body>
        </html>
    ''')

if __name__ == '__main__':
    app.run()
