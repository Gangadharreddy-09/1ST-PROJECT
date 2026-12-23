from database import get_db_connection
from flask import redirect, session, render_template, url_for
from flask import session
from flask import app, render_template


@app.route("/dashboard")
def dashboard():
    if "patient_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()
    appointments = conn.execute
    (
        """SELECT * FROM appointments
           WHERE patient_id = ?
           ORDER BY id DESC""",
        (session["patient_id"],)
    )
    appointments = conn.fetchall()
    conn.close()
    return render_template("dashboard.html", appointments=appointments)

 