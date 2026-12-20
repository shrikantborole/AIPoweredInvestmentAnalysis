from flask import Flask, jsonify, render_template, request
from main import Main
from langchain_core.messages import BaseMessage

app = Flask(__name__)


@app.route("/")
def welcome():
    return render_template("index.html")


def convert_to_json(value):
    """Recursively convert LangChain messages into JSON-compatible values."""
    if isinstance(value, BaseMessage):
        return value.content
    if isinstance(value, dict):
        return {key: convert_to_json(item) for key, item in value.items()}
    if isinstance(value, list):
        return [convert_to_json(item) for item in value]
    if isinstance(value, tuple):
        return [convert_to_json(item) for item in value]
    return value


@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "Please provide a valid JSON object."}), 400

        required_fields = ["name", "age", "horizon", "income", "goal"]
        missing = [field for field in required_fields if field not in data]
        if missing:
            return jsonify({
                "error": "Missing fields: " + ", ".join(missing)
            }), 400

        try:
            profile = {
                "name": str(data["name"]).strip(),
                "age": int(data["age"]),
                "horizon": int(data["horizon"]),
                "income": float(data["income"]),
                "goal": str(data["goal"]).strip()
            }
        except (ValueError, TypeError):
            return jsonify({
                "error": "Age, horizon and income must contain valid numbers."
            }), 400

        if (
            not profile["name"]
            or not 18 <= profile["age"] <= 100
            or not 1 <= profile["horizon"] <= 100
            or profile["income"] <= 0
            or not profile["goal"]
        ):
            return jsonify({"error": "Invalid profile details."}), 400

        # Run the existing LangGraph workflow.
        result = Main().Get_EndSummaryForInvestment(profile)

        return jsonify(convert_to_json(result))

    except Exception:
        app.logger.exception("Investment analysis failed")
        return jsonify({
            "error": "Investment analysis failed. Check the Flask terminal for details."
        }), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
