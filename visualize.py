import json
import os
from pyvis.network import Network

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

OUTPUT_FILES = [
    os.path.join(BASE_DIR, "output", "node_a_links.json"),
    os.path.join(BASE_DIR, "output", "node_b_links.json"),
    os.path.join(BASE_DIR, "output", "node_c_links.json")
]


def load_links():
    links = []

    for file_path in OUTPUT_FILES:
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                links.extend(json.load(f))

    return links


def main():
    links = load_links()

    net = Network(
        height="750px",
        width="100%",
        bgcolor="#ffffff",
        font_color="#222222",
        directed=False
    )


    net.force_atlas_2based()

    for item in links:
        local_name = item["local_name"]

        net.add_node(
            local_name,
            label=local_name,
            title="Local Researcher",
            color="#FF8C00",
            shape="dot",
            size=22
        )

        if item["status"] == "linked":
            dbpedia_id = item["dbpedia_id"]

            dbpedia_name = (
                dbpedia_id
                .split("/")[-1]
                .replace("_", " ")
            )

            net.add_node(
                dbpedia_id,
                label=dbpedia_name,
                title=dbpedia_id,
                color="#1E90FF",
                shape="dot",
                size=24
            )

            net.add_edge(
                local_name,
                dbpedia_id,
                label=f"{item['score']} điểm",
                title=f"Matching Score: {item['score']}"
            )

    output_dir = os.path.join(BASE_DIR, "output")
    os.makedirs(output_dir, exist_ok=True)

    output_file = os.path.join(
        output_dir,
        "knowledge_graph.html"
    )

    net.write_html(output_file)

    print(f"Đã tạo graph: {output_file}")


if __name__ == "__main__":
    main()