import os

# Central registry for clinical applications.
#
# Add future applications here without redesigning the portal.

NEUROLOGY_URL = os.getenv("NEUROLOGY_URL", "/neurology/accounts/login/")
BREAST_REGISTRY_URL = os.getenv("BREAST_REGISTRY_URL", "/login/?next=/app/")
CARDIOVASCULAR_URL = os.getenv("CARDIOVASCULAR_URL", "/cardiovascular/")
INTERNAL_MEDICINE_URL = os.getenv("INTERNAL_MEDICINE_URL", "/internal-medicine/")
SURGERY_URL = os.getenv("SURGERY_URL", "/surgery/")
RADIOLOGY_URL = os.getenv("RADIOLOGY_URL", "/radiology/")


PORTAL_PROJECTS = [
    {
        "key": "neurology",
        "name": "Neurology Emergency Department",
        "short_name": "Neurology ED",
        "description": (
            "Emergency neurological assessment, patient encounters, "
            "clinical documentation and investigations."
        ),
        "image": "portal/images/neurology_brain_art.png",
        "url": NEUROLOGY_URL,
        "theme": "neurology",
        "status": "active",
        "button": "Enter Neurology ED",
    },
    {
        "key": "cardiovascular",
        "name": "Cardiovascular Disorders",
        "short_name": "Cardiovascular",
        "description": (
            "Cardiovascular clinical assessment, patient records, "
            "investigations, diagnoses and clinical reporting."
        ),
        "image": "portal/images/cardiovascular_heart.png",
        "url": CARDIOVASCULAR_URL,
        "theme": "cardiovascular",
        "status": "active",
        "button": "Enter Cardiovascular System",
    },
    {
        "key": "breast-registry",
        "name": "Breast Cancer Registry",
        "short_name": "Breast Cancer Registry",
        "description": (
            "Patient registration, tumor records, clinical episodes, "
            "treatment follow-up, analytics and reports."
        ),
        "image": "portal/images/breast_registry_art.png",
        "url": BREAST_REGISTRY_URL,
        "theme": "breast",
        "status": "active",
        "button": "Enter Breast Cancer Registry",
    },
    {
        "key": "internal-medicine",
        "name": "Internal Medicine",
        "short_name": "Internal Medicine",
        "description": (
            "Comprehensive internal medicine patient records, clinical "
            "assessments, diagnoses, investigations and specialty care."
        ),
        "image": "portal/images/internal_medicine_art.jpg",
        "url": INTERNAL_MEDICINE_URL,
        "theme": "internal-medicine",
        "status": "active",
        "button": "Enter Internal Medicine",
    },
    {
        "key": "surgery",
        "name": "Surgery",
        "short_name": "Surgery",
        "description": (
            "Surgical patient records, preoperative assessments, "
            "procedures, operative documentation and postoperative care."
        ),
        "image": "portal/images/surgery_art.jpg",
        "url": SURGERY_URL,
        "theme": "surgery",
        "status": "active",
        "button": "Enter Surgery",
    },
    {
        "key": "radiology",
        "name": "Radiology",
        "short_name": "Radiology",
        "description": "Clinical reports and imaging studies.",
        "image": "portal/images/radiology_art.png",
        "url": RADIOLOGY_URL,
        "theme": "radiology",
        "status": "active",
        "button": "Enter Radiology",
    },
]

# Comma-separated application keys enabled on this server.
# Defaults to all registered applications.
_enabled_projects = {
    item.strip()
    for item in os.getenv(
        "PORTAL_ENABLED_PROJECTS",
        "neurology,cardiovascular,breast-registry,internal-medicine,surgery,radiology",
    ).split(",")
    if item.strip()
}

PORTAL_PROJECTS = [
    project
    for project in PORTAL_PROJECTS
    if project["key"] in _enabled_projects
]
