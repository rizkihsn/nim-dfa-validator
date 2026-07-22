from flask import Flask, render_template, request

from dfa.validator import NIMValidator

app = Flask(__name__)

validator = NIMValidator()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/validate", methods=["POST"])
def validate():

    nim = request.form.get("nim", "").strip()

    result = validator.validate(nim)

    return render_template(
        "result.html",
        nim=nim,
        result=result
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("error.html"), 404


if __name__ == "__main__":
    app.run(debug=True)