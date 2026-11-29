# Healthcare Cloud Access Control: Complete Project Documentation

**Degree Programme:** Master of Science (MSc) in Cyber Security  
**Project Title:** Access Controls for Cloud Data: Implementation & Analysis  
**Student Author:** Sreelakshmi  
**Development Environment:** macOS (Darwin), Python 3.15.2, Visual Studio Code, pytest 9.2.0  
**Project Directory:** `healthcare-cloud-security/`  
**Current Status:** RBAC, ABAC and ReBAC implementations completed and tested locally; FHIR XML resource loading and access-control integration verified; 86 automated pytest tests passing; comparative evaluation and five-run benchmarking completed. AWS cloud integration remains planned future work.

---

## 1. Executive Summary & Research Framework

Cloud storage architectures managing Electronic Protected Health Information (ePHI) face critical compliance and architectural challenges under regulations such as the Health Insurance Portability and Accountability Act (HIPAA) and the EU General Data Protection Regulation (GDPR). In cloud systems, authorization failures can result in Broken Object Level Authorization (BOLA / IDOR) vulnerabilities, unauthorized lateral movement, or over-privileged access.

This research project designs, implements, tests, and evaluates three principal access-control paradigms within a local Python healthcare prototype:
1. **Role-Based Access Control (RBAC):** Makes access decisions based on user roles and static permission assignments, augmented with patient-record ownership checks.
2. **Attribute-Based Access Control (ABAC):** Evaluates multi-dimensional policies incorporating user attributes, resource sensitivity, environmental access hours, and declared purpose of access.
3. **Relationship-Based Access Control (ReBAC):** Determines authorization based on explicit clinical care-team relationships between users and patients stored in Python dictionaries and lists.

### Core Research Questions
- **Research Question 1 (RQ1):** *How can RBAC, ABAC and ReBAC be implemented to ensure secure and authorised access to sensitive healthcare data in a cloud environment?*
- **Research Question 2 (RQ2):** *Which of the three access-control models provides the best balance of security, flexibility, complexity, and performance for protecting healthcare data in the cloud?*

> **Academic Prototype Disclaimer:** This system is an educational research prototype. It explores access-control concepts and principles aligned with regulatory frameworks such as HIPAA and GDPR, but does not constitute a certified production healthcare deployment. The prototype uses synthetic test identities and records; it does not authenticate live users or interface with a production hospital identity provider.

---

## 2. Project Directory Structure

```text
healthcare-cloud-security/
│
├── data/                               # Healthcare data files
│   └── xml/                            # FHIR XML resource files
│       ├── patients.xml                # Patient resource definitions
│       ├── observations.xml            # Clinical observation resources
│       ├── encounters.xml              # Clinical encounter resources
│       └── conditions.xml              # Medical condition resources
│
├── src/                                # Source implementation modules
│   ├── __init__.py                     # Package initializer
│   ├── access_control.py               # RBAC engine & patient ownership checks
│   ├── healthcare_data.py              # Synthetic users and record ownership metadata
│   ├── abac.py                         # ABAC engine (User/Resource/Action/Environment)
│   ├── rebac.py                        # ReBAC engine (Clinical assignments & Care teams)
│   ├── main.py                         # Basic environment verification script
│   ├── inspect_xml.py                  # Script to inspect XML tags and namespaces
│   ├── check_xml_links.py              # Script to verify FHIR resource cross-references
│   ├── xml_data_loader.py              # FHIR XML parser and reference validator
│   └── xml_access_data.py              # Synthetic test catalogues linking XML resources
│
├── tests/                              # Automated unit test suites (86 passing tests)
│   ├── test_access_control.py          # 19 tests: RBAC permissions, user lookup, BOLA defense
│   ├── test_abac.py                    # 20 tests: ABAC multi-attribute policies & fail-closed logic
│   ├── test_rebac.py                   # 20 tests: ReBAC assignments, care teams, & ownership
│   ├── test_xml_integration.py         # 8 tests: XML loading and cross-resource references
│   └── test_xml_access_control.py      # 19 tests: RBAC, ABAC, and ReBAC on XML-linked records
│
├── evaluation/                         # Step 4: Empirical comparative evaluation
│   ├── compare_models.py               # Automated benchmark script (10,000 iterations per scenario)
│   ├── evaluation_results.csv          # Actual measured latency and scenario decision data (6th run)
│   ├── benchmark_runs.txt              # Output log of five repeated benchmark runs
│   ├── evaluation_results.md           # Comprehensive academic evaluation report
│   └── README.md                       # Guide on running the evaluation suite
│
├── results/                            # Test evidence and visual documentation
│   ├── screenshots/                    # Execution capture images
│   └── final_evidence/                 # Verified test and benchmark evidence files
│       ├── pytest_results.txt          # Complete 86-test execution log
│       ├── evaluation_results.csv      # Exported scenario evaluation results
│       ├── benchmark_runs.txt          # Five-run benchmark logs
│       └── xml_integration_results.txt # XML integration test evidence
│
├── docs/                               # Project technical documentation
│   └── PROJECT_DOCUMENTATION.md        # This master documentation document
│
└── README.md                           # Project overview and quick-start guide
```

