from flask import Flask, session, render_template_string

app = Flask(__name__)
app.secret_key = 'secret'

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title></title>
    <style>
        body {
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            background: #1a1a1a;
        }
        .click-button {
            padding: 60px 120px;
            font-size: 48px;
            border: none;
            border-radius: 20px;
            cursor: pointer;
            transition: all 0.3s;
            color: white;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <button class="click-button" onclick="clickButton()" id="btn">Click!</button>
    <script>
        async function clickButton() {
            const response = await fetch('/click', {method: 'POST'});
            const data = await response.json();
            document.getElementById('btn').textContent = data.text;
            document.getElementById('btn').style.background = data.color;
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    if 'clicks' not in session:
        session['clicks'] = 0
    return render_template_string(HTML)

@app.route('/click', methods=['POST'])
def click():
    session['clicks'] = session.get('clicks', 0) + 1
    clicks = session['clicks']
    
    if clicks < 100:
        return {'text': f'Click! ({clicks})', 'color': '#e74c3c'}
    elif clicks < 200:
        return {'text': f'Iron ({clicks})', 'color': '#95a5a6'}
    elif clicks < 300:
        return {'text': f'Copper ({clicks})', 'color': '#d35400'}
    elif clicks < 400:
        return {'text': f'Bronze ({clicks})', 'color': '#e67e22'}
    elif clicks < 500:
        return {'text': f'Silver ({clicks})', 'color': '#bdc3c7'}
    elif clicks < 600:
        return {'text': f'Gold ({clicks})', 'color': '#f1c40f'}
    elif clicks < 700:
        return {'text': f'Platinum ({clicks})', 'color': '#ecf0f1'}
    elif clicks < 800:
        return {'text': f'Diamond ({clicks})', 'color': '#3498db'}
    elif clicks < 900:
        return {'text': f'Mithril ({clicks})', 'color': '#9b59b6'}
    elif clicks < 1000:
        return {'text': f'Legend ({clicks})', 'color': '#2ecc71'}
    elif clicks < 1100:
        return {'text': f'God ({clicks})', 'color': '#7dcfff'}
    else: 
        return {'text': f'Multiverse ({clicks})', 'color': "#000000"}
    

if __name__ == '__main__':
    app.run(debug=True)