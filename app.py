from flask import Flask,render_template,request,redirect
import pymysql
app = Flask(__name__)

con = pymysql.connect(
    host="localhost",
    password="root",
    user="root",
    database='newdb',
    cursorclass=pymysql.cursors.DictCursor
)

cursor = con.cursor()

@app.route('/adddata',methods=['GET','POST'])
def adddata():
    if request.method == 'POST':
        email = request.form['email']
        username = request.form['username']
        mob = request.form['mob']
        query = "insert into data(email,username,mobile)values(%s,%s,%s)"
        cursor.execute(query,(email,username,mob,))
        con.commit()
        return redirect("/")

    return render_template("adddata.html")

@app.route("/")
def index():
    query = "select * from data"
    cursor.execute(query)
    result = cursor.fetchall()
    return render_template("index.html",result = result)

@app.route("/updatedata/<int:id>")
def updatedata(id):
    query = "select * from data where student_id = %s"
    cursor.execute(query,(id,))
    result = cursor.fetchone()
    con.commit()
    return render_template("updateform.html",result = result)

@app.route('/edit/<int:id>',methods=['GET','POST'])
def edit(id):
    if request.method == 'POST':
        email = request.form['email']
        username = request.form['username']
        mob = request.form['mob']
        query = "update data set email=%s,username=%s,mobile=%s where student_id = %s"
        cursor.execute(query,(email,username,mob,id))
        con.commit()
        return redirect("/")

@app.route("/deletedata/<int:id>")
def deletedata(id):
    query = "delete from data where student_id = %s"
    cursor.execute(query,(id,))
    con.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)