---

## 3. Environment Setup & Command Reference

### 3.1 Terminal Commands
All commands should be executed from the project root directory inside Visual Studio Code's integrated terminal:

```bash
# 1. Navigate to the project root directory
cd healthcare-cloud-security

# 2. Activate the virtual environment
source .venv/bin/activate
# (The terminal prompt will display `(.venv)` confirming activation)

# 3. Verify Python and pytest versions
python --version          # Python 3.15.2
pytest --version          # pytest 9.2.0

# 4. Run the entire automated test suite (all 86 tests)
python -m pytest -v

# 5. Run individual test suites
python -m pytest tests/test_access_control.py -v       # RBAC tests (19 passed)
python -m pytest tests/test_abac.py -v                 # ABAC tests (20 passed)
python -m pytest tests/test_rebac.py -v                # ReBAC tests (20 passed)
python -m pytest tests/test_xml_integration.py -v     # XML integration tests (8 passed)
python -m pytest tests/test_xml_access_control.py -v  # XML access-control tests (19 passed)

# 6. Execute the comparative evaluation program
python evaluation/compare_models.py

# 7. Deactivate the virtual environment when finished
deactivate
```

---

## 4. Manual Demonstration Commands

The access-control models can be demonstrated interactively from the terminal:

### 4.1 RBAC Demonstration
```bash
python -c "
import sys; sys.path.insert(0, 'src')
from access_control import check_access
print('--- RBAC DEMO ---')
print('Alice reads Alice (Own record):', check_access('patient_alice', 'read', 'record_001'))
print('Alice reads Bob (Cross-patient BOLA denied):', check_access('patient_alice', 'read', 'record_002'))
print('Nurse deletes record (Least privilege):', check_access('nurse_001', 'delete', 'record_001'))
print('Doctor reads record_001 (Assigned):', check_access('doctor_001', 'read', 'record_001'))
print('Doctor reads record_002 (RBAC limitation - unassigned):', check_access('doctor_001', 'read', 'record_002'))
"
```
**Expected Output:**
```text
--- RBAC DEMO ---
Alice reads Alice (Own record): True
Alice reads Bob (Cross-patient BOLA denied): False
Nurse deletes record (Least privilege): False
Doctor reads record_001 (Assigned): True
Doctor reads record_002 (RBAC limitation - unassigned): True
```

