import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

node_a_data = [
    {
        "researcher_id": "LOCAL-001",
        "name": "Alan Turing",
        "affiliation": "University of Manchester",
        "researchArea": "Computer Science",
        "university": "Manchester",
        "publications": 20
    },
    {
        "researcher_id": "LOCAL-002",
        "name": "Tim Berners-Lee",
        "affiliation": "MIT",
        "researchArea": "Computer Science",
        "university": "MIT",
        "publications": 30
    },
    {
        "researcher_id": "LOCAL-003",
        "name": "Donald Knuth",
        "affiliation": "Stanford University",
        "researchArea": "Computer Science",
        "university": "Stanford",
        "publications": 45
    },
    {
        "researcher_id": "LOCAL-004",
        "name": "Ada Lovelace",
        "affiliation": "University of London",
        "researchArea": "Computer Science",
        "university": "London",
        "publications": 12
    },
    {
        "researcher_id": "LOCAL-005",
        "name": "Claude Shannon",
        "affiliation": "Massachusetts Institute of Technology",
        "researchArea": "Information Theory",
        "university": "MIT",
        "publications": 25
    },
    {
        "researcher_id": "LOCAL-006",
        "name": "Andrew Ng",
        "affiliation": "Stanford University",
        "researchArea": "Artificial Intelligence",
        "university": "Stanford",
        "publications": 35
    },
    {
        "researcher_id": "LOCAL-007",
        "name": "Edsger W. Dijkstra",
        "affiliation": "Eindhoven University of Technology",
        "researchArea": "Computer Science",
        "university": "Eindhoven",
        "publications": 40
    },
    {
        "researcher_id": "LOCAL-008",
        "name": "Nguyen Ngoc Duy",
        "affiliation": "PTIT",
        "researchArea": "Computer Science",
        "university": "PTIT",
        "publications": 3
    }
]

node_b_data = [
    {
        "researcher_id": "LOCAL-051",
        "name": "Adam Smith",
        "affiliation": "University of Glasgow",
        "researchArea": "Economics",
        "university": "Glasgow",
        "publications": 20
    },
    {
        "researcher_id": "LOCAL-052",
        "name": "John Maynard Keynes",
        "affiliation": "University of Cambridge",
        "researchArea": "Economics",
        "university": "Cambridge",
        "publications": 25
    },
    {
        "researcher_id": "LOCAL-053",
        "name": "Milton Friedman",
        "affiliation": "University of Chicago",
        "researchArea": "Economics",
        "university": "Chicago",
        "publications": 30
    },
    {
        "researcher_id": "LOCAL-054",
        "name": "Amartya Sen",
        "affiliation": "Harvard University",
        "researchArea": "Economics",
        "university": "Harvard",
        "publications": 35
    },
    {
        "researcher_id": "LOCAL-055",
        "name": "Joseph Stiglitz",
        "affiliation": "Columbia University",
        "researchArea": "Economics",
        "university": "Columbia",
        "publications": 32
    },
    {
        "researcher_id": "LOCAL-056",
        "name": "Tran Ngoc Tien",
        "affiliation": "National Economics University",
        "researchArea": "Economics",
        "university": "NEU",
        "publications": 4
    }
]

node_c_data = [
    {
        "researcher_id": "LOCAL-101",
        "name": "Louis Pasteur",
        "affiliation": "Pasteur Institute",
        "researchArea": "Medicine",
        "university": "Pasteur Institute",
        "publications": 28
    },
    {
        "researcher_id": "LOCAL-102",
        "name": "Alexander Fleming",
        "affiliation": "St Mary's Hospital",
        "researchArea": "Medicine",
        "university": "St Mary's",
        "publications": 22
    },
    {
        "researcher_id": "LOCAL-103",
        "name": "Jonas Salk",
        "affiliation": "University of Pittsburgh",
        "researchArea": "Medicine",
        "university": "Pittsburgh",
        "publications": 18
    },
    {
        "researcher_id": "LOCAL-104",
        "name": "Tu Youyou",
        "affiliation": "China Academy of Chinese Medical Sciences",
        "researchArea": "Medicine",
        "university": "China Academy",
        "publications": 26
    },
    {
        "researcher_id": "LOCAL-105",
        "name": "Dinh Thien Hieu",
        "affiliation": "PTIT",
        "researchArea": "Medicine",
        "university": "PTIT",
        "publications": 2
    }
]


def write_json(filename, data):
    file_path = os.path.join(BASE_DIR, filename)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    print(f"Đã tạo {filename}: {len(data)} bản ghi")


write_json("node_a_research.json", node_a_data)
write_json("node_b_research.json", node_b_data)
write_json("node_c_research.json", node_c_data)

print("Hoàn tất tạo dữ liệu local JSON cho cả 3 node.")