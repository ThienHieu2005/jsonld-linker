import requests
import json
import os
import time
import threading

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

NODE_URLS = {
    "A": "http://localhost:5001",
    "B": "http://localhost:5002",
    "C": "http://localhost:5003"
}


def load_dbpedia_records():
    dbpedia_file = os.path.join(BASE_DIR, "data", "dbpedia_snippets.json")

    with open(dbpedia_file, "r", encoding="utf-8") as f:
        return json.load(f)


def process_node(node_id, node_url, dbpedia_records, results_log):
    try:
        health = requests.get(f"{node_url}/health", timeout=2)

        if health.status_code != 200:
            results_log[node_id] = {
                "status": "failed",
                "reason": "Node không phản hồi"
            }
            return

        response = requests.post(
            f"{node_url}/update_link",
            json={"dbpedia_records": dbpedia_records},
            timeout=10
        )

        results = response.json()

        total = len(results)
        linked = sum(1 for item in results if item.get("status") == "linked")

        accuracy = round((linked / total) * 100, 2) if total > 0 else 0

        results_log[node_id] = {
            "status": "success",
            "linked": linked,
            "total": total,
            "accuracy": accuracy,
            "results": results
        }

        for item in results:
            local_name = item.get("local_name")
            dbpedia_id = item.get("dbpedia_id")
            score = item.get("score")

            if item.get("status") == "linked":
                print(f"✅ {local_name} ➜ {dbpedia_id} (điểm: {score})")
            else:
                print(f"❌ {local_name} ➜ None (điểm: {score})")

        print(f"Node {node_id} hoàn thành: {linked}/{total} liên kết ({accuracy}%)")

    except Exception as e:
        print(f"❌ Node {node_id} lỗi trong quá trình xử lý: {e}")
        results_log[node_id] = {
            "status": "failed",
            "reason": str(e)
        }


def run_all_nodes():
    dbpedia_records = load_dbpedia_records()

    results_log = {}
    threads = []

    start_time = time.time()

    for node_id, url in NODE_URLS.items():
        thread = threading.Thread(
            target=process_node,
            args=(node_id, url, dbpedia_records, results_log)
        )

        threads.append(thread)
        thread.start()

# Chờ toàn bộ các thread hoàn thành
    for thread in threads:
        thread.join()
#tính thời gian thực thi
    elapsed = round((time.time() - start_time) * 1000, 2)

    print("\n==============================")
    print("BÁO CÁO TỔNG KẾT")
    print("==============================")

    total_linked = 0
    total_records = 0

    for node_id in NODE_URLS.keys():
        log = results_log.get(node_id)

        if log and log["status"] == "success":
            print(f"Node {node_id}: {log['linked']}/{log['total']} liên kết ({log['accuracy']}%)")
            total_linked += log["linked"]
            total_records += log["total"]
        else:
            print(f"Node {node_id}: offline")

    linkage_accuracy = round((total_linked / total_records) * 100, 2) if total_records > 0 else 0

    print(f"\nTổng Linkage Accuracy: {linkage_accuracy}%")
    print(f"Thời gian thực thi: {elapsed}ms")


if __name__ == "__main__":
    run_all_nodes()