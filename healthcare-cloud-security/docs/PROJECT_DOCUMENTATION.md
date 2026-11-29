# Healthcare Cloud Access Control: Complete Project Documentation

**Degree Programme:** Master of Science (MSc) in Cyber Security  
**Project Title:** Access Controls for Cloud Data: Implementation & Analysis  
**Student Author:** Sreelakshmi  
**Development Environment:** macOS (Darwin), Python 3.15.2, Visual Studio Code, pytest 9.2.0  
**Project Location:** `~/Desktop/Sreelakshmi/Project/healthcare-cloud-security`  
**Current Status:** All three access-control models (RBAC, ABAC, ReBAC) implemented; 59 automated pytest tests passing; comparative evaluation and benchmarking completed. (AWS cloud integration planned for next phase).  

---

## 1. Executive Summary & Research Framework

Cloud storage architectures managing Electronic Protected Health Information (ePHI) face critical compliance and architectural challenges under regulations such as HIPAA (Health Insurance Portability and Accountability Act) and GDPR (General Data Protection Regulation). In cloud systems, a single authorization failure can result in catastrophic Broken Object Level Authorization (BOLA / IDOR) breaches or unauthorized lateral data movement.

This research project designs, implements, tests, and evaluates three principal access control paradigms within a synthetic healthcare environment:
1. **Role-Based Access Control (RBAC)**
2. **Attribute-Based Access Control (ABAC)**
3. **Relationship-Based Access Control (ReBAC)**

### Core Research Questions
- **Research Question 1 (RQ1):** *How can RBAC, ABAC and ReBAC be implemented to ensure secure and authorised access to sensitive healthcare data in a cloud environment?*
- **Research Question 2 (RQ2):** *Which of the three access-control models provides the best balance of security, flexibility, complexity, and performance for protecting healthcare data in the cloud?*

> [!NOTE]
> **Academic Prototype Disclaimer**: This system is a local educational research prototype. It uses synthetic test identities and records to safely analyze authorization algorithms. It does not authenticate live users or replace a production hospital enterprise IAM/EHR deployment.

---

## 2. Project Directory Structure

```text
healthcare-cloud-security/
│
├── .venv/                              # Local Python virtual environment (Python 3.15.2)
│
├── src/                                # Core access control implementations
│   ├── healthcare_data.py              # Synthetic users and record ownership metadata
│   ├── access_control.py               # RBAC engine & patient ownership checks
│   ├── abac.py                         # ABAC engine (User/Resource/Action/Environment)
│   ├── rebac.py                        # ReBAC engine (Clinical assignments & Care teams)
│   └── main.py                         # Environment verification and quick demo script
│
├── tests/                              # Automated pytest unit test suites (59 passing tests)
│   ├── test_access_control.py          # 19 tests: RBAC permissions, user lookup, BOLA defense
│   ├── test_abac.py                    # 20 tests: ABAC multi-attribute policies & fail-closed logic
│   └── test_rebac.py                   # 20 tests: ReBAC assignments, care teams, & ownership
│
├── evaluation/                         # Step 4: Empirical comparative evaluation
│   ├── compare_models.py               # Automated benchmark script (10,000 iterations per scenario)
│   ├── evaluation_results.csv          # Actual measured latency and scenario decision data
│   ├── evaluation_results.md           # Academic evaluation report (Security, Performance, etc.)
│   └── README.md                       # Execution guide for the evaluation suite
│
├── docs/                               # Project technical documentation
│   └── PROJECT_DOCUMENTATION.md        # This master documentation document
│
├── data/                               # Directory reserved for cloud record payloads
└── results/                            # Directory reserved for evaluation graphs and exports
```

---

## 3. Environment Setup & Command Reference

### 3.1 Terminal Commands
All commands should be executed from the project root directory inside Visual Studio Code's integrated terminal:

```bash
# 1. Navigate to the project root directory
cd ~/Desktop/Sreelakshmi/Project/healthcare-cloud-security

# 2. Activate the virtual environment
source .venv/bin/activate
# (Your terminal prompt will now display `(.venv)` at the beginning)

# 3. Verify Python and pytest versions
python --version          # Python 3.15.2
pytest --version          # pytest 9.2.0

# 4. Run the entire automated test suite (all 59 tests)
pytest -v

# 5. Run individual test suites
pytest tests/test_access_control.py -v   # Run RBAC tests (19 passed)
pytest tests/test_abac.py -v             # Run ABAC tests (20 passed)
pytest tests/test_rebac.py -v            # Run ReBAC tests (20 passed)

# 6. Execute the comparative evaluation benchmark program
python evaluation/compare_models.py

# 7. Deactivate the virtual environment when finished
deactivate
```

---

## 4. Manual Demonstration Commands

