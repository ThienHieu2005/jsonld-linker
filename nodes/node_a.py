from flask import Flask, jsonify, request
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from link_algorithm import link_local_to_dbpedia

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_FILE = os.path.join(BASE_DIR, "data", "node_a_research.json")

OUTPUT_FILE = os.path.join(
    BASE_DIR,
    "output",
    "node_a_links.json"
)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "node": "A"
    }), 200


@app.route("/data", methods=["GET"])
def get_data():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    return jsonify(data)


@app.route("/update_link", methods=["POST"])
def update_link():

    dbpedia_records = request.json.get("dbpedia_records", [])

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        local_records = json.load(f)

    results = []
    linked_output = []

    for local in local_records:

        result = link_local_to_dbpedia(
            local,
            dbpedia_records
        )

        results.append(result)

        linked_output.append({
            "researcher_id": local.get("researcher_id"),
            "local_name": local.get("name"),
            "dbpedia_id": result.get("dbpedia_id"),
            "score": result.get("score"),
            "status": result.get("status")
        })

    os.makedirs(
        os.path.dirname(OUTPUT_FILE),
        exist_ok=True
    )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            linked_output,
            f,
            ensure_ascii=False,
            indent=4
        )

    return jsonify(results)


if __name__ == "__main__":
    print("Node A đang chạy trên cổng 5001...")
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )