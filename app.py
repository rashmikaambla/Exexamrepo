from flask import Flask,request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def checkoddeven():
    if request.method == "POST":
        number = request.form["no"]
        num = int(number)
        if num % 2 ==0:
            return "<h2>Even Number</h2>"
        else:
            return "<h2>Odd Number</h2>"

    return """
    <h2> Check Odd Even</h2>
    <form method="post">
    Enter Number : <input type="text" name="no"/>
    <br><br>
    <input type="submit" value="Check"/>
    </form>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)

    