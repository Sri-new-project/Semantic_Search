from flask import Flask
from flask import render_template
from flask import request

from search_engine import (
    SemanticSearchEngine
)

app = Flask(__name__)

search_engine = SemanticSearchEngine()

@app.route("/", methods=["GET", "POST"])

def home():

    results = []

    query = ""

    if request.method == "POST":

        query = request.form["query"]

        if query.strip():

            results = (
                search_engine.search(query)
            )

    return render_template(
        "index.html",
        results=results,
        query=query
    )

if __name__ == "__main__":

    app.run(debug=True)