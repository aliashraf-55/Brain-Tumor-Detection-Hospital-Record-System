from flask import Blueprint, session, flash, render_template, request, redirect, url_for
# from db_connect import get_connection
from db_connect import database
from mysql.connector import Error
from flask import Blueprint, session, flash, render_template, request, redirect, url_for
# from db_connect import get_connection

admin_bp = Blueprint("admin", __name__)

# Admin Dashboard (Main Page)
@admin_bp.route("/")
def admin_dashboard():
    return render_template("admin_dashboard.html")

# Register Admin
@admin_bp.route("/register", methods=["GET", "POST"])
def register_admin():
    if request.method == "POST":
        name = request.form["name"]
        role = request.form["role"]
        email = request.form["email"]
        password = request.form["password"]

        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO admin (name, role, email, password) VALUES (%s, %s, %s, %s)",
            (name, role, email, password)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("admin.manage_admin"))
    
    return render_template("register_admin.html")

# Manage Admin Page (acts like admin menu)
@admin_bp.route("/manage")
def manage_admin():
    return render_template("manage_admin.html")

# Show Admins
@admin_bp.route("/show")
def show_admin():
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT admin_id, name, role, email FROM admin")
    data = cursor.fetchall()
    conn.close()
    return render_template("show_admin.html", admins=data)


# Update Admin
#from flask import session, request, render_template, redirect, url_for
#from db_connect import get_connection  # or your correct import
@admin_bp.route("/update", methods=["GET", "POST"])
def update_admin():
    if session.get('role') != 'admin':
        return redirect(url_for("login.login"))  # redirect if not admin

    admin_id = session.get("admin_id")
    if not admin_id:
        return "Unauthorized access", 403

    conn = database.get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        cursor.execute(
            "UPDATE admin SET email=%s, password=%s WHERE admin_id=%s",
            (email, password, admin_id)
        )
        conn.commit()
        conn.close()
        # flash("✅ Profile updated successfully!", "success")
        return redirect(url_for("admin.admin_dashboard"))


    # For GET request — prefill form with current admin info
    cursor.execute("SELECT * FROM admin WHERE admin_id = %s", (admin_id,))
    admin = cursor.fetchone()
    conn.close()
    return render_template("update_admin.html", admin=admin)






# Delete Admin
#S_from flask import session, flash

@admin_bp.route("/delete", methods=["GET", "POST"])
def delete_admin():
    current_admin_id = session.get("admin_id")  # Get current admin's ID

    conn = database.get_connection()
    cursor = conn.cursor(dictionary=True)

    # Get all admins except the one currently logged in
    cursor.execute("SELECT admin_id, name FROM admin WHERE admin_id != %s", (current_admin_id,))
    admins = cursor.fetchall()

    if request.method == "POST":
        admin_id = request.form["admin_id"]

        if str(admin_id) == str(current_admin_id):
            flash("❌ You cannot delete your own account.", "error")
            return redirect(url_for("admin.delete_admin"))

        cursor.execute("DELETE FROM admin WHERE admin_id=%s", (admin_id,))
        conn.commit()
        conn.close()

        # flash(f"✅ Admin with ID {admin_id} has been deleted.", "success")
        return redirect(url_for("admin.show_admin"))

    conn.close()
    return render_template("delete_admin.html", admins=admins)



from controllers.reports_model import get_all_reports

@admin_bp.route("/patient_reports")
def patient_reports():
    reports = get_all_reports()
    return render_template("reports.html", reports=reports)


@admin_bp.route("/patient_reports/delete/<int:report_id>", methods=["POST"])
def delete_patient_report(report_id):
    try:
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM patient_mri WHERE report_id = %s", (report_id,))
        conn.commit()
        cursor.close()
        conn.close()
        flash(f"✅ Report {report_id} deleted successfully.", "success")
    except Exception as e:
        flash(f"❌ Failed to delete report: {e}", "danger")
    return redirect(url_for("admin.patient_reports"))
