from flask import Flask, render_template, request
from googletrans import Translator

app = Flask(__name__)

translator = Translator()

languages = {
    "en": "English",
    "te": "Telugu",
    "hi": "Hindi",
    "ta": "Tamil",
    "kn": "Kannada",
    "ml": "Malayalam",
    "fr": "French",
    "de": "German",
    "es": "Spanish",
    "ja": "Japanese"
}

@app.route("/", methods=["GET", "POST"])
def home():

    translated_text = ""

    if request.method == "POST":

        text = request.form.get("text")
        source = request.form.get("source")
        target = request.form.get("target")

        if text:
            result = translator.translate(
                text,
                src=source,
                dest=target
            )

            translated_text = result.text

    return render_template(
        "index.html",
        languages=languages,
        translated_text=translated_text
    )

if __name__ == "__main__":
    app.run(debug=True)