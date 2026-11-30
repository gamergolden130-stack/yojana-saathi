import json, os, boto3

table = boto3.resource("dynamodb").Table(os.environ["TABLE"])
translate = boto3.client("translate")
HEADERS = {"Content-Type": "application/json"}


def eligible(scheme, u):
    r = scheme["rules"]
    if not r.get("minAge", 0) <= u["age"] <= r.get("maxAge", 120):
        return False
    if u["income"] > r.get("maxIncome", 10**12):
        return False
    if r.get("gender") and u["gender"] != r["gender"]:
        return False
    if r.get("occupations") and u["occupation"] not in r["occupations"]:
        return False
    return True


def tr(text, lang):
    if lang == "en":
        return text
    try:
        return translate.translate_text(
            Text=text, SourceLanguageCode="en", TargetLanguageCode=lang
        )["TranslatedText"]
    except Exception:
        return text  # fall back to English


def handler(event, context):
    try:
        u = json.loads(event.get("body") or "{}")
        user = {"age": int(u["age"]), "income": int(u["income"]),
                "gender": u["gender"], "occupation": u["occupation"]}
        lang = u.get("lang", "en")
    except (KeyError, ValueError):
        return {"statusCode": 400, "headers": HEADERS,
                "body": json.dumps({"error": "age, income, gender, occupation required"})}

    out = []
    for s in table.scan()["Items"]:
        if eligible(s, user):
            out.append({"id": s["id"], "name": s["name"],
                        "benefit": tr(s["benefit"], lang),
                        "how": tr(s["how"], lang), "link": s.get("link", "")})
    return {"statusCode": 200, "headers": HEADERS, "body": json.dumps({"schemes": out})}
