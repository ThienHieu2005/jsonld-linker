from difflib import SequenceMatcher


def similarity(a, b):
    """
    Tính độ giống nhau giữa 2 chuỗi.
    Giá trị trả về từ 0 -> 1
    """

    if not a or not b:
        return 0

    return SequenceMatcher(
        None,
        str(a).lower(),
        str(b).lower()
    ).ratio()


def compute_matching_score(local_record, dbpedia_record):

    score = 0.0

    # Tên (45 điểm)
    name_score = similarity(
        local_record.get("name", ""),
        dbpedia_record.get("name", "")
    )
    score += name_score * 45

    # Đơn vị công tác (25 điểm)
    affiliation_score = similarity(
        local_record.get("affiliation", ""),
        dbpedia_record.get("affiliation", "")
    )
    score += affiliation_score * 25

    # Lĩnh vực nghiên cứu (30 điểm)
    field_score = similarity(
        local_record.get("researchArea", ""),
        dbpedia_record.get("field", "")
    )
    score += field_score * 30

    return round(score, 2)


def link_local_to_dbpedia(local_record, dbpedia_records):
    """
    Tìm DBpedia record phù hợp nhất
    cho local researcher.
    """

    best_match = None
    best_score = 0
    best_name_score = 0

    for dbpedia_record in dbpedia_records:

        score = compute_matching_score(local_record, dbpedia_record)

        name_score = similarity(
            local_record.get("name", ""),
            dbpedia_record.get("name", "")
        )

        if score > best_score:
            best_score = score
            best_match = dbpedia_record
            best_name_score = name_score

    THRESHOLD = 70
    NAME_THRESHOLD = 0.6

    if best_match and best_score >= THRESHOLD and best_name_score >= NAME_THRESHOLD:
        return {
            "local_name": local_record.get("name"),
            "dbpedia_id": best_match.get("@id"),
            "dbpedia_name": best_match.get("name"),
            "score": best_score,
            "name_score": round(best_name_score, 2),
            "status": "linked"
        }

    return {
        "local_name": local_record.get("name"),
        "dbpedia_id": None,
        "dbpedia_name": None,
        "score": best_score,
        "name_score": round(best_name_score, 2),
        "status": "unlinked"
    }