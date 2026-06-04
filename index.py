from flask import Flask, request, jsonify

candidate_array = [
    {
        "id": 1,
        "name": "YAEL",
        "experience": 10,
        "tech": ["react", "c#", "angular"],
        "salary": 40000,
        "now": True,
    },
    {
        "id": 2,
        "name": "HADAR",
        "experience": 4,
        "tech": ["react", "node.js", "angular"],
        "salary": 18000,
        "now": True,
    },
]

app = Flask(__name__)


@app.route("/candidate", methods=["GET"])
def get_all_cand():
    return jsonify(candidate_array)


@app.route("/candidate/<id>", methods=["GET"])
def get_can_by_id(id):
    for x in candidate_array:
        if str(x["id"]) == id:
            return jsonify(x)

    return "not f ound", 404


@app.route("/candidate", methods=["POST"])
def add_can():
    data = request.json  # כך שולפים נתונים שהתקבלו בגוף הבקשה
    print(data)
    if "name" not in data or "salary" not in data or "experience" not in data:
        return "missing details", 404
    new_can = {
        "id": candidate_array[-1]["id"] + 1,
        "name": data["name"],
        "salary": data["salary"],
        "experience": data["experience"],
    }
    candidate_array.append(new_can)

    return jsonify(new_can)


app.run()
