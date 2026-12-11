from flask import Flask, render_template

from report_service import REPORT_DATE, build_report

app = Flask(__name__)


@app.route("/")
def index():
    report = build_report()
    return render_template(
        "index.html",
        report_date=REPORT_DATE,
        hubs=report.hubs,
        excluded=report.excluded,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
