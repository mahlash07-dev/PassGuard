import os
import sys
from flask import Flask, jsonify, request, send_from_directory
from core.analyzer import analyze_password, is_valid_password
from core.generator import generate_password
from core.recommendations import translate_problems

BASE = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
STATIC = os.path.join(BASE, "static")
app = Flask(__name__, static_folder=STATIC, static_url_path="/static")

PERCENT = {"weak": 20, "normal": 45, "good": 70, "strong": 90}


@app.route("/")
def home():
    return send_from_directory(STATIC, "index.html")


@app.post("/api/analyze")
def api_analyze():
    pw = (request.get_json(silent=True) or {}).get("password", "")
    if " " in pw:
        return jsonify(error="رمز نباید فاصله (space) داشته باشد.") , 400
    if not pw:
        return jsonify(error="رمز را وارد کن."), 400
    if not is_valid_password(pw):
        return jsonify(error="فقط حروف انگلیسی، عدد و نماد مجاز است. کیبورد را انگلیسی کن."), 400
    r = analyze_password(pw)
    p = r["problems"]
    return jsonify(
        level=r["level"],
        percent=PERCENT[r["level"]],
        length=len(pw),
        messages=translate_problems(p),
        checks=dict(
            length="too short" not in p,
            variety="no uppercase" not in p and "no lowercase" not in p,
            charset="no digit" not in p and "no symbol" not in p,
            pattern=not any(x in p for x in ("sequence", "repeat", "common password", "word_digits")),
        ),
    )


@app.post("/api/generate")
def api_generate():
    d = request.get_json(silent=True) or {}
    try:
        pw = generate_password(
            length=int(d.get("length", 16)),
            use_lower=bool(d.get("letters", True)),
            use_upper=bool(d.get("letters", True)),
            use_digits=bool(d.get("digits", True)),
            use_symbols=bool(d.get("symbols", True)),
        )
    except ValueError as e:
        return jsonify(error=str(e)), 400
    return jsonify(password=pw)


if __name__ == "__main__":
    app.run()