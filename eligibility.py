import json

def load_schemes():
    with open("schemes.json", "r") as file:
        return json.load(file)


def check_eligibility(user):

    schemes = load_schemes()
    eligible = []

    for scheme in schemes:

        is_eligible = True

        # ---------------- AGE CHECK ----------------
        if "max_age" in scheme:
            if user.get("age", 0) > scheme["max_age"]:
                is_eligible = False

        # ---------------- INCOME CHECK ----------------
        if "max_income" in scheme:
            if user.get("income", 0) > scheme["max_income"]:
                is_eligible = False

        # ---------------- CATEGORY CHECKS ----------------
        if scheme.get("student") and not user.get("student", False):
            is_eligible = False

        if scheme.get("farmer") and not user.get("farmer", False):
            is_eligible = False

        if scheme.get("employed") and not user.get("employed", False):
            is_eligible = False

        if scheme.get("self_employed") and not user.get("self_employed", False):
            is_eligible = False

        if scheme.get("unemployed") and not user.get("unemployed", False):
            is_eligible = False

        if scheme.get("bpl") and not user.get("bpl", False):
            is_eligible = False

        if scheme.get("disabled") and not user.get("disabled", False):
            is_eligible = False

        # ---------------- WOMEN SCHEME FIX ----------------
        # IMPORTANT: only apply when scheme is women-only
        if scheme.get("women_only", False):
            if user.get("gender") != "Female":
                is_eligible = False

        # ---------------- STATE CHECK ----------------
        if "state" in scheme:
            if user.get("state") != scheme["state"]:
                is_eligible = False

        # ---------------- FINAL RESULT ----------------
        if is_eligible:
            eligible.append(scheme)

    return eligible