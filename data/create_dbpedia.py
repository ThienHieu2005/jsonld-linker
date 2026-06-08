import json
import os
import requests

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DBPEDIA_ENDPOINT = "https://dbpedia.org/sparql"

RESOURCES = {
    "Alan_Turing": {
        "affiliation": "University of Manchester",
        "field": "Computer Science"
    },
    "Tim_Berners-Lee": {
        "affiliation": "MIT",
        "field": "Computer Science"
    },
    "Donald_Knuth": {
        "affiliation": "Stanford University",
        "field": "Computer Science"
    },
    "Ada_Lovelace": {
        "affiliation": "University of London",
        "field": "Computer Science"
    },
    "Claude_Shannon": {
        "affiliation": "Massachusetts Institute of Technology",
        "field": "Information Theory"
    },
    "Andrew_Ng": {
    "affiliation": "Stanford University",
    "field": "Artificial Intelligence"
    },
    "Edsger_W._Dijkstra": {
        "affiliation": "Eindhoven University of Technology",
        "field": "Computer Science"
    },
    "Andrew_Ng": {
        "affiliation": "Stanford University",
        "field": "Artificial Intelligence"
    },
    "Geoffrey_Hinton": {
        "affiliation": "University of Toronto",
        "field": "Artificial Intelligence"
    },
    "Yann_LeCun": {
        "affiliation": "New York University",
        "field": "Artificial Intelligence"
    },
    "Adam_Smith": {
        "affiliation": "University of Glasgow",
        "field": "Economics"
    },
    "John_Maynard_Keynes": {
        "affiliation": "University of Cambridge",
        "field": "Economics"
    },
    "Amartya_Sen": {
        "affiliation": "Harvard University",
        "field": "Economics"
    },
    "Louis_Pasteur": {
        "affiliation": "Pasteur Institute",
        "field": "Medicine"
    },
    "Alexander_Fleming": {
        "affiliation": "St Mary's Hospital",
        "field": "Medicine"
    },
    "Jonas_Salk": {
        "affiliation": "University of Pittsburgh",
        "field": "Medicine"
    },
    "Milton_Friedman": {
    "affiliation": "University of Chicago",
    "field": "Economics"
    },
    "Joseph_Stiglitz": {
        "affiliation": "Columbia University",
        "field": "Economics"
    },
    "Tu_Youyou": {
        "affiliation": "China Academy of Chinese Medical Sciences",
        "field": "Medicine"
    },
}


def context():
    return {
        "name": "http://xmlns.com/foaf/0.1/name",
        "affiliation": "http://dbpedia.org/ontology/affiliation",
        "field": "http://dbpedia.org/ontology/field",
        "abstract": "http://dbpedia.org/ontology/abstract",
        "source": "http://purl.org/dc/terms/source"
    }


def build_query():
    values = "\n".join(
        f"<http://dbpedia.org/resource/{resource}>"
        for resource in RESOURCES.keys()
    )

    return f"""
    PREFIX dbo: <http://dbpedia.org/ontology/>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

    SELECT ?resource ?name ?abstract
    WHERE {{
        VALUES ?resource {{
            {values}
        }}

        ?resource rdfs:label ?name .

        OPTIONAL {{
            ?resource dbo:abstract ?abstract .
            FILTER (lang(?abstract) = "en")
        }}

        FILTER (lang(?name) = "en")
    }}
    """


def fetch_from_dbpedia():
    response = requests.get(
        DBPEDIA_ENDPOINT,
        params={
            "query": build_query(),
            "format": "application/sparql-results+json"
        },
        headers={
            "Accept": "application/sparql-results+json"
        },
        timeout=30
    )

    response.raise_for_status()
    return response.json()


def create_dbpedia_snippets():
    print("Đang truy vấn DBpedia SPARQL endpoint...")

    try:
        data = fetch_from_dbpedia()
    except Exception as e:
        print(f"Không thể truy vấn DBpedia: {e}")
        return

    bindings = data.get("results", {}).get("bindings", [])
    dbpedia_records = []

    for item in bindings:
        resource_uri = item.get("resource", {}).get("value", "")
        name = item.get("name", {}).get("value", "")
        abstract = item.get("abstract", {}).get("value", "")

        resource_key = resource_uri.replace("http://dbpedia.org/resource/", "")
        extra_info = RESOURCES.get(resource_key, {})

        dbpedia_records.append({
            "@context": context(),
            "@id": resource_uri,
            "name": name,
            "affiliation": extra_info.get("affiliation", ""),
            "field": extra_info.get("field", ""),
            "abstract": abstract,
            "source": "DBpedia SPARQL endpoint"
        })

        print(f"Đã lấy: {name} -> {resource_uri}")

    output_file = os.path.join(BASE_DIR, "dbpedia_snippets.json")

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(dbpedia_records, f, ensure_ascii=False, indent=4)

    print("\nHoàn tất tạo DBpedia snippets JSON-LD.")
    print(f"File output: {output_file}")
    print(f"Tổng số snippets: {len(dbpedia_records)}")


if __name__ == "__main__":
    create_dbpedia_snippets()