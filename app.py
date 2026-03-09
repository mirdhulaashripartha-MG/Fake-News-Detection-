from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        news = request.form.get("news")

        if len(news.split()) < 10:
            result = "❌ Fake News"
        else:
            result = "✅ Real News"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)