### 4.2 ABAC Demonstration
```bash
python -c "
import sys; sys.path.insert(0, 'src')
from abac import check_abac_access_by_id
print('--- ABAC DEMO ---')
env_valid = {'access_time': '10:00', 'purpose': 'treatment'}
env_night = {'access_time': '21:00', 'purpose': 'treatment'}
env_admin_treat = {'access_time': '10:00', 'purpose': 'treatment'}
env_admin_audit = {'access_time': '10:00', 'purpose': 'audit'}
print('Doctor assigned during working hours:', check_abac_access_by_id('doctor_001', 'record_001', 'read', env_valid))
print('Doctor outside permitted hours (21:00):', check_abac_access_by_id('doctor_001', 'record_001', 'read', env_night))
print('Doctor low clearance accessing restricted record:', check_abac_access_by_id('doctor_001', 'record_003_restricted', 'read', env_valid))
print('Admin accessing for treatment (Denied):', check_abac_access_by_id('admin_001', 'record_001', 'read', env_admin_treat))
print('Admin accessing for audit (Allowed):', check_abac_access_by_id('admin_001', 'record_001', 'read', env_admin_audit))
"
```
**Expected Output:**
```text
--- ABAC DEMO ---
Doctor assigned during working hours: True
Doctor outside permitted hours (21:00): False
Doctor low clearance accessing restricted record: False
Admin accessing for treatment (Denied): False
Admin accessing for audit (Allowed): True
```

### 4.3 ReBAC Demonstration
```bash
python -c "
import sys; sys.path.insert(0, 'src')
from rebac import check_rebac_access
print('--- ReBAC DEMO ---')
print('Assigned Doctor reads record_001:', check_rebac_access('doctor_001', 'read', 'record_001'))
print('Unassigned Doctor reads record_002 (Denied):', check_rebac_access('doctor_001', 'read', 'record_002'))
print('Care-team Nurse reads record_001:', check_rebac_access('nurse_001', 'read', 'record_001'))
print('Care-team Nurse updates record_001 (Denied):', check_rebac_access('nurse_001', 'update', 'record_001'))
print('Patient Alice reads own record:', check_rebac_access('patient_alice', 'read', 'record_001'))
print('Patient Alice reads Bob record (Denied):', check_rebac_access('patient_alice', 'read', 'record_002'))
"
```
**Expected Output:**
```text
--- ReBAC DEMO ---
Assigned Doctor reads record_001: True
Unassigned Doctor reads record_002 (Denied): False
Care-team Nurse reads record_001: True
Care-team Nurse updates record_001 (Denied): False
Patient Alice reads own record: True
Patient Alice reads Bob record (Denied): False
```

---

## 5. Architectural Design & Security Principles

```
                                  [ Client Access Request ]
                               (User ID, Action, Resource ID)
                                             |
                                             v
               +-----------------------------------------------------------+
               |               Policy Enforcement Point (PEP)              |
               +-----------------------------------------------------------+
                                             |
                 +---------------------------+---------------------------+
                 |                           |                           |
                 v                           v                           v
     +-----------------------+   +-----------------------+   +-----------------------+
     |      Model 1: RBAC    |   |     Model 2: ABAC     |   |     Model 3: ReBAC    |
     | (src/access_control)  |   |     (src/abac.py)     |   |    (src/rebac.py)     |
     +-----------------------+   +-----------------------+   +-----------------------+
     | • Role Permissions    |   | • User Attributes     |   | • Clinical Relations  |
     | • Table Lookup        |   | • Resource Sensitivity|   | • Doctor Assignments  |
     | • Patient Ownership   |   | • Time (08:00-18:00)  |   | • Care Team Membership|
     |                       |   | • Purpose (Treat/Audit|   | • Ownership Edges     |
     +-----------------------+   +-----------------------+   +-----------------------+
                 |                           |                           |
                 +---------------------------+---------------------------+
                                             |
                                             v
                               [ Decision: ALLOW / DENY ]
```

### Core Security Design Pillars
1. **Fail-Closed Security (Default-Deny):** In every module, missing attributes, unrecognised roles, invalid timestamps, unassigned relationships, or unhandled exceptions result in an immediate access denial (`return False`).
2. **Principle of Least Privilege:** Users receive permissions appropriate to their roles and relationships. Nurses cannot update clinical records; patients can only read their own records; administrators can only read records when the declared purpose is `audit`.
3. **Defense Against Broken Object Level Authorization (BOLA / IDOR):**
   - In RBAC, patient ownership checks prevent patients from reading other patients' records, but RBAC does not restrict doctors to assigned patients.
   - In ABAC, BOLA is prevented by validating the patient's ID against the doctor's assigned patient list and department.
   - In ReBAC, BOLA is prevented by verifying that an explicit clinical assignment or care-team relationship exists between the practitioner and the patient.
