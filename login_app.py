from flask import Flask, request

app = Flask(__name__)

USERNAME = "admin"
PASSWORD = "1234"

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == USERNAME and password == PASSWORD:
            message = "Login Successful"
        else:
            message = "Invalid Credentials"
    else:
        message = ""

    return f"""
    <html>
    <body>
        <h2>Login Form</h2>
        <form method="POST">
            Username: <input type="text" name="username" id="username"><br><br>
            Password: <input type="password" name="password" id="password"><br><br>
            <button type="submit" id="loginBtn">Login</button>
        </form>
        <p id="message">{message}</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
