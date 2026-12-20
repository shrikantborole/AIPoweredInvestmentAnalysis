from flask import Flask, jsonify, render_template_string, request
from main import Main
from langchain_core.messages import AIMessage

app = Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome"

@app.route("/analyze", methods=["POST"])
def home():
    data = request.get_json()
    profile = {
        "name": data["name"],
        "age": data["age"],
        "horizon": data["horizon"],
        "income": data["income"],
        "goal": data["goal"]
    }
    objMain = Main()
    result = objMain.Get_EndSummaryForInvestment(profile)
    for key, value in result.items():
        if isinstance(value, AIMessage):
            result[key] = value.content
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)