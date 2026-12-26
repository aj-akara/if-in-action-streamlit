"""Python decision rules for the five teaching scenarios."""

def book_availability(available):
    if available > 0:
        return "Available"
    else:
        return "Unavailable"


def overdue_fine(overdue_days):
    if overdue_days > 0:
        fine = overdue_days * 5
    else:
        fine = 0
    return fine


def classify_resource(file_type):
    if file_type == ".jpg":
        return "Image"
    elif file_type == ".pdf":
        return "Document"
    elif file_type == ".mp4":
        return "Video"
    elif file_type == ".mp3":
        return "Audio"
    else:
        return "Other"


def access_control(role, logged_in):
    if role == "admin" and logged_in:
        return "Read & Edit"
    elif role == "student" and logged_in:
        return "Read Only"
    else:
        return "Access Denied"


def metadata_quality(confidence, evidence):
    if evidence:
        if confidence >= 90:
            return "Accept"
        elif confidence >= 70:
            return "Review"
        else:
            return "Reject"
    else:
        return "Reject"
