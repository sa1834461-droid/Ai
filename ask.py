import requests
from urllib.parse import quote

PUBLIC_KEY = "hasib"

def handler(request):
    key = request.args.get("key")
    ask = request.args.get("ask") or request.args.get("question")

    if key != PUBLIC_KEY:
        return {
            "statusCode": 401,
            "body": "invalid key"
        }

    if not ask:
        return {
            "statusCode": 400,
            "body": "ask parameter required"
        }

    prompt = f"{ask}. Answer briefly in one short sentence."

    r = requests.get(
        f"https://text.pollinations.ai/{quote(prompt)}",
        headers={"x-public-key": PUBLIC_KEY},
        timeout=20
    )

    answer = r.text.strip().split("\n")[0][:180]

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": f'{{"answer":"{answer}"}}'
    }