4. **Simulated Authentication:** The prototype simulates authentication through trusted in-memory registries. Implementing cryptographic identity validation (such as OAuth 2.0 or OpenID Connect) is reserved for future cloud integration work.

---

## 6. In-Depth Model Specifications & Code Walkthrough

### 6.1 Synthetic Data Foundation (`src/healthcare_data.py`)
Defines the authoritative synthetic test registry:
- **Test Users (`TEST_USERS`):**
  - `doctor_001`: role = `doctor`
  - `nurse_001`: role = `nurse`
  - `admin_001`: role = `admin`
  - `patient_alice`: role = `patient`, patient_id = `patient_001`
  - `patient_bob`: role = `patient`, patient_id = `patient_002`
- **Synthetic Records (`SYNTHETIC_RECORDS`):**
  - `record_001`: owner_patient_id = `patient_001`
  - `record_002`: owner_patient_id = `patient_002`

---

### 6.2 Model 1: Role-Based Access Control (RBAC - `src/access_control.py`)
- **Mechanism:** Evaluates role permissions via `ROLE_PERMISSIONS`:
  ```python
  ROLE_PERMISSIONS = {
      "doctor": {"read", "update"},
      "nurse": {"read"},
      "admin": {"read", "upload", "delete"},
      "patient": {"read"},
  }
  ```
- **Patient Ownership Check:** If `role == "patient"`, access is granted only if `user["patient_id"] == record["owner_patient_id"]`.
- **Architectural Limitations Documented:**
  1. **Unassigned Doctor Access (Scenario 2):** RBAC grants doctors broad `read` and `update` permissions across all patient records in the hospital without verifying clinical assignment.
  2. **Blanket Administrator Access (Scenario 8):** RBAC admin permissions do not evaluate the declared access purpose, granting read access regardless of clinical or audit context.

---

### 6.3 Model 2: Attribute-Based Access Control (ABAC - `src/abac.py`)
- **Mechanism:** Evaluates four attribute dimensions:
  1. **User Attributes:** `role`, `department`, `assigned_patient_ids` (list/set), `clearance_level` (Levels 1–4).
  2. **Resource Attributes:** `patient_id`, `department`, `sensitivity_level` (Levels 1–4).
  3. **Action Attributes:** `read` or `update`.
  4. **Environmental Attributes:** `access_time` (enforces 08:00–18:00 permitted window), `purpose` (`treatment` or `audit`).
- **Policy Rules:**
  - **Rule 1 (Doctor):** Can read or update only if belonging to the same department, assigned to that patient, and accessing for `treatment`.
  - **Rule 2 (Nurse):** Can read only if belonging to the same department, assigned to that patient, and accessing for `treatment`. Cannot update.
  - **Rule 3 (Patient):** Can read only their own healthcare record for `treatment`.
  - **Rule 4 (Administrator):** Can read records only for an `audit` purpose.
  - **Rule 5 (Sensitivity vs Clearance):** Access is denied if user `clearance_level` < record `sensitivity_level`.
  - **Rule 6 (Working Hours):** Access is permitted only between 08:00 and 18:00.
  - **Rule 7 (Fail-Closed):** Any missing, invalid, or unmatched attribute results in access denial.

---

### 6.4 Model 3: Relationship-Based Access Control (ReBAC - `src/rebac.py`)
- **Mechanism:** Evaluates relationships between healthcare professionals and patients stored in Python dictionaries and lists (`SYNTHETIC_RELATIONSHIPS`):
  ```python
  SYNTHETIC_RELATIONSHIPS = {
      "patient_001": {
          "doctor_ids": ["doctor_001"],
          "nurse_ids": ["nurse_001"],
      },
      "patient_002": {
          "doctor_ids": [],
          "nurse_ids": ["nurse_001"],
      },
  }
  ```
