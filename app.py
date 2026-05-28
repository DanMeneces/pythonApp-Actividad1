from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Batman - Proyecto Venganza</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Special+Elite&family=Oswald:wght@400;700&display=swap');

        body {
            background-color: #0b0b0b;
            color: #d1d1d1;
            font-family: 'Oswald', sans-serif;
            text-align: center;
            padding: 50px 20px;
            background-image: linear-gradient(rgba(0, 0, 0, 0.85), rgba(0, 0, 0, 0.85)), url('https://www.transparenttextures.com/patterns/dark-matter.png');
        }
        .container {
            max-width: 600px;
            margin: auto;
            background: #141414;
            padding: 40px 30px;
            border-radius: 4px;
            border: 1px solid #e60000;
            box-shadow: 0px 0px 20px rgba(230, 0, 0, 0.25);
        }
        h1 {
            color: #e60000;
            font-size: 2.2rem;
            text-transform: uppercase;
            letter-spacing: 4px;
            margin-bottom: 5px;
        }
        .subtitle {
            color: #555;
            font-size: 0.9rem;
            letter-spacing: 2px;
            margin-top: 0;
            text-transform: uppercase;
        }
        .quote {
            font-family: 'Special Elite', monospace;
            font-size: 1.1rem;
            color: #b0b0b0;
            margin: 30px 0;
            line-height: 1.6;
        }
        .status-box {
            background-color: #1a0000;
            border: 1px dashed #e60000;
            padding: 15px;
            margin: 25px 0;
        }
        .bat-button {
            background-color: #e60000;
            color: #fff;
            border: none;
            padding: 12px 28px;
            font-size: 14px;
            font-weight: bold;
            letter-spacing: 2px;
            cursor: pointer;
            border-radius: 2px;
            margin-top: 15px;
            text-decoration: none;
            display: inline-block;
            transition: all 0.3s ease;
        }
        .bat-button:hover {
            background-color: #b30000;
            box-shadow: 0px 0px 15px rgba(230, 0, 0, 0.6);
        }
    </style>
</head>
<body>

    <div class="container">
        <h1>La BATICUEBA DE DAN</h1>
        <p class="subtitle">Venganza // Año Dos</p>
        
        <p class="quote">"Cuando esa luz ilumina el cielo, no es solo una llamada, es una advertencia."</p>
        <p class="quote">"Soy la venganza, Soy la noche, Soy Batman."</p>

        <hr style="border-color: #333;">
        
        <div class="status-box">
            <h3 style="margin: 0; letter-spacing: 1px;">
                ESTADO DE GOTHAM: <span style="color: #ff3333; font-weight: bold;">CORRUPCIÓN ABSOLUTA</span>
            </h3>
        </div>
        
        <p style="font-size: 0.95rem; color: #888;">El Acertijo ha dejado un nuevo mensaje. Las mentiras van a salir a la luz.</p>
        
        <a href="https://www.youtube.com/watch?v=rrmUk2YUm14" target="_blank" class="bat-button">🚨 CONTACTAR A ALFRED</a>
    </div>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True)