from src.abac import check_abac_access_by_id
from src.rebac import check_rebac_access

from src.xml_access_data import (
    XML_TEST_USERS,
    XML_TEST_RECORDS,
    XML_TEST_RELATIONSHIPS,
)

ENVIRONMENT = {
    "access_time": "10:00",
    "purpose": "treatment",
}

from src.access_control import check_access


def test_rbac_xml_patient_can_read_own_record():
    assert check_access(
        "xml_patient",
        "read",
        "xml_observation",
        user_store=XML_TEST_USERS,
        record_store=XML_TEST_RECORDS,
    ) is True


def test_rbac_xml_doctor_can_read_xml_record():
    assert check_access(
        "xml_doctor",
        "read",
        "xml_observation",
        user_store=XML_TEST_USERS,
        record_store=XML_TEST_RECORDS,
    ) is True


def test_rbac_xml_nurse_can_read_xml_record():
    assert check_access(
        "xml_nurse",
        "read",
        "xml_observation",
        user_store=XML_TEST_USERS,
        record_store=XML_TEST_RECORDS,
    ) is True


# -------------------------------------------------------------
# ABAC XML integration tests
# -------------------------------------------------------------

def test_abac_xml_patient_can_read_own_record():
    assert check_abac_access_by_id(
        "xml_patient",
        "xml_observation",
        "read",
        ENVIRONMENT,
        user_catalog=XML_TEST_USERS,
        record_catalog=XML_TEST_RECORDS,
    ) is True


def test_abac_xml_doctor_can_read_record():
    assert check_abac_access_by_id(
        "xml_doctor",
        "xml_observation",
        "read",
        ENVIRONMENT,
        user_catalog=XML_TEST_USERS,
        record_catalog=XML_TEST_RECORDS,
    ) is True


def test_abac_xml_doctor_can_update_record():
    assert check_abac_access_by_id(
        "xml_doctor",
        "xml_observation",
        "update",
        ENVIRONMENT,
        user_catalog=XML_TEST_USERS,
        record_catalog=XML_TEST_RECORDS,
    ) is True


def test_abac_xml_nurse_can_read_record():
    assert check_abac_access_by_id(
        "xml_nurse",
        "xml_observation",
        "read",
        ENVIRONMENT,
        user_catalog=XML_TEST_USERS,
        record_catalog=XML_TEST_RECORDS,
    ) is True


def test_abac_xml_nurse_cannot_update_record():
    assert check_abac_access_by_id(
        "xml_nurse",
        "xml_observation",
        "update",
        ENVIRONMENT,
        user_catalog=XML_TEST_USERS,
        record_catalog=XML_TEST_RECORDS,
    ) is False


def test_abac_xml_patient_cannot_update_record():
    assert check_abac_access_by_id(
        "xml_patient",
        "xml_observation",
        "update",
        ENVIRONMENT,
        user_catalog=XML_TEST_USERS,
        record_catalog=XML_TEST_RECORDS,
    ) is False


def test_abac_xml_access_denied_outside_working_hours():
    outside_hours = {
        "access_time": "22:00",
        "purpose": "treatment",
    }

    assert check_abac_access_by_id(
        "xml_doctor",
        "xml_observation",
        "read",
        outside_hours,
        user_catalog=XML_TEST_USERS,
        record_catalog=XML_TEST_RECORDS,
    ) is False


def test_abac_xml_access_denied_for_wrong_purpose():
    wrong_purpose = {
        "access_time": "10:00",
        "purpose": "unknown",
    }

    assert check_abac_access_by_id(
        "xml_doctor",
        "xml_observation",
        "read",
        wrong_purpose,
        user_catalog=XML_TEST_USERS,
        record_catalog=XML_TEST_RECORDS,
    ) is False



# -------------------------------------------------------------
# ReBAC XML integration tests
# -------------------------------------------------------------

def test_rebac_xml_doctor_can_read_assigned_record():
    assert check_rebac_access(
        "xml_doctor",
        "read",
        "xml_observation",
        user_store=XML_TEST_USERS,
        relationship_store=XML_TEST_RELATIONSHIPS,
        record_store=XML_TEST_RECORDS,
    ) is True


def test_rebac_xml_doctor_can_update_assigned_record():
    assert check_rebac_access(
        "xml_doctor",
        "update",
        "xml_observation",
        user_store=XML_TEST_USERS,
        relationship_store=XML_TEST_RELATIONSHIPS,
        record_store=XML_TEST_RECORDS,
    ) is True


def test_rebac_xml_nurse_can_read_care_team_record():
    assert check_rebac_access(
        "xml_nurse",
        "read",
        "xml_observation",
        user_store=XML_TEST_USERS,
        relationship_store=XML_TEST_RELATIONSHIPS,
        record_store=XML_TEST_RECORDS,
    ) is True


def test_rebac_xml_nurse_cannot_update_record():
    assert check_rebac_access(
        "xml_nurse",
        "update",
        "xml_observation",
        user_store=XML_TEST_USERS,
        relationship_store=XML_TEST_RELATIONSHIPS,
        record_store=XML_TEST_RECORDS,
    ) is False


def test_rebac_xml_patient_can_read_own_record():
    assert check_rebac_access(
        "xml_patient",
        "read",
        "xml_observation",
        user_store=XML_TEST_USERS,
        relationship_store=XML_TEST_RELATIONSHIPS,
        record_store=XML_TEST_RECORDS,
    ) is True


def test_rebac_xml_patient_cannot_update_record():
    assert check_rebac_access(
        "xml_patient",
        "update",
        "xml_observation",
        user_store=XML_TEST_USERS,
        relationship_store=XML_TEST_RELATIONSHIPS,
        record_store=XML_TEST_RECORDS,
    ) is False


def test_rebac_xml_unassigned_doctor_is_denied():
    unassigned_users = {
        **XML_TEST_USERS,
        "xml_unassigned_doctor": {
            "role": "doctor",
            "patient_id": None,
        },
    }

    assert check_rebac_access(
        "xml_unassigned_doctor",
        "read",
        "xml_observation",
        user_store=unassigned_users,
        relationship_store=XML_TEST_RELATIONSHIPS,
        record_store=XML_TEST_RECORDS,
    ) is False


def test_rebac_xml_unknown_user_is_denied():
    assert check_rebac_access(
        "unknown_user",
        "read",
        "xml_observation",
        user_store=XML_TEST_USERS,
        relationship_store=XML_TEST_RELATIONSHIPS,
        record_store=XML_TEST_RECORDS,
    ) is False
