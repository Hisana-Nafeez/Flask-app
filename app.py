from flask import Flask
from flask import jsonify
from flask import render_template, url_for, request

app = Flask(__name__, template_folder ='.')

@app.route("/home")
def home(): 
  return "Hi Nafeez , welcome to Flask"

@app.route("/learnflask")
def learn(): 
  return "This is your flask! Use it and enjoy building it"

@app.route("/user/<name>")
def user(name): 
  return " Hi " + name + " This is your flask! Use it and enjoy building it"

@app.route("/status")
def status(): 
  return { "user": "admin",
  "status_message" : "active" }

@app.route("/jsonifystatus")
def jsonifystatus(): 
  status = ["admin", "active", "on"]
  return jsonify(status)

@app.route("/a")
def firstpage(): 
  return render_template("template.html", title_name = "Flask Projects")

@app.route("/login", methods = ['GET', 'POST'])
def login():
  if request.method == 'POST':
    user = request.form.get('FirstName')
    return f'Hello, {user}, welcome !!!'

  return render_template("login.html")      
app.run()


