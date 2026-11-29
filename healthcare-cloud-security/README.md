# Healthcare Cloud Access Control: Implementation & Analysis

**MSc Cyber Security Project**  
**Author:** Sreelakshmi  
**Project Title:** Access Controls for Cloud Data: Implementation & Analysis  
**Development Environment:** macOS, Python 3.15.2, Visual Studio Code, pytest 9.2.0

---

## 1. Project Overview

This project investigates access-control mechanisms for protecting sensitive healthcare data in a cloud environment. It implements and compares three access-control models:

1. **Role-Based Access Control (RBAC):** Controls access using user roles and assigned permissions.
2. **Attribute-Based Access Control (ABAC):** Makes access decisions using user, resource, action and environmental attributes.
3. **Relationship-Based Access Control (ReBAC):** Controls access using relationships between healthcare professionals and patients.

The project uses a local Python prototype and synthetic healthcare test data. It also includes XML-based healthcare resource integration for testing access-control decisions.

The current implementation is a local prototype. AWS S3 storage and cloud integration remain proposed future work.

## 2. Quick Start Guide

### 2.1 Activate the Virtual Environment

```bash
source .venv/bin/activate
```

### 2.2 Run All Automated Tests

```bash
python -m pytest -v
```

**Latest verified result: 86 tests passed in 0.03 seconds.**

### 2.3 Run Individual Test Suites

```bash
python -m pytest tests/test_access_control.py -v
python -m pytest tests/test_abac.py -v
python -m pytest tests/test_rebac.py -v
python -m pytest tests/test_xml_integration.py -v
python -m pytest tests/test_xml_access_control.py -v
```

### 2.4 Run the Comparative Evaluation

```bash
python evaluation/compare_models.py
```

The evaluation program tests eight healthcare access scenarios, measures execution latency and exports results to a CSV file.

## 3. Project Directory Structure

```text
healthcare-cloud-security/
│
├── data/
│   └── xml/
│       ├── patients.xml
│       ├── observations.xml
│       ├── encounters.xml
│       └── conditions.xml
│
├── src/
│   ├── __init__.py
│   ├── access_control.py
│   ├── healthcare_data.py
│   ├── abac.py
│   ├── rebac.py
│   ├── main.py
│   ├── inspect_xml.py
│   ├── check_xml_links.py
│   ├── xml_data_loader.py
│   └── xml_access_data.py
│
├── tests/
│   ├── test_access_control.py
│   ├── test_abac.py
│   ├── test_rebac.py
│   ├── test_xml_integration.py
│   └── test_xml_access_control.py
│
├── evaluation/
│   ├── compare_models.py
│   ├── evaluation_results.csv
│   ├── evaluation_results.md
│   ├── benchmark_runs.txt
│   └── README.md
│
├── results/
│   ├── screenshots/
│   └── final_evidence/
│       ├── benchmark_runs.txt
│       ├── evaluation_results.csv
│       ├── pytest_results.txt
│       └── xml_integration_results.txt
│
├── docs/
│   └── PROJECT_DOCUMENTATION.md
│
└── README.md
```

## 4. Access-Control Model Comparison

| Feature | RBAC | ABAC | ReBAC |
|---|---|---|---|
| Decision basis | User role and permissions | User, resource and environment attributes | Clinical relationships |
| Doctor access | Role-based permission (hospital-wide) | Department, assignment and clearance checks | Explicit doctor-patient assignment |
| Nurse access | Read permission | Attribute and assignment checks | Care-team relationship |
| Patient access | Own-record restriction | Ownership and attribute checks | Own-record relationship |
| Environmental checks | No | Yes (08:00–18:00 window, access purpose) | No |
| Data sensitivity | No | Yes (Clearance $\ge$ Sensitivity) | No |

## 5. Automated Testing Results

The latest full test execution completed successfully:

| Test suite | Passed | Description |
|---|---:|---|
| RBAC (`test_access_control.py`) | 19 | Role permissions, user lookup, patient ownership, input validation |
| ABAC (`test_abac.py`) | 20 | Multi-attribute checks, clearance vs sensitivity, working hours, access purpose |
| ReBAC (`test_rebac.py`) | 20 | Doctor assignment, nurse care teams, patient ownership, default deny |
| XML integration (`test_xml_integration.py`) | 8 | FHIR XML loading, identifiers, and cross-resource reference validation |
| XML access control (`test_xml_access_control.py`) | 19 | RBAC, ABAC, and ReBAC applied to XML-backed healthcare records |
| **Total** | **86** | **All 86 passed in 0.03 seconds (100% success rate)** |

Saved verification evidence is recorded in `results/final_evidence/pytest_results.txt`.

## 6. Comparative Evaluation

The evaluation examines eight clinical access scenarios across the three models.

### 6.1 Five-Run Benchmark Averages

