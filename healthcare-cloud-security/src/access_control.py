
"""
Healthcare Cloud Access Control
RBAC with optional XML-backed test catalogues.

Learning prototype only.
Uses synthetic/example data and does not provide real authentication.
"""

try:
    from src.healthcare_data import TEST_USERS, SYNTHETIC_RECORDS
except ImportError:
    from healthcare_data import TEST_USERS, SYNTHETIC_RECORDS


# Role-Based Access Control (RBAC) rules.
ROLE_PERMISSIONS = {
    "doctor": {"read", "update"},
    "nurse": {"read"},
    "admin": {"read", "upload", "delete"},
    "patient": {"read"},
}


def get_trusted_user(user_id: str, user_store=None):
    """
    Return a registered test user's details.
    Unknown or invalid user IDs return None.
    """

    if user_store is None:
        user_store = TEST_USERS

    if not isinstance(user_id, str):
        return None

    user_id = user_id.strip()

    if not user_id:
        return None

    return user_store.get(user_id)


def check_access(
    user_id: str,
    action: str,
    record_id: str,
    user_store=None,
    record_store=None,
) -> bool:
    """
    Check whether a registered test user may perform an action
    on a healthcare record.

    Original synthetic catalogues remain the defaults.
    Optional catalogues support XML-backed testing.
    """

    if user_store is None:
        user_store = TEST_USERS

    if record_store is None:
        record_store = SYNTHETIC_RECORDS

    # 1. Validate input.
    if not all(
        isinstance(value, str)
        for value in (user_id, action, record_id)
    ):
        return False

    user_id = user_id.strip()
    action = action.strip().lower()
    record_id = record_id.strip()

    if not user_id or not action or not record_id:
        return False

    # 2. Find registered user.
    user = get_trusted_user(user_id, user_store)

    if user is None:
        return False

    role = user.get("role")

    # 3. Find requested record.
    record = record_store.get(record_id)

    if record is None:
        return False

    # 4. Check role permissions.
    allowed_actions = ROLE_PERMISSIONS.get(role, set())

    if action not in allowed_actions:
        return False

    # 5. Check patient ownership.
    if role == "patient":
        if action != "read":
            return False

        patient_id = user.get("patient_id")

        record_patient_id = record.get(
            "owner_patient_id",
            record.get("patient_id")
        )

        if patient_id != record_patient_id:
            return False

    return True
