
#crochet/ — python crochet logic
#static/css/ — website styling
#static/js/ — js data connection between website & python
#templates/ — HTML pages
#app.py — Flask server

from flask import Flask, render_template, request, jsonify

# circle py generator!
from crochet.circle_pattern_generator import plate_charger

#uk to us & vice vera
from crochet.translator import translate_pattern

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generation")
def generation():
    return render_template("generation.html")

@app.route("/translation")
def translation():
    return render_template("translation.html")

#@app.route("/video")
#def translation():
    #return render_template("video.html")


# route that receives inputs from generation html
@app.route("/generate-pattern", methods=["POST"])
def generate_pattern():

    # receive the starting stitches & rounds from js
    data = request.get_json()

    try:
        stitches = int(data.get("stitches"))
        rounds = int(data.get("rounds"))

        result = plate_charger(stitches, rounds) #runs program w user inputs

        # sends the generated pattern back to the webpage
        return jsonify({
            "success": True,
            "pattern": result["pattern"],
            "stitch_sequence": result["stitch_sequence"]
        })

    except (ValueError, TypeError):
        # returns an error for invalid vals
        return jsonify({
            "success": False,
            "error": "Please enter at least 3 starting stitches and 1 round."
        }), 400


# route that receives crochet patterns from translation html
@app.route("/translate-pattern", methods=["POST"])
def translate_crochet_pattern():

    # receive the pattern and terminology selections from js
    data = request.get_json()

    try:
        pattern = data.get("pattern", "")
        source_system = data.get("source_system", "")
        target_system = data.get("target_system", "")

        # checks that user entered a pattern
        if not isinstance(pattern, str) or not pattern.strip():
            return jsonify({
                "success": False,
                "error": "Please enter a crochet pattern!"
            }), 400

        # runs the python translator
        result = translate_pattern(
            pattern,
            source_system,
            target_system
        )

        # sends the translated pattern back to webpage
        return jsonify({
            "success": True,
            "translated_pattern": result
        })

    except (ValueError, TypeError, AttributeError) as error:

        # returns error if translation fails
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

# runs
if __name__ == "__main__":
    app.run(debug=True)
