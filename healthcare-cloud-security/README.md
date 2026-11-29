# Healthcare Cloud Access Control: Implementation & Analysis

**MSc Cyber Security Project**  
**Author:** Sreelakshmi  
**Project Title:** Access Controls for Cloud Data: Implementation & Analysis  
**Repository Location:** `~/Desktop/Sreelakshmi/Project/healthcare-cloud-security`  
**Development Environment:** macOS, Python 3.15.2, Visual Studio Code, pytest 9.2.0  

---

## 1. Project Overview

Cloud-hosted healthcare architectures store sensitive electronic Protected Health Information (ePHI) governed by stringent regulations such as HIPAA and GDPR. This project implements, evaluates, and empirically compares the three primary authorization paradigms to determine their suitability for healthcare cloud data protection:

1. **Role-Based Access Control (RBAC):** Coarse-grained access decisions based on static user roles and permissions.
2. **Attribute-Based Access Control (ABAC):** Multi-dimensional access decisions based on user attributes, resource sensitivity, environmental access hours (08:00–18:00), and purpose of access (`treatment` vs `audit`).
3. **Relationship-Based Access Control (ReBAC):** Graph-based access decisions enforcing explicit clinical relationships (doctor assignments and care-team memberships).

The implementation uses **synthetic healthcare records** and **fail-closed security logic** (deny-by-default).

---

## 2. Quick Start Guide

### 2.1 Activate Virtual Environment
Open your terminal in the project directory:
```bash
cd ~/Desktop/Sreelakshmi/Project/healthcare-cloud-security
source .venv/bin/activate
```
*(Your prompt will show `(.venv)`, confirming the virtual environment is active).*

### 2.2 Run All Automated Tests (59 Tests)
```bash
pytest -v
```
All **59 tests** (19 RBAC + 20 ABAC + 20 ReBAC) will execute and pass in approximately 0.02 seconds.

### 2.3 Run Individual Test Suites
```bash
# Run only RBAC tests (19 tests)
pytest tests/test_access_control.py -v

# Run only ABAC tests (20 tests)
pytest tests/test_abac.py -v

# Run only ReBAC tests (20 tests)
pytest tests/test_rebac.py -v
```

### 2.4 Run the Comparative Evaluation Benchmark
```bash
python evaluation/compare_models.py
```
This executes 8 realistic healthcare scenarios across all three models, measures execution latency using `time.perf_counter()` over 10,000 iterations, displays a formatted comparison table, and exports the data to `evaluation/evaluation_results.csv`.

---

## 3. Project Directory Structure

```text
healthcare-cloud-security/
│
├── .venv/                      # Local Python virtual environment
│
├── src/                        # Source implementation modules
│   ├── healthcare_data.py      # Synthetic test users and record ownership metadata
│   ├── access_control.py       # RBAC implementation & patient ownership checks
│   ├── abac.py                 # ABAC implementation (Attributes, Clearance, Hours, Purpose)
│   ├── rebac.py                # ReBAC implementation (Doctor assignments & Care teams)
│   └── main.py                 # Quick demonstration script
│
├── tests/                      # Automated unit test suites (59 passing tests)
│   ├── test_access_control.py  # 19 tests for RBAC, user lookup, and BOLA prevention
│   ├── test_abac.py            # 20 tests for ABAC multi-attribute rules and fail-closed logic
│   └── test_rebac.py           # 20 tests for ReBAC clinical relationship and ownership checks
│
├── evaluation/                 # Comparative evaluation suite
│   ├── compare_models.py       # Benchmark script (latency, scenarios, CSV export)
│   ├── evaluation_results.csv  # Empirical benchmark results
│   ├── evaluation_results.md   # Comprehensive academic comparative evaluation report
│   └── README.md               # Evaluation instructions
│
└── docs/                       # Project documentation
    └── PROJECT_DOCUMENTATION.md # Complete project technical documentation and MSc specification
```

---

