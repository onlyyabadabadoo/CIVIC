from flask import Flask, render_template

app = Flask(__name__)


@app.route('/',)
def landing_page():
    return render_template("landingPage.html")


@app.route('/mainPage', methods = ['GET', 'POST'])
def main_page():
    return render_template("mainPage.html")



if __name__ == "__main__":
    app.run(debug=True)