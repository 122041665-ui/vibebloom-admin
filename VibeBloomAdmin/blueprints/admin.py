from flask import Blueprint, render_template

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/admin")
def dashboard():
    return render_template("dashboard.html")

@admin_bp.route("/admin/places")
def places():
    return render_template("places.html")

@admin_bp.route("/admin/users")
def users():
    return render_template("users.html")

@admin_bp.route("/admin/reviews")
def reviews():
    return render_template("reviews.html")

@admin_bp.route("/admin/photos")
def photos():
    return render_template("photos.html")

@admin_bp.route("/admin/stats")
def stats():
    return render_template("stats.html")

@admin_bp.route("/admin/settings")
def settings():
    return render_template("settings.html")


# =========================
# Vistas de edición
# =========================

@admin_bp.route("/admin/places/edit/<int:place_id>")
def edit_place(place_id):
    return render_template("edit_place.html", place_id=place_id)

@admin_bp.route("/admin/users/edit/<int:user_id>")
def edit_user(user_id):
    return render_template("edit_user.html", user_id=user_id)

@admin_bp.route("/admin/reviews/edit/<int:review_id>")
def edit_review(review_id):
    return render_template("edit_review.html", review_id=review_id)

@admin_bp.route("/admin/photos/edit/<int:photo_id>")
def edit_photo(photo_id):
    return render_template("edit_photo.html", photo_id=photo_id)