The multi-run benchmark averages across five repeated runs (logged in `evaluation/benchmark_runs.txt`) are:

| Model | Average Latency |
|---|---:|
| RBAC | 0.3196 μs |
| ABAC | 0.9900 μs |
| ReBAC | 0.3758 μs |

*Note: These measurements represent local Python in-memory execution, not cloud network response times.*

### 6.2 Latest Individual Scenario Evaluation (Sixth Run)

The individual scenario measurements recorded from a separate sixth execution (saved in `evaluation/evaluation_results.csv`) are:

| Scenario | RBAC Decision | RBAC Latency | ABAC Decision | ABAC Latency | ReBAC Decision | ReBAC Latency |
|---|---|---:|---|---:|---|---:|
| Assigned doctor reads patient record | ALLOWED | 0.382 μs | ALLOWED | 1.424 μs | ALLOWED | 0.501 μs |
| Unassigned doctor attempts access | ALLOWED | 0.339 μs | DENIED | 1.258 μs | DENIED | 0.416 μs |
| Assigned nurse reads patient record | ALLOWED | 0.311 μs | ALLOWED | 1.199 μs | ALLOWED | 0.441 μs |
| Nurse attempts update | DENIED | 0.302 μs | DENIED | 0.843 μs | DENIED | 0.291 μs |
| Patient reads own record | ALLOWED | 0.338 μs | ALLOWED | 0.944 μs | ALLOWED | 0.337 μs |
| Patient attempts cross-patient access | DENIED | 0.345 μs | DENIED | 0.946 μs | DENIED | 0.353 μs |
| Insufficient security clearance | N/A | N/A | DENIED | 0.662 μs | N/A | N/A |
| Administrator without audit purpose | ALLOWED | 0.312 μs | DENIED | 0.865 μs | DENIED | 0.281 μs |

### 6.3 Policy Differences and Limitations

- **Scenario 2 (Unassigned doctor):** RBAC allows `doctor_001` to read unassigned `record_002` because the role permission `doctor -> read` is global. ABAC and ReBAC deny this access because they verify assignment and care-team relationships.
- **Scenario 7 (Insufficient clearance):** Not applicable to RBAC and ReBAC because neither model evaluates security clearance or sensitivity levels.
- **Scenario 8 (Admin without audit purpose):** RBAC allows read access because admin permissions are broad and do not check access purpose. ABAC denies because the purpose was not `audit`. ReBAC denies because the administrator has no clinical relationship with the patient.

## 7. XML Integration

Four healthcare FHIR XML files are stored in `data/xml/`: `patients.xml`, `observations.xml`, `encounters.xml`, and `conditions.xml`.

The XML integration module (`src/xml_data_loader.py`) parses these resources and validates cross-resource patient references.

Access-control testing uses additional synthetic user, department, clearance, and sensitivity attributes defined in `src/xml_access_data.py`. These policy attributes are synthetic test assumptions and should not be interpreted as values extracted directly from the XML resources.

## 8. Security Principles

- **Default deny:** Unrecognised, missing, or invalid requests are denied.
- **Least privilege:** Users receive permissions appropriate to their roles and relationships (e.g. nurses cannot update clinical records).
- **Patient ownership:** Patient access is restricted strictly to their own records.
- **Synthetic data:** The prototype uses synthetic test identities and records, not real patient data.

## 9. Current Project Status and Future Work

### Completed and Tested
- Local Python development environment.
- RBAC implementation and testing (19 tests).
- ABAC implementation and testing (20 tests).
- ReBAC implementation and testing (20 tests).
- XML resource loading and reference validation (8 tests).
- XML-based access-control testing (19 tests).
- All 86 automated unit tests passing.
- Eight-scenario comparative evaluation and five repeated benchmark runs.
- Saved test and evaluation evidence.

### Proposed Future Work
- Design a private AWS S3 storage architecture.
- Develop AWS IAM access policies.
- Explore Python `boto3` cloud integration.
- Test access-control decisions with cloud-hosted healthcare records.
- Evaluate the security and performance implications of cloud deployment.

*Note: AWS S3, IAM, and boto3 integration have not yet been implemented or tested.*

## 10. Evidence Files

The following evidence files are saved in `results/final_evidence/`:
- `pytest_results.txt` – full 86-test automated test output.
- `evaluation_results.csv` – latest comparative evaluation results.
- `benchmark_runs.txt` – five repeated benchmark run logs.
- `xml_integration_results.txt` – XML integration test logs.

Screenshots are stored in `results/screenshots/`.

## 11. Documentation

- `docs/PROJECT_DOCUMENTATION.md` – complete project technical documentation.
- `evaluation/evaluation_results.md` – comprehensive comparative evaluation report.
- `evaluation/README.md` – evaluation suite guide.
