
from flask import Flask, render_template, request

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("request_form.html")

@app.route("/suggestions", methods=["GET", "POST"])
def suggestions():
    if request.method == "POST":
        description = request.form.get("description", "").strip()

        if not description:
            return render_template("request_form.html"), 400

        return render_template(
            "support_suggestions.html",
    description=description,
    category="Network / Wi-Fi (Demo)",
    guidance="Try reconnecting to the university Wi-Fi network. If the issue persists, restart your device."
        )

    return render_template(
        "support_suggestions.html",
        description=""
    )


@app.post("/escalate")
def escalate():
    description = request.form.get("description", "").strip()

    if not description:
        return "Issue description is required.", 400

    return render_template(
        "ticket_confirmation.html",
        description=description,
        ticket_id="DEMO-001",
        status="OPEN"
    )


@app.get("/resolved")
def resolved():
    return render_template("issue_resolved.html")
