from flask import Flask, render_template, request
from agents.router_agent import process_query
import warnings

warnings.filterwarnings("ignore")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    city = ""
    query = ""
    if request.method == "POST":

        city = request.form["city"]
        query = request.form["query"]

        result = process_query(city, query)

    return render_template(
    "index.html",
    result=result,
    city=city,
    query=query
)

if __name__ == "__main__":
    app.run(debug=False)