You can verify and demonstrate each model interactively in your terminal using these one-line commands:

### 4.1 RBAC Demonstration
```bash
python -c "
import sys; sys.path.insert(0, 'src')
from access_control import check_access
print('--- RBAC DEMO ---')
print('Alice reads Alice (Own record):', check_access('patient_alice', 'read', 'record_001'))
print('Alice reads Bob (Cross-patient BOLA):', check_access('patient_alice', 'read', 'record_002'))
print('Nurse deletes record (Least privilege):', check_access('nurse_001', 'delete', 'record_001'))
print('Doctor reads record_001:', check_access('doctor_001', 'read', 'record_001'))
print('Doctor reads record_002 (RBAC limitation - unassigned):', check_access('doctor_001', 'read', 'record_002'))
"
```
**Expected Output:**
```text
--- RBAC DEMO ---
Alice reads Alice (Own record): True
Alice reads Bob (Cross-patient BOLA): False
Nurse deletes record (Least privilege): False
Doctor reads record_001: True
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
print('Doctor assigned during hours:', check_abac_access_by_id('doctor_001', 'record_001', 'read', env_valid))
print('Doctor outside permitted hours (21:00):', check_abac_access_by_id('doctor_001', 'record_001', 'read', env_night))
print('Doctor low clearance accessing restricted record:', check_abac_access_by_id('doctor_001', 'record_003_restricted', 'read', env_valid))
print('Admin accessing for treatment (Denied):', check_abac_access_by_id('admin_001', 'record_001', 'read', env_admin_treat))
print('Admin accessing for audit (Allowed):', check_abac_access_by_id('admin_001', 'record_001', 'read', env_admin_audit))
"
```
**Expected Output:**
```text
--- ABAC DEMO ---
Doctor assigned during hours: True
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
     | • Role Permissions    |   | • User Attributes     |   | • Clinical Edges      |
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
1. **Fail-Closed Security (Default-Deny):** In every module, any missing attribute, unrecognized role, malformed timestamp, unknown relationship edge, or unexpected exception causes immediate denial (`return False`).
2. **Principle of Least Privilege:** Users are granted only the minimum permissions necessary for their duties. Nurses cannot modify clinical records; patients can only read their own records; administrators can only read for audit purposes.
3. **Defense Against Broken Object Level Authorization (BOLA / IDOR):** Both ABAC and ReBAC prevent horizontal privilege escalation where an authenticated user manipulates record identifiers to access other patients' data.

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
- **Mechanism:** Evaluates static mapping `ROLE_PERMISSIONS`:
  ```python
  ROLE_PERMISSIONS = {
      "doctor": {"read", "update"},
      "nurse": {"read"},
      "admin": {"read", "upload", "delete"},
      "patient": {"read"},
  }
  ```
- **Strengths:** High computational speed ($0.345\text{ }\mu\text{s}$ decision latency); simple configuration.
- **Architectural Limitation:** Lacks patient assignment awareness. `doctor_001` can read *any* record in the hospital because RBAC only evaluates role-wide permissions.

---

### 6.3 Model 2: Attribute-Based Access Control (ABAC - `src/abac.py`)
- **Mechanism:** Evaluates 4 attribute dimensions:
  1. **User Attributes:** Role, Department, Assigned Patients list, Clearance Level (1=Public, 2=Internal, 3=Confidential, 4=Restricted).
  2. **Resource Attributes:** Patient ID, Department, Sensitivity Level.
  3. **Action Attributes:** `read` or `update`.
  4. **Environmental Attributes:** Access Time (enforcing 08:00–18:00 permitted window), Purpose (`treatment` vs `audit`).
- **Policy Rules:**
  - Clearance must be $\ge$ Sensitivity (Rule 5).
  - Time must be within 08:00 to 18:00 (Rule 6).
  - Doctor can read/update only if same department AND assigned to patient AND purpose is treatment (Rule 1).
  - Nurse can read only if same department AND assigned to patient AND purpose is treatment (Rule 2).
  - Patient can read only their own record (Rule 3).
  - Administrator can read only for an audit purpose (Rule 4).
- **Strengths:** Maximum expressiveness; prevents unassigned access; context-aware.
- **Trade-off:** Higher computational latency ($1.015\text{ }\mu\text{s}$) due to multi-attribute parsing and verification.

---

### 6.4 Model 3: Relationship-Based Access Control (ReBAC - `src/rebac.py`)
- **Mechanism:** Evaluates explicit graph relationships modeled in `SYNTHETIC_RELATIONSHIPS`:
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
  - Assigned doctor can read and update.
  - Care-team nurse can read only.
  - Patient can read only their own record.
  - Unassigned doctors or nurses are denied.
- **Strengths:** Outstanding balance between speed ($0.379\text{ }\mu\text{s}$) and granular relationship scoping; eliminates unassigned access without causing "role explosion."

---

## 7. Testing & Verification Matrix (59 Passing Tests)

The test suite consists of **59 automated tests** passing in `0.02s`:

| Test Suite File | Test Count | Key Test Cases & Coverage |
| :--- | :---: | :--- |
| [`test_access_control.py`](file:///Users/nikhilkumars/Desktop/Sreelakshmi/Project/healthcare-cloud-security/tests/test_access_control.py) | **19** | Trusted-user registry lookup, unknown user rejection, role permission boundaries, patient ownership verification (BOLA defense), None/whitespace/empty input handling, case-insensitive action normalization. |
| [`test_abac.py`](file:///Users/nikhilkumars/Desktop/Sreelakshmi/Project/healthcare-cloud-security/tests/test_abac.py) | **20** | Authorised doctor read/update, unassigned doctor denied, wrong department denied, patient own-record vs cross-patient access, clearance vs sensitivity enforcement, access before 08:00 and after 18:00 denied, exact boundary times (08:00/18:00), nurse update denied, admin audit purpose requirement, fail-closed missing attribute handling. |
| [`test_rebac.py`](file:///Users/nikhilkumars/Desktop/Sreelakshmi/Project/healthcare-cloud-security/tests/test_rebac.py) | **20** | Assigned doctor read/update, unassigned doctor read/update denied, care-team nurse read allowed, care-team nurse update denied, unassigned nurse denied, patient ownership checks, unknown doctor/patient denied, missing patient relationship denied, None/invalid input fail-closed checks, target resolution. |
| **Total** | **59** | **All 59 Passed (100% Success Rate)** |

---

## 8. Empirical Comparative Evaluation & Benchmarks

The comparative evaluation was conducted using [`evaluation/compare_models.py`](file:///Users/nikhilkumars/Desktop/Sreelakshmi/Project/healthcare-cloud-security/evaluation/compare_models.py), executing **10,000 iterations** per scenario following **500 warm-up cycles** with Python's monotonic `time.perf_counter()` clock.

### 8.1 Empirical Scenario Results Table

| ID | Clinical Scenario Description | RBAC Decision | RBAC Latency | ABAC Decision | ABAC Latency | ReBAC Decision | ReBAC Latency |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1** | Assigned doctor reads patient record | **ALLOWED** | 0.386 $\mu\text{s}$ | **ALLOWED** | 1.344 $\mu\text{s}$ | **ALLOWED** | 0.501 $\mu\text{s}$ |
| **2** | Unassigned doctor attempts access | **ALLOWED** *(Vulnerability)* | 0.356 $\mu\text{s}$ | **DENIED** | 1.231 $\mu\text{s}$ | **DENIED** | 0.417 $\mu\text{s}$ |
| **3** | Assigned nurse reads patient record | **ALLOWED** | 0.328 $\mu\text{s}$ | **ALLOWED** | 1.213 $\mu\text{s}$ | **ALLOWED** | 0.451 $\mu\text{s}$ |
| **4** | Nurse attempts to update record | **DENIED** | 0.322 $\mu\text{s}$ | **DENIED** | 0.860 $\mu\text{s}$ | **DENIED** | 0.292 $\mu\text{s}$ |
| **5** | Patient reads own record | **ALLOWED** | 0.343 $\mu\text{s}$ | **ALLOWED** | 0.960 $\mu\text{s}$ | **ALLOWED** | 0.346 $\mu\text{s}$ |
| **6** | Patient attempts cross-patient access (BOLA) | **DENIED** | 0.351 $\mu\text{s}$ | **DENIED** | 0.953 $\mu\text{s}$ | **DENIED** | 0.352 $\mu\text{s}$ |
| **7** | Insufficient security clearance | **N/A** | N/A | **DENIED** | 0.685 $\mu\text{s}$ | **N/A** | N/A |
| **8** | Administrator access without audit purpose | **ALLOWED** *(Blanket)* | 0.326 $\mu\text{s}$ | **DENIED** | 0.877 $\mu\text{s}$ | **DENIED** | 0.296 $\mu\text{s}$ |

### 8.2 Measured Average Latencies
- **RBAC:** **0.345 $\mu\text{s}$** ($0.00035\text{ ms}$)
- **ReBAC:** **0.379 $\mu\text{s}$** ($0.00038\text{ ms}$)
- **ABAC:** **1.015 $\mu\text{s}$** ($0.00102\text{ ms}$)

```
Evaluation Latency Comparison (Microseconds):
RBAC  [█████████] 0.345 μs
ReBAC [██████████] 0.379 μs
ABAC  [███████████████████████████] 1.015 μs
```

---

## 9. Comprehensive Comparison Matrix

| Evaluation Dimension | RBAC (`access_control.py`) | ABAC (`abac.py`) | ReBAC (`rebac.py`) |
| :--- | :--- | :--- | :--- |
| **Authorization Question** | *"What is your role?"* | *"What are your attributes and context?"* | *"How are you connected to this patient?"* |
| **Security Granularity** | Coarse-grained. Cannot scope access to individual patients for staff. | Highly fine-grained. Context- and sensitivity-aware. | Relationship-targeted. Scoped strictly to care-team entities. |
| **Resistance to BOLA/IDOR** | Weak for clinical staff; effective for patients only via custom checks. | Strong. Requires matching department and assigned patient list. | Strong. Enforces explicit relationship edge traversal. |
| **Contextual Awareness** | None. Ignores time of day and access purpose. | High. Enforces permitted hours (08:00–18:00) and purpose. | Low to Moderate. Focuses on entity connectivity. |
| **Administrative Flexibility** | Low. Susceptible to **Role Explosion** (`CardiologyDoctor`, `PediatricDoctor`). | High. Adding attributes does not require altering basic roles. | High. Clinical reassignments are simple edge insertions in the graph. |
| **Implementation Complexity** | Low. Standard 2D permission matrix. | High. Complex boolean rule logic; attribute schema synchronization. | Moderate. Requires modeling entities and relationships as graphs. |
| **Performance Overhead** | Lowest (0.345 $\mu\text{s}$). | Highest (1.015 $\mu\text{s}$ - ~2.9x slower). | Extremely low (0.379 $\mu\text{s}$ - just 0.034 $\mu\text{s}$ over RBAC). |

---

## 10. Academic Dissertation Integration (Answering RQ1 & RQ2)

### Answering Research Question 1 (Implementation):
*How can RBAC, ABAC and ReBAC be implemented to ensure secure and authorised access to sensitive healthcare data in a cloud environment?*

The implementation evidence shows that:
1. **RBAC** is effectively implemented as a fast outer perimeter gate to enforce coarse system roles (e.g., separating patient portal users from clinical staff and IT administrators).
2. **ABAC** is successfully implemented as an attribute-evaluating Policy Decision Point (PDP) that enforces regulatory requirements like HIPAA's "minimum necessary" standard, ensuring that access occurs only during approved working hours and for declared clinical or audit purposes.
3. **ReBAC** is successfully implemented as a relationship-graph lookup engine that mirrors real-world clinical care teams, directly binding staff access to specific assigned patients.

### Answering Research Question 2 (Optimal Balance):
*Which of the three access-control models provides the best balance of security, flexibility, complexity, and performance for protecting healthcare data in the cloud?*

The comparative analysis reveals that **no single model is optimal in isolation**:
- **RBAC** provides maximum performance but insufficient clinical granularity.
- **ABAC** provides maximum policy expressiveness and context governance but introduces computational overhead and policy complexity.
- **ReBAC** provides the optimal operational balance between performance ($0.379\text{ }\mu\text{s}$) and fine-grained relationship enforcement.

**Final Academic Recommendation:**
The most resilient architecture for cloud-hosted healthcare data is a **Hybrid Access Control Model**:
- **Primary Authorization Layer (ReBAC):** Enforces care-team and patient relationship boundaries to eliminate BOLA vulnerabilities.
- **Secondary Governance Layer (ABAC):** Enforces environmental attributes (shift hours, declared purpose) and data sensitivity clearance levels.

---

## 11. Security Limitations & Academic Notes

1. **Local Prototype Execution vs Cloud Latency:** All measured microsecond latencies reflect in-memory Python operations. When deployed to AWS cloud storage, network latency (HTTP REST calls to S3 or DynamoDB taking 5–50 ms) will dominate over in-memory decision time.
2. **Authentication Simulation:** The local test registry simulates trusted users but does not perform cryptographic identity validation. In a production cloud system, authenticated user identities must be established via OpenID Connect (OIDC) or OAuth2 JSON Web Tokens (JWT).
3. **Synthetic Data Boundaries:** Tests are restricted to synthetic records. No actual patient data has been accessed, stored, or processed.

---

## 12. Cloud Integration Roadmap (Next Steps)

- [x] **Phase 1-3:** RBAC, ABAC, ReBAC implementation and unit testing (59 passing tests).
- [x] **Phase 4:** Comparative evaluation, benchmarking, and documentation.
- [ ] **Phase 5 (Upcoming):** AWS S3 private storage architecture design.
- [ ] **Phase 6 (Upcoming):** AWS IAM policy configuration and Python `boto3` integration.
- [ ] **Phase 7 (Final):** Cloud evaluation, security verification, and final dissertation submission.
