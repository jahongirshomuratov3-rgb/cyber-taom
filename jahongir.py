from flask import Flask, render_template_string

app = Flask(__name__)

# Bu yerda saytning ko'rinishi (HTML/CSS) joylashgan
html_kodi = """
<!DOCTYPE html>
<html>
<head>
    <title>Jahongirning Sayti</title>
    <style>
        body { background: #2c3e50; color: white; font-family: sans-serif; text-align: center; padding-top: 100px; }
        .box { border: 2px solid #3498db; display: inline-block; padding: 40px; border-radius: 15px; }
        h1 { color: #3498db; }
    </style>
</head>
<body>
    <div class="box">
        <h1>Sayt muvaffaqiyatli ishga tushdi!</h1>
        <p>Jahongir, bu sizning Python-da yaratilgan birinchi saytingiz.</p>
        <p>Endi papka ichidan fayl qidirmang, brauzerga qarang!</p>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(html_kodi)

if __name__ == '__main__':
    # Saytni ishga tushirish
    app.run(debug=True)