from flask import Flask, render_template, request, redirect, url_for, send_file, flash
from scrapers import SCRAPER_REGISTRY, CAUSELIST_REGISTRY
from models import SessionLocal, QueryLog, init_db
import json
import io
import requests

app = Flask(__name__)
app.secret_key = "dev-secret"

# init DB
init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        case_type = request.form.get("case_type","").strip()
        case_number = request.form.get("case_number","").strip()
        year = request.form.get("year","").strip()
        court_key = request.form.get("court_key","delhi_district").strip()

        if court_key not in SCRAPER_REGISTRY:
            flash("No scraper available for this court", "danger")
            return redirect(url_for("index"))

        result = SCRAPER_REGISTRY[court_key](case_type, case_number, year)

        session = SessionLocal()
        q = QueryLog(
            case_type=case_type,
            case_number=case_number,
            year=year,
            court=court_key,
            raw_response=result.get("raw_response") or result.get("error") or "",
            parsed_json=json.dumps(result.get("parsed", {})),
            status="ok" if result.get("success") else "error"
        )
        session.add(q)
        session.commit()
        session.close()

        if not result.get("success"):
            flash("Error: " + str(result.get("error")), "danger")
            return render_template("index.html")

        return render_template("result.html", parsed=result["parsed"], query_id=q.id)
    return render_template("index.html")


@app.route("/download_pdf")
def download_pdf():
    url = request.args.get("url")
    if not url:
        flash("Missing URL", "danger")
        return redirect(url_for("index"))
    try:
        r = requests.get(url, stream=True, timeout=20)
        r.raise_for_status()
        return send_file(io.BytesIO(r.content), mimetype="application/pdf",
                         as_attachment=True, download_name="judgment.pdf")
    except Exception as e:
        flash(f"Failed to download PDF: {e}", "danger")
        return redirect(url_for("index"))


@app.route("/causelist", methods=["GET", "POST"])
def causelist():
    if request.method == "POST":
        court_key = request.form.get("court_key", "delhi_district")
        date = request.form.get("date")
        if court_key not in CAUSELIST_REGISTRY:
            flash("No cause list fetcher for this court", "danger")
            return redirect(url_for("causelist"))

        result = CAUSELIST_REGISTRY[court_key](date)
        if not result.get("success"):
            flash("Error: " + result.get("error"), "danger")
            return redirect(url_for("causelist"))

        return render_template("causelist.html", data=result["parsed"], date=date)

    return render_template("causelist_form.html")


if __name__ == "__main__":
    app.run(debug=True)