- **Policy Rules:**
  - **Doctor Relationship:** An assigned doctor (`doctor_id in doctor_ids`) can read and update the patient's record. Unassigned doctors are denied.
  - **Nurse Relationship:** A care-team nurse (`nurse_id in nurse_ids`) can read the patient's record. Nurses cannot update records.
  - **Patient Relationship:** A patient can read only their own record (`user["patient_id"] == patient_id`).
  - **Unknown / Unassigned Users:** Denied by default (fail-closed).
- **Implementation Note:** Relationships are stored in in-memory Python dictionaries and lists. The prototype does not use a dedicated graph database service. Checking membership in a Python list runs in linear $O(N)$ time, where $N$ is the number of practitioners assigned to that patient.

---

### 6.5 XML Resource Integration (`src/xml_data_loader.py` & `src/xml_access_data.py`)
- **FHIR XML Loading (`xml_data_loader.py`):** Parses four clinical XML files in `data/xml/` (`patients.xml`, `observations.xml`, `encounters.xml`, `conditions.xml`), extracting resource identifiers and validating cross-resource patient references.
- **XML Access-Control Integration (`xml_access_data.py`):** Defines synthetic test users, records, and relationships linked to the XML resources (e.g. `xml_observation`, `xml_encounter`, `xml_condition`) for testing RBAC, ABAC, and ReBAC.
- **Important Distinction:** Clinical identifiers and references originate from the FHIR XML resources, but access-control policy attributes (such as department and sensitivity levels) are synthetic test assumptions defined in `xml_access_data.py`, not values extracted directly from the XML files.

---

## 7. Testing & Verification Matrix (86 Passing Tests)

The automated test suite consists of **86 tests** passing in `0.03s`, verified in `results/final_evidence/pytest_results.txt`:

| Test Suite File | Test Count | Key Test Cases & Coverage |
| :--- | :---: | :--- |
| `tests/test_access_control.py` | **19** | Trusted-user registry lookup, unknown user rejection, role permission boundaries, patient ownership verification (BOLA defense), None/whitespace/empty input handling, case-insensitive action normalization. |
| `tests/test_abac.py` | **20** | Authorised doctor read/update, unassigned doctor denied, wrong department denied, patient own-record vs cross-patient access, clearance vs sensitivity enforcement, access before 08:00 and after 18:00 denied, exact boundary times (08:00/18:00), nurse update denied, admin audit purpose requirement, fail-closed missing attribute handling. |
| `tests/test_rebac.py` | **20** | Assigned doctor read/update, unassigned doctor read/update denied, care-team nurse read allowed, care-team nurse update denied, unassigned nurse denied, patient ownership checks, unknown doctor/patient denied, missing patient relationship denied, None/invalid input fail-closed checks, target resolution. |
| `tests/test_xml_access_control.py` | **19** | RBAC, ABAC, and ReBAC access-control tests using XML-linked healthcare records; patient, doctor, and nurse permissions; unauthorized action denial; unassigned doctor and unknown-user denial. |
| `tests/test_xml_integration.py` | **8** | FHIR XML resource loading, identifier extraction, patient reference validation, and Observation–Encounter reference consistency. |
| **Total** | **86** | **All 86 Passed in 0.03s (100% Success Rate)** |

---

## 8. Empirical Comparative Evaluation & Benchmarks

The comparative evaluation was conducted using `evaluation/compare_models.py`, executing **10,000 iterations** per scenario following **500 warm-up cycles** with Python's monotonic `time.perf_counter()` clock.

### 8.1 Latest Individual Scenario Evaluation Table (Sixth Run)
The table below presents the actual measurements recorded during the latest individual scenario evaluation (exported to `evaluation/evaluation_results.csv`):

