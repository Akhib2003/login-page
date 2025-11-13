from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# DATABASE CONNECTION
mydb = mysql.connector.connect(
    host="localhost",
    user="root", 
    password="root",
    database="flaskdb"
)
cursor = mydb.cursor()

# HOME PAGE
@app.route('/')
def register_page():
    return render_template("register.html")

# REGISTER USER
@app.route('/register', methods=['POST'])
def register():
    # get form data
    fname = request.form['firstname']
    lname = request.form['lastname']
    email = request.form['email']
    uname = request.form['username']
    pwd = request.form['password']
    cpwd = request.form['cpassword']

    # check password and confirm
    if pwd != cpwd:
        return "❌ Password & Confirm password didn't match !!"

    query = "INSERT INTO users(firstname, lastname, email, username, password) VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(query, (fname, lname, email, uname, pwd))
    mydb.commit()

    return "✅ Registration Successful! <br><a href='/login'>Go to Login</a>"

# LOGIN PAGE
@app.route('/login')
def login_page():
    return render_template("login.html")

# LOGIN VALIDATION
@app.route('/logincheck', methods=['POST'])
def logincheck():
    uname = request.form['username']
    pwd = request.form['password']

    query = "SELECT firstname, lastname, email, username FROM users WHERE username=%s AND password=%s"
    cursor.execute(query, (uname, pwd))
    user = cursor.fetchone()

    if user:
        return render_template("profile.html", user=user)
    else:
        return "❌ Invalid username or password"

if __name__ == '__main__':
    app.run(debug=True)