## 4. Summary of Access Control Models

| Feature | RBAC (`access_control.py`) | ABAC (`abac.py`) | ReBAC (`rebac.py`) |
| :--- | :--- | :--- | :--- |
| **Decision Basis** | Role (`doctor`, `nurse`, `patient`, `admin`) + basic patient ownership. | Multi-dimensional: User + Resource + Action + Environment. | Graph/relationship edges: direct assignments and care-team memberships. |
| **Clinical Scoping** | Coarse: Any doctor can read any record in the hospital. | Fine-grained: Doctor must match department, assigned patient, and clearance. | Targeted: Only assigned doctors and care-team nurses can access records. |
| **Environmental Context** | Ignored. | Dynamic: Time-of-day (08:00–18:00) and Purpose (`treatment` vs `audit`). | Evaluates relationship edges. |
| **Data Sensitivity** | Not supported (uniform access). | Enforces Clearance $\ge$ Sensitivity (Public=1 to Restricted=4). | Not supported (focuses on relationships). |
| **BOLA / IDOR Defense** | Patient-only ownership checks. | Enforces patient ID, department, and assignment matching. | Enforces explicit relationship edges. |

---

## 5. Empirical Benchmark Results

Tested on macOS with 10,000 iterations per scenario using `time.perf_counter()` after 500 warm-up cycles:

```text
==================================================
AVERAGE EXECUTION LATENCY (PER DECISION)
==================================================
  RBAC  : 0.345 μs  (0.00035 ms)
  ReBAC : 0.379 μs  (0.00038 ms)
  ABAC  : 1.015 μs  (0.00102 ms)
==================================================
```

### Key Security Finding:
In **Scenario 2** (*Unassigned doctor attempts to access a patient's record*):
- **RBAC ALLOWS access:** Traditional RBAC suffers from coarse granularity—the role permission `doctor -> read` permits access to all hospital records.
- **ABAC DENIES access:** ABAC enforces department and assignment list checks.
- **ReBAC DENIES access:** ReBAC detects that no clinical relationship edge exists between the doctor and the patient.

---

## 6. Security Principles Applied

- **Fail-Closed Security (Default-Deny):** All functions return `False` if any attribute, relationship, or input is missing, unrecognized, or invalid.
- **Principle of Least Privilege:** Users only receive access necessary for their defined operational role or care-team relationship (e.g., nurses cannot update clinical records).
- **Synthetic Data Safety:** Uses synthetic test identities and records only. No real patient data is ever processed or stored.

---

## 7. Next Stage: Cloud Integration Roadmap

- [x] **Step 1:** Environment setup and synthetic data model (`healthcare_data.py`).
- [x] **Step 2:** RBAC implementation and unit testing (19 passing tests).
- [x] **Step 3:** ABAC and ReBAC implementation (40 passing tests; 59 total).
- [x] **Step 4:** Comparative evaluation and performance benchmarking (`compare_models.py`).
- [ ] **Step 5 (Upcoming):** AWS S3 private storage bucket design and healthcare record ingestion.
- [ ] **Step 6 (Upcoming):** AWS IAM policy design and Python `boto3` cloud integration.
- [ ] **Step 7 (Final):** Final dissertation write-up and comparative cloud security analysis.

---

## 8. Documentation References

- **Full Project Specification:** [`docs/PROJECT_DOCUMENTATION.md`](file:///Users/nikhilkumars/Desktop/Sreelakshmi/Project/healthcare-cloud-security/docs/PROJECT_DOCUMENTATION.md)
- **Evaluation Report:** [`evaluation/evaluation_results.md`](file:///Users/nikhilkumars/Desktop/Sreelakshmi/Project/healthcare-cloud-security/evaluation/evaluation_results.md)
- **Evaluation Guide:** [`evaluation/README.md`](file:///Users/nikhilkumars/Desktop/Sreelakshmi/Project/healthcare-cloud-security/evaluation/README.md)
