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

The comparative evaluation was conducted using `evaluation/compare_models.py`. Each test scenario was executed for **10,000 iterations** following **500 warm-up cycles** performed prior to measurement, using Python's high-resolution monotonic timer `time.perf_counter()`.

All measurements reported in this section represent local, in-memory Python execution times on a single workstation. They do not represent AWS or cloud deployment performance, which was not measured in this stage and would require separate cloud-based testing.

### 8.1 Methodological Distinction: Scenario Evaluation vs. Five-Run Averages
To ensure scientific rigor, this evaluation distinguishes between two complementary sets of measurements:
1. **Latest Individual Scenario Evaluation (Sixth Execution):** Captures individual authorization decision outcomes and specific per-scenario execution latencies from a single benchmark execution (recorded in `evaluation/evaluation_results.csv`).
2. **Five-Run Benchmark Averages:** Measures overall model decision latency across five independent, repeated benchmark executions of 10,000 iterations each (recorded in `evaluation/benchmark_runs.txt`), allowing performance variation across runs to be observed.

---

### 8.2 Latest Individual Scenario Evaluation Table (Sixth Run)

The table below presents the verified decisions and latency measurements recorded during the latest individual scenario run:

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

*Table 8.1: Scenario-specific evaluation decisions and execution latency in microseconds ($\mu\text{s}$) from `evaluation/evaluation_results.csv`.*

---

### 8.3 Five-Run Benchmark Results & Averages

To evaluate overall baseline computational performance across repeated executions, five separate benchmark runs were conducted and logged in `evaluation/benchmark_runs.txt`:

| Benchmark Execution | RBAC Average Latency ($\mu\text{s}$) | ABAC Average Latency ($\mu\text{s}$) | ReBAC Average Latency ($\mu\text{s}$) |
|:---|:---:|:---:|:---:|
| **Run 1** | 0.316 | 0.992 | 0.376 |
| **Run 2** | 0.320 | 0.977 | 0.374 |
| **Run 3** | 0.319 | 0.988 | 0.374 |
| **Run 4** | 0.320 | 0.992 | 0.379 |
| **Run 5** | 0.323 | 1.001 | 0.376 |
| **Five-Run Mean Average** | **0.3196 $\mu\text{s}$** ($0.00032\text{ ms}$) | **0.9900 $\mu\text{s}$** ($0.00099\text{ ms}$) | **0.3758 $\mu\text{s}$** ($0.00038\text{ ms}$) |

*Table 8.2: Multi-run benchmark results across five repeated runs from `evaluation/benchmark_runs.txt`.*

```
Five-Run Average Latency Comparison:
RBAC  [████████] 0.3196 μs
ReBAC [█████████] 0.3758 μs
ABAC  [█████████████████████████] 0.9900 μs
```

---

### 8.4 Technical Interpretation of Decisions and Performance

