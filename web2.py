from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)

# halaman utama
@app.route('/')
def home():
    return render_template('login.html')

# halaman sukses
@app.route('/success/<name>')
def success(name):
    return f"Welcome {name}"

# proses login
@app.route('/login', methods=['POST'])
def login():
    user = request.form['nm']
    return redirect(url_for('success', name=user))

if __name__ == '__main__':
    app.run(debug=True)
