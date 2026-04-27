from flask import Flask, render_template, redirect, request
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt


data = pd.read_csv('Apple_data.csv')
new_data = data.drop_duplicates()

print(new_data)

x = new_data['Product']
y = new_data['Year5_kWh']

plt.figure(figsize=(10,6))
plt.plot(x, y)
plt.title('Electricity Usage Trend Over 5 Years')
plt.xlabel('Product')
plt.ylabel('Year5_kWh')
plt.legend()
plt.show()

x2 = new_data['Product']
y2 = new_data['Year5_kWh']

plt.figure(figsize=(10,6))
plt.plot(x, y)
plt.title('kWh vs CO2')
plt.xlabel('Year1_CO2e')
plt.ylabel('Year1_kWh')
plt.legend()
plt.show()


con = mysql.connector.connect(
    host='localhost',   
    user='root',
    password='123456abc',
    database='Apple'
)


app = Flask(__name__)

@app.route("/")
def register():
    return render_template("register.html")

@app.route('/add', methods=['POST'])
def add():
    cursor = con.cursor()
    
   
    login_username = request.form.get('username')
    login_password = request.form.get('password')
    
    cursor.execute("SELECT * FROM users WHERE username=%s AND pass=%s", (login_username, login_password))
    user = cursor.fetchone()

    if user:
        print("Login successful!")
    else:
        print("Invalid username or password.")

    cursor.close()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)