#### 1. Role-Based Access Control (RBAC) Interpretation
- **Performance Characteristics:** RBAC achieved the lowest five-run average latency (**0.3196 $\mu\text{s}$**). In `src/access_control.py`, `ROLE_PERMISSIONS` maps role names to sets of permitted actions. Authorization is evaluated via an average-case $O(1)$ dictionary lookup to retrieve the role's allowed actions, followed by an average-case $O(1)$ set membership check (`action in allowed_actions`).
- **Policy Enforcement Strengths:** RBAC successfully enforces patient ownership checks in Scenario 5 (Alice reads her own record: `ALLOWED`) and Scenario 6 (Alice attempts to read Bob's record: `DENIED`). It also enforces least privilege for nurses in Scenario 4 (Nurse cannot update: `DENIED`).
- **Demonstrated Policy Limitations:**
  - **Scenario 2 (Unassigned Doctor Access):** RBAC allows `doctor_001` to read `record_002` (belonging to unassigned `patient_002`). Because traditional RBAC only checks whether the user possesses the `doctor` role, it grants broad, hospital-wide read permissions and does not evaluate patient-specific clinical assignment.
  - **Scenario 8 (Blanket Administrator Access):** RBAC grants administrators unconditional read access, as the role permissions do not check the declared context or purpose of access.

#### 2. Attribute-Based Access Control (ABAC) Interpretation
- **Performance Characteristics:** ABAC exhibited the highest five-run average latency (**0.9900 $\mu\text{s}$**), running approximately 3.10 times slower than RBAC. This overhead is consistent with the additional policy-condition checks performed by ABAC, which sequentially evaluates:
  1. Parsing and validating time strings against the permitted 08:00–18:00 window.
  2. Comparing numeric user clearance levels against record sensitivity levels.
  3. Validating clinical department string equality.
  4. Performing linear membership checks over assigned patient ID lists.
  5. Enforcing access purpose string validation (`treatment` vs `audit`).
- **Policy Enforcement Strengths:** ABAC addresses the specific limitations demonstrated by RBAC in the tested scenarios. It denied unassigned doctor access in Scenario 2, enforced sensitivity clearance in Scenario 7 (`DENIED` because Clearance 2 < Sensitivity 3), and enforced purpose-based administrative restrictions in Scenario 8 (`DENIED` because the administrator declared `treatment` rather than `audit`).

#### 3. Relationship-Based Access Control (ReBAC) Interpretation
- **Performance Characteristics:** ReBAC achieved near-RBAC execution speed (**0.3758 $\mu\text{s}$** five-run average), adding only **0.0562 $\mu\text{s}$** of latency over RBAC.
- **Data Structure Implementation:** In this prototype, relationships are stored in in-memory Python dictionaries and lists (`SYNTHETIC_RELATIONSHIPS`). Accessing the patient's relationship record is an average-case $O(1)$ dictionary lookup, while verifying whether a practitioner is assigned (`doctor_id in doctor_ids`) is an $O(N)$ linear list membership check, where $N$ is the number of practitioners assigned to that patient.
- **Policy Enforcement Strengths:** In the tested scenarios, ReBAC denied the unassigned doctor access attempt in Scenario 2 (`DENIED`) by verifying direct clinical relationship edges. It also restricted nurses to read-only access within their assigned care teams in Scenario 4 (`DENIED`).
- **Model Boundaries & Divergent Rationale:**
  - **Scenario 7 (N/A):** ReBAC does not model clearance levels or data sensitivity; hence Scenario 7 is not applicable.
  - **Scenario 8 (Differing Denial Rationale):** While ABAC denied Scenario 8 because the administrator declared an unauthorized purpose, ReBAC denied it because the administrator possesses no clinical care-team relationship with the patient, triggering default-deny (fail-closed) behavior.

---

### 8.5 Local Prototype Testing Disclaimer
All latency measurements reported above were collected in a controlled, local Python 3.15 environment using in-memory data structures. They isolate internal algorithmic decision speed within the prototype. Actual cloud performance (such as deploying with AWS S3 private storage and IAM authorization) was not measured in this stage and would require separate testing to assess the impact of network transit, authentication mechanisms, and cloud service latency.

---

## 9. Comprehensive Comparison Matrix

| Evaluation Dimension | RBAC (`src/access_control.py`) | ABAC (`src/abac.py`) | ReBAC (`src/rebac.py`) |
| :--- | :--- | :--- | :--- |
| **Authorization Basis** | Role-to-permission mapping with patient ownership verification for patient accounts. | Multi-attribute policy evaluation across user, resource, action, and environment attributes. | Direct clinical care-team relationships stored in in-memory Python dictionaries and lists. |
| **Evaluated Attributes / Criteria** | • User role (`doctor`, `nurse`, `admin`, `patient`)<br>• Permitted actions per role<br>• Patient ownership (`patient_id == owner_patient_id`) | • **User:** `role`, `department`, `assigned_patient_ids`, `clearance_level` (1–4)<br>• **Resource:** `patient_id`, `department`, `sensitivity_level` (1–4)<br>• **Action:** `read`, `update`<br>• **Environment:** `access_time` (08:00–18:00), `purpose` (`treatment`, `audit`) | • User role and identity<br>• Doctor assignment (`doctor_ids` list)<br>• Nurse care-team membership (`nurse_ids` list)<br>• Patient self-ownership (`patient_id`) |
| **Clinical Access Scope** | Evaluates role permissions (`ROLE_PERMISSIONS`) and patient ownership for patient accounts (`user["patient_id"] == record["owner_patient_id"]`). It does not verify doctor-patient clinical assignment, allowing any doctor to read or update any existing patient record in the tested scenarios. | Evaluates permitted operational actions and security clearance level across all requests. For clinical roles (`doctor` and `nurse`), it enforces matching department and verified patient assignment in `assigned_patient_ids`; for patient accounts, it verifies self-ownership; for administrator accounts, it restricts access to audit purposes. | Evaluates direct practitioner assignment in patient relationship lists; access is limited to assigned doctors and care-team nurses. |
| **Staff Assignment Verification** | **Not evaluated:** Verifies patient ownership for patient roles, but does not evaluate whether a clinical practitioner is assigned to the requested patient record (permits unassigned doctor access in Scenario 2). | **Enforced:** Verifies that the target patient ID is present in the practitioner's `assigned_patient_ids` list. | **Enforced:** Verifies that the practitioner ID is present in the patient's `doctor_ids` or `nurse_ids` relationship list. |
| **Operational Action Controls** | Doctors: `read`, `update`<br>Nurses: `read`<br>Admins: `read`, `upload`, `delete`<br>Patients: `read` (own records only) | Doctors: `read`, `update`<br>Nurses: `read` only<br>Admins: `read` only (`audit` purpose)<br>Patients: `read` only (own records) | Doctors: `read`, `update` (if assigned)<br>Nurses: `read` only (update denied even if in care team)<br>Patients: `read` only (own records) |
| **Contextual & Environmental Awareness** | **Not evaluated:** Does not evaluate environmental context; decisions depend solely on role permissions and patient ownership. | **Enforced:** Restricts access to permitted working hours (08:00–18:00) and verifies declared access purpose (`treatment` vs `audit`). | **Not evaluated:** Does not evaluate environmental context; decisions depend on care-team relationship mappings. |
| **Data Sensitivity & Clearance** | **Not evaluated:** Does not evaluate user security clearance or record sensitivity levels; access decisions depend on role permissions and patient ownership. | **Enforced:** Compares user clearance level against record sensitivity (Levels 1–4; requires clearance $\ge$ sensitivity). | **Not evaluated:** Does not evaluate user security clearance or record sensitivity levels; access decisions depend on care-team relationship mappings. |
| **Administrative Management** | Requires creating new role definitions when specialized permissions are needed; role counts grow if distinct clinical subspecialties or teams require differentiated access. | Allows refining access decisions by modifying attribute rules or values without introducing new role identifiers. | Requires updating patient-practitioner entries within the relationship store when clinical assignments change. |
| **Underlying Data Structures** | In-memory Python dictionaries (`TEST_USERS`, `SYNTHETIC_RECORDS`) and sets (`ROLE_PERMISSIONS`). | In-memory Python dictionaries with helper functions for attribute extraction, time parsing, and level mapping. | In-memory Python dictionaries and nested lists (`SYNTHETIC_RELATIONSHIPS`). **Not a graph database.** |
| **Algorithmic Complexity (Theoretical)** | Average-case $O(1)$ dictionary lookup and average-case $O(1)$ set membership check. | Simplified theoretical model: $O(K)$, where $K$ represents the number of policy conditions evaluated across user, resource, action, and environmental attributes (not an empirical benchmark). | Average-case $O(1)$ dictionary lookup for patient relationship mapping, and linear $O(N)$ scan to verify practitioner presence, where $N$ is the number of entries scanned in the relevant practitioner relationship list. |
| **Benchmarked Latency (Five-Run Averages)** | **0.3196 $\mu\text{s}$** (Lowest measured decision latency across five benchmark runs). | **0.9900 $\mu\text{s}$** (Higher measured decision latency across five benchmark runs; ~3.10x slower than RBAC). | **0.3758 $\mu\text{s}$** (Second lowest measured decision latency across five benchmark runs; only 0.0562 $\mu\text{s}$ over RBAC). |
| **Scenario 7 Handling (Clearance Check)** | **N/A:** Model does not incorporate clearance or sensitivity attributes. | **DENIED (0.662 $\mu\text{s}$ in sixth evaluation run):** Clearance Level 2 is lower than Record Sensitivity Level 3. | **N/A:** Model does not incorporate clearance or sensitivity attributes. |
| **Scenario 8 Handling (Admin Access)** | **ALLOWED (0.312 $\mu\text{s}$ in sixth evaluation run):** Admin role includes read permission in `ROLE_PERMISSIONS`; declared purpose is not evaluated. | **DENIED (0.865 $\mu\text{s}$ in sixth evaluation run):** Access was denied because the administrator declared `purpose="treatment"`, violating the policy requirement that administrator access is permitted only for `purpose="audit"`. | **DENIED (0.281 $\mu\text{s}$ in sixth evaluation run):** In the tested scenario, access was denied because the administrator identifier (`admin_001`) was not present in the patient's care-team relationship lists (`doctor_ids` or `nurse_ids`). |

### 9.1 Comparative Analysis & Architectural Trade-offs

The empirical evaluation and implementation analysis reveal distinct trade-offs across the three models:

1. **Role-Based Access Control (RBAC):**
   - **Characteristics:** Achieved the lowest measured five-run average latency ($0.3196\text{ }\mu\text{s}$) with minimal implementation complexity via dictionary lookups and set operations.
   - **Trade-offs:** RBAC checks role permissions and patient ownership for patient accounts, but does not verify doctor-patient clinical assignment. Consequently, any registered doctor can read or update any existing patient record in the tested scenarios. Managing fine-grained clinical relationships solely through roles requires creating specialized roles, which increases administrative overhead.

2. **Attribute-Based Access Control (ABAC):**
   - **Characteristics:** In this particular prototype, ABAC evaluates the widest range of attributes, checking user department, clinical assignment, clearance level, record sensitivity, permitted hours (08:00–18:00), and declared access purpose (`treatment` vs `audit`).
   - **Trade-offs:** Measured the highest five-run average latency ($0.9900\text{ }\mu\text{s}$; ~3.10x the RBAC average). This higher measured latency is consistent with evaluating multiple policy conditions (attribute extraction, time parsing, clearance comparison, department check, assignment verification, and purpose validation). In a theoretical model, evaluation complexity can be represented as $O(K)$, where $K$ is the number of policy conditions evaluated.

3. **Relationship-Based Access Control (ReBAC):**
   - **Characteristics:** Scopes access directly to assigned doctors (read/update) and care-team nurses (restricted strictly to read-only). Denied unassigned practitioner access in the tested scenarios while maintaining decision latency close to RBAC ($0.3758\text{ }\mu\text{s}$ five-run average; only $+0.0562\text{ }\mu\text{s}$ over RBAC).
   - **Trade-offs:** In the tested scenarios, practitioner assignment checks require a linear $O(N)$ scan over assigned practitioner lists, where $N$ is the number of entries scanned in the relevant relationship list. In this prototype, ReBAC does not evaluate environmental attributes (such as shift hours or declared purpose) or data clearance levels. Furthermore, in Scenario 8, admin access was denied specifically because the administrator identifier was not present in the patient's care-team relationship lists, rather than through an administrative role policy.

### 9.2 Distinction Between Implemented Features and Proposed Future Improvements

To maintain rigorous academic integrity, this evaluation clearly distinguishes between mechanisms verified in the prototype and conceptual extensions proposed for future research:

- **Implemented Prototype Mechanisms (Verified):**
  - In-memory Python 3.15 implementations (`access_control.py`, `abac.py`, `rebac.py`).
  - Access decisions evaluated using in-memory Python dictionaries, lists, and sets.
  - Automated verification via 86 pytest unit and integration tests across 5 test suites.
  - Empirical benchmarking across 8 healthcare access scenarios (10,000 iterations and 500 warm-up cycles per scenario across 5 repeated benchmark runs).
- **Proposed Future Improvements (Not Implemented in Prototype):**
  - **Graph Database Storage:** Deploying dedicated graph databases (such as Neo4j or Amazon Neptune) or Zanzibar-style relationship engines for large-scale ReBAC relationship traversal.
  - **Distributed Policy Decision Points (PDP/PEP):** Decoupling policy evaluation into dedicated cloud authorization services or XACML/ALFA engines.
  - **Cryptographic Identity Management:** Enforcing identity authentication via OpenID Connect (OIDC) or OAuth 2.0 JSON Web Tokens (JWT) rather than trusted user lookup dictionaries.
  - **Cloud Infrastructure Integration:** Storing encrypted healthcare records in private AWS S3 buckets with AWS IAM policy enforcement and Python `boto3` integration.
  - **Hybrid ReBAC + ABAC Architecture:** Combining ReBAC care-team assignment verification as a primary gate with ABAC contextual and sensitivity governance.

---

## 10. Academic Dissertation Integration (Answering RQ1 & RQ2)

This section synthesizes the experimental findings and implementation analysis to address the two primary Research Questions framing this dissertation.

---

### 10.1 Answering Research Question 1 (Implementation)
> **RQ1:** *How can RBAC, ABAC and ReBAC be implemented to ensure secure and authorised access to sensitive healthcare data in a cloud environment?*

In this research phase, the three access-control models were implemented, tested, and verified at the logical and algorithmic decision layer within a local Python 3.15 prototype, using synthetic patient records and FHIR XML resources:

1. **Role-Based Access Control (RBAC):**
   - **Implementation Mechanism:** Implemented in `src/access_control.py` using dictionary lookups (`TEST_USERS`) and set-based permission mapping (`ROLE_PERMISSIONS`), augmented with patient record ownership verification (`user["patient_id"] == record["owner_patient_id"]`) for patient roles.
   - **Implementation Findings:** RBAC provides a computationally straightforward baseline mechanism with the lowest measured decision latency in this prototype. However, role-based authorization alone does not evaluate doctor-patient clinical assignments, permitting unassigned doctors to access patient records in the tested scenarios (Scenario 2).

2. **Attribute-Based Access Control (ABAC):**
   - **Implementation Mechanism:** Implemented in `src/abac.py` as an in-memory policy-evaluation function that evaluates four attribute dimensions: user attributes (`role`, `department`, `assigned_patient_ids`, `clearance_level`), resource attributes (`patient_id`, `department`, `sensitivity_level`), action (`read`, `update`), and environmental attributes (`access_time`, `purpose`).
   - **Implementation Findings:** In the tested scenarios, ABAC denied all requests that violated its defined policy rules. It demonstrated the concept of least privilege in synthetic scenarios by restricting nurses to read-only access, limiting administrators to read-only access for audit purposes when clearance and time conditions are met, and restricting clinicians to assigned patients in matching departments during permitted working hours (08:00–18:00). Its higher measured decision latency is consistent with evaluating multiple policy conditions.

3. **Relationship-Based Access Control (ReBAC):**
   - **Implementation Mechanism:** Implemented in `src/rebac.py` using in-memory Python dictionaries and nested lists (`SYNTHETIC_RELATIONSHIPS`) to map patient care teams (`doctor_ids` and `nurse_ids`).
   - **Implementation Findings:** Under the relationship rules implemented in this prototype, ReBAC restricted access strictly to assigned doctors and care-team nurses, denying unassigned practitioner access in the tested scenarios without requiring specialized clinical sub-roles. Practitioner verification in this prototype involves a linear scan ($O(N)$) over the entries in the patient's assigned care-team list.

*Local Prototype vs Cloud Implementation Note:* These implementations establish and verify the core authorization logic in a controlled, local Python environment. In subsequent project phases (Phases 6–8), this access-control logic is planned for integration with private cloud storage (AWS S3) and cloud identity and access management policies (AWS IAM).

---

### 10.2 Answering Research Question 2 (Comparative Balance)
> **RQ2:** *Which of the three access-control models provides the best balance of security, flexibility, complexity, and performance for protecting healthcare data in the cloud?*

The comparative evaluation demonstrates that **no single access-control model is optimal across all evaluation criteria in isolation**. Instead, each model reflects distinct operational trade-offs:

- **RBAC** provides the fastest decision speed and simplest code structure, but lacks the granularity needed to enforce clinical practitioner-patient assignments. Introducing specialized roles for every clinical care team would lead to role proliferation.
- **ABAC** evaluates the broadest range of contextual, environmental, and sensitivity attributes in this prototype, effectively denying unauthorized requests across all tested policy conditions. However, evaluating multiple policy conditions increases decision latency relative to RBAC, and managing multi-attribute policies across an enterprise represents a potential administrative consideration.
- **ReBAC** enforces direct relationship-scoped access boundaries with low measured decision latency ($0.3758\text{ }\mu\text{s}$ five-run average; only $+0.0562\text{ }\mu\text{s}$ over RBAC) under the specific relationship rules evaluated in this prototype. However, in this prototype, it does not evaluate environmental context (time of day and declared purpose) or data sensitivity levels, and practitioner verification requires scanning the entries in the assigned care-team list ($O(N)$).

---

### 10.3 Proposed Conceptual Improvement: Hybrid ReBAC + ABAC Architecture

To address the individual limitations of each model in cloud healthcare architectures, this evaluation proposes a **Hybrid ReBAC and ABAC Model** as an architectural recommendation for future research:

```text
Incoming Access Request (User ID, Role, Action, Target Record, Context)
                           │
                           ▼
              ┌─────────────────────────┐
              │ Path Routing by Role    │
              └────────────┬────────────┘
                           │
         ┌─────────────────┴─────────────────┐
         ▼                                   ▼
Clinical & Patient Roles            Administrator Role
         │                                   │
         ▼                                   ▼
┌─────────────────────────────────┐ ┌─────────────────────────────────┐
│ Tier 1: ReBAC Relationship Gate │ │ Administrative Bypass Gate      │
│ • Verifies doctor assignment    │ │ (Bypasses clinical care-team    │
│ • Verifies nurse care team      │ │  relationship checks)           │
│ • Verifies patient ownership    │ └────────────────┬────────────────┘
└────────────────┬────────────────┘                  │
                 │ Relationship Verified             │
                 └─────────────────┬─────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────┐
│ Tier 2: ABAC Contextual, Action & Sensitivity Policy Evaluation     │
│ • Clinicians: Department match, shift hours, purpose='treatment',   │
│               clearance >= sensitivity                              │
│ • Nurses: Read-only restriction strictly enforced                   │
│ • Patients: Read-only personal record access                        │
│ • Administrators: Read-only action, purpose='audit', working hours, │
│                   and clearance >= sensitivity strictly enforced    │
└──────────────────────────────────┬──────────────────────────────────┘
                                   │ All Policy Conditions Satisfied
                                   ▼
                       Grant Access to Cloud Data
```

### Architectural Operation of the Proposed Hybrid Model

1. **Clinical Staff (Doctors and Nurses):**
   - **Tier 1 (ReBAC Gate):** Evaluates whether the clinician is actively assigned to the patient. Requests from unassigned staff are denied at this stage.
   - **Tier 2 (ABAC Layer):** If an active relationship exists, ABAC evaluates environmental and contextual attributes: verifying working hours (08:00–18:00), department matching, declared purpose (`treatment`), and ensuring security clearance satisfies record sensitivity. Nurses are restricted to read-only operations.

2. **Patients (Self-Access):**
   - **Tier 1 (ReBAC Gate):** Evaluates patient self-ownership by verifying that the requesting user's identity matches the record owner (`user["patient_id"] == record["patient_id"]`), immediately rejecting cross-patient access attempts.
   - **Tier 2 (ABAC Policy Governance):** In the proposed hybrid pipeline, requests that pass the ReBAC self-ownership gate must subsequently satisfy the full set of ABAC policy conditions modeled in this prototype:
     - The requested operation is strictly `read` (patients cannot update or delete clinical records).
     - The access request occurs within permitted hours (08:00–18:00).
     - The declared purpose of access is valid, specifically `purpose="treatment"`.
     - The patient's security clearance level satisfies the target record's sensitivity level (`user_clearance >= record_sensitivity`).

     Requests violating any of these conditions would be denied. This multi-layered evaluation is a proposed architectural design for future cloud implementations and has not been combined into an active hybrid pipeline in the current prototype.

3. **Administrators (Audit Access):**
   - **Architectural Routing:** Administrators do not maintain clinical care-team relationships with patients. In the tested prototype, `src/rebac.py` denied administrative access in Scenario 8 because the administrator was not present in the patient's care-team lists. In contrast, `src/abac.py` evaluated the declared purpose, permitting access for `purpose="audit"` while denying requests declaring `purpose="treatment"`. To accommodate legitimate administrative auditing without granting clinical privileges, the proposed hybrid architecture routes administrative requests through a dedicated administrative gate that bypasses clinical relationship checks.
   - **Tier 2 (ABAC Policy Governance):** Under this proposed pathway, administrative access is not granted on purpose alone. ABAC policy rules govern administrative actions by strictly requiring that:
     - The requested operation is strictly `read` (modifications, updates, or deletions are denied).
     - The declared purpose is strictly `purpose="audit"`.
     - The access request occurs within permitted working hours (08:00–18:00).
     - The administrator's security clearance satisfies the target record's sensitivity level.
     Requests failing any of these conditions are denied.
   - **Proposed Future Architectural Requirement (Audit Logging):** In a production cloud deployment, audit logging would require a multi-tiered approach: AWS CloudTrail can record configured S3 object-level API activity through S3 data events, while application-level audit logging would need to be implemented within the service to capture specific administrative access requests, authorization decisions, and relevant application context, with logs potentially delivered to Amazon CloudWatch. This audit logging capability is an architectural requirement for future cloud implementation and is not implemented in the current local Python prototype.

*Academic Disclaimer:* This hybrid model is a conceptual architectural recommendation arising from this comparative evaluation. It has not been implemented or evaluated in code within the current prototype and represents proposed future work.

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
