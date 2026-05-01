from flask import Flask, redirect, url_for, render_template, session, request

app = Flask(__name__)

@app.route("/")
def home():
  return "<h1>Home Page</h1>"

@app.route("/home/<name>")
def user(name):
  return f"<h1>Hallo {name}</h1>"

@app.route("/admin")
def admin():
  return redirect(url_for("user", name="Admin"))

@app.route("/page")
def page():
  return render_template("some.html")


if __name__ == "__main__":
  app.run(debug=True)