| Scenario Description | RBAC Decision | RBAC Latency ($\mu\text{s}$) | ABAC Decision | ABAC Latency ($\mu\text{s}$) | ReBAC Decision | ReBAC Latency ($\mu\text{s}$) |
|:---|:---:|---:|:---:|---:|:---:|---:|
| **1. Assigned doctor reads patient record** | ALLOWED | 0.382 | ALLOWED | 1.424 | ALLOWED | 0.501 |
| **2. Unassigned doctor attempts access** | ALLOWED | 0.339 | DENIED | 1.258 | DENIED | 0.416 |
| **3. Assigned nurse reads patient record** | ALLOWED | 0.311 | ALLOWED | 1.199 | ALLOWED | 0.441 |
| **4. Nurse attempts update** | DENIED | 0.302 | DENIED | 0.843 | DENIED | 0.291 |
| **5. Patient reads own record** | ALLOWED | 0.338 | ALLOWED | 0.944 | ALLOWED | 0.337 |
| **6. Patient attempts cross-patient access** | DENIED | 0.345 | DENIED | 0.946 | DENIED | 0.353 |
| **7. Insufficient security clearance** | N/A | N/A | DENIED | 0.662 | N/A | N/A |
| **8. Administrator without audit purpose** | ALLOWED | 0.312 | DENIED | 0.865 | DENIED | 0.281 |

*Note: The individual scenario measurements above derive from a separate sixth execution of `evaluation/compare_models.py`. They represent scenario-specific measurements and should not be confused with the multi-run benchmark averages below.*

### 8.2 Five-Run Benchmark Averages
To reduce timing noise, five repeated benchmark runs were conducted and logged in `evaluation/benchmark_runs.txt`. The computed average decision latencies across all five runs are:

- **RBAC:** **0.3196 $\mu\text{s}$** ($0.00032\text{ ms}$)
- **ReBAC:** **0.3758 $\mu\text{s}$** ($0.00038\text{ ms}$)
- **ABAC:** **0.9900 $\mu\text{s}$** ($0.00099\text{ ms}$)

```
Five-Run Average Latency Comparison:
RBAC  [████████] 0.3196 μs
ReBAC [█████████] 0.3758 μs
ABAC  [█████████████████████████] 0.9900 μs
```

---

## 9. Comprehensive Comparison Matrix

| Evaluation Dimension | RBAC (`access_control.py`) | ABAC (`abac.py`) | ReBAC (`rebac.py`) |
| :--- | :--- | :--- | :--- |
| **Authorization Basis** | Static user roles and permissions with patient ownership checks. | Multi-attribute policies (user, resource, action, environment). | Clinical care-team relationships stored in Python dictionaries/lists. |
| **Clinical Granularity** | Coarse-grained: doctors possess hospital-wide read access (Scenario 2 limitation). | Fine-grained: verifies department, patient assignment, and clearance. | Targeted: restricted strictly to assigned care-team members. |
| **BOLA / IDOR Defense** | Enforces patient ownership, but does not check doctor assignment. | High: verifies patient assignment and department matching. | High: verifies explicit relationship edges between practitioner and patient. |
| **Contextual Awareness** | None: ignores time of day and declared access purpose. | High: enforces permitted hours (08:00–18:00) and purpose (`treatment`/`audit`). | None: evaluates relationship existence rather than environmental context. |
| **Data Sensitivity** | Not evaluated: all records are treated uniformly. | High: compares user clearance against record sensitivity (Levels 1–4). | Not evaluated: models care relationships rather than clearance levels. |
| **Administrative Flexibility** | Low: accommodating clinical specialities leads to role explosion. | High: access rules can be refined by adding attributes without altering roles. | High: clinical reassignments require updating relationship lists only. |
| **Implementation Complexity** | Low: role-to-permission dictionary lookup table. | Higher: multi-attribute parsing, validation logic, and policy coordination. | Moderate: relationship lists and dictionaries; requires relationship tracking. |
| **Performance Overhead** | Lowest (0.3196 $\mu\text{s}$ 5-run average). | Highest (0.9900 $\mu\text{s}$ 5-run average; ~3.1x slower than RBAC). | Near-RBAC (0.3758 $\mu\text{s}$ 5-run average; just 0.0562 $\mu\text{s}$ over RBAC). |
| **Algorithmic Lookup Scaling** | In-memory dictionary/set lookup: average $O(1)$. | Multiple policy condition checks: $O(K)$ where $K$ is predicate count. | Dictionary lookup: $O(1)$; list membership check: $O(N)$ where $N$ is list length. |

---

## 10. Academic Dissertation Integration (Answering RQ1 & RQ2)

### Answering Research Question 1 (Implementation):
*How can RBAC, ABAC and ReBAC be implemented to ensure secure and authorised access to sensitive healthcare data in a cloud environment?*

The implementation evidence demonstrates that:
1. **RBAC** provides a simple, computationally efficient baseline mechanism ($0.3196\text{ }\mu\text{s}$ average latency). However, role-based authorization alone is insufficient for clinical staff because it does not distinguish between assigned and unassigned patients, permitting unassigned doctor access in Scenario 2.
2. **ABAC** successfully implements multi-attribute Policy Decision Points ($0.9900\text{ }\mu\text{s}$ average latency), enforcing regulatory principles such as "minimum necessary" access by validating data sensitivity, access hours, and declared purpose.
3. **ReBAC** naturally captures collaborative clinical workflows ($0.3758\text{ }\mu\text{s}$ average latency), enforcing care-team boundaries to eliminate unassigned staff access without causing role explosion.

### Answering Research Question 2 (Comparative Balance):
*Which of the three access-control models provides the best balance of security, flexibility, complexity, and performance for protecting healthcare data in the cloud?*

No single access-control model is optimal in isolation:
- **RBAC** offers superior performance and simplicity, but lacks clinical assignment granularity.
- **ABAC** offers superior policy expressiveness and context governance, but incurs higher computational latency and policy management complexity.
- **ReBAC** strikes an effective operational balance between low decision latency and precise entity-to-entity relationship scoping.

### Proposed Future Improvement: Hybrid Architecture
As a conceptual recommendation for cloud healthcare architectures, organizations could explore a **Hybrid ABAC and ReBAC Model**:
- **Primary Authorization Gate (ReBAC):** Evaluates care-team relationships to verify that the practitioner is assigned to the patient.
- **Contextual Governance Layer (ABAC):** Evaluates environmental attributes (permitted shift hours, declared access purpose) and security clearance levels.

*Note: This hybrid model is a proposed architectural recommendation arising from this evaluation; it has not been implemented or evaluated in the current prototype.*

---

## 11. Security Limitations & Academic Notes

1. **Local Prototype Execution vs Cloud Latency:** All measured microsecond latencies reflect in-memory Python operations. When deployed to AWS cloud storage, network latency (HTTP REST calls to S3 or DynamoDB taking 5–50 ms) will dominate over in-memory decision time.
2. **Simulated Authentication:** The local test registry simulates trusted users but does not perform cryptographic identity validation. In a production cloud system, authenticated user identities must be established via OpenID Connect (OIDC) or OAuth 2.0 JSON Web Tokens (JWT).
3. **Synthetic Data Boundaries:** Tests are restricted to synthetic records and sample FHIR XML resources. No actual patient data has been accessed, stored, or processed.
4. **No Active Cloud Infrastructure:** AWS integration (Amazon S3 private storage, AWS IAM policies, Python `boto3`) has not yet been implemented and represents proposed future work.
5. **No Large-Scale Concurrent Testing:** Performance was evaluated sequentially on single-decision execution rather than multi-threaded or distributed concurrent load testing.
6. **Regulatory Compliance Status:** The prototype explores access-control concepts relevant to HIPAA and GDPR principles, but is not certified as compliant with any healthcare regulatory standard.

---

## 12. Cloud Integration Roadmap (Next Steps)

- [x] **Phase 1-3:** RBAC, ABAC, and ReBAC implementation and unit testing (59 tests).
- [x] **Phase 4:** FHIR XML resource integration and XML access-control testing (27 tests; 86 tests total).
- [x] **Phase 5:** Comparative evaluation, five-run benchmarking, and documentation.
- [ ] **Phase 6 (Upcoming):** AWS S3 private storage bucket design and healthcare record ingestion.
- [ ] **Phase 7 (Upcoming):** AWS IAM policy configuration and Python `boto3` cloud integration.
- [ ] **Phase 8 (Final):** Cloud evaluation, security verification, and final dissertation submission.
