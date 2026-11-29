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

**Latest verified result: 86 tests passed.**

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
│       └── pytest_results.txt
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
| Doctor access | Role-based permission | Department, assignment and clearance checks | Explicit doctor-patient assignment |
| Nurse access | Read permission | Attribute and assignment checks | Care-team relationship |
| Patient access | Own-record restriction | Ownership and attribute checks | Own-record relationship |
| Environmental checks | No | Yes | No |
| Data sensitivity | No | Yes | No |

## 5. Automated Testing Results

The latest full test execution completed successfully.

| Test suite | Passed |
|---|---:|
| RBAC | 19 |
| ABAC | 20 |
| ReBAC | 20 |
| XML integration | 8 |
| XML access control | 19 |
| **Total** | **86** |

All 86 tests passed in the latest recorded run.

## 6. Comparative Evaluation

The evaluation program examines eight healthcare access scenarios.

The five-run average execution latency measurements were:

| Model | Average latency |
|---|---:|
| RBAC | 0.3196 μs |
| ABAC | 0.9900 μs |
| ReBAC | 0.3758 μs |

These measurements represent local Python in-memory execution, not cloud response times.

The evaluation also highlights limitations in role-only access decisions. For example, the current RBAC implementation allows a doctor-role user to read an unassigned patient's record. ABAC and ReBAC deny this scenario through their additional attribute and relationship checks.

The evaluation results are specific to the defined test scenarios and policies.

## 7. XML Integration

Four healthcare XML files are stored in `data/xml/`.

The XML integration module extracts resource identifiers and references and checks patient-reference consistency.

XML access-control testing uses additional synthetic user, department, clearance and sensitivity attributes. These policy attributes are test assumptions and should not be interpreted as values extracted directly from the XML resources.

## 8. Security Principles

- **Default deny:** Invalid or unrecognised access requests are denied.
- **Least privilege:** Users receive permissions appropriate to their roles and relationships.
- **Patient ownership:** Patient access is restricted to the relevant patient's records.
- **Synthetic data:** The prototype uses synthetic test identities and records, not real patient data.

## 9. Current Project Status and Future Work

### Completed and tested

- Local Python development environment.
- RBAC implementation and testing.
- ABAC implementation and testing.
- ReBAC implementation and testing.
- XML resource loading and reference validation.
- XML-based access-control testing.
- Comparative evaluation of eight scenarios.
- Five repeated benchmark runs.
- 86 passing automated tests.
- Saved evaluation and test evidence.

### Proposed future work

- Design a private AWS S3 storage architecture.
- Develop AWS IAM access policies.
- Explore Python `boto3` integration.
- Test access-control decisions with cloud-hosted healthcare records.
- Evaluate the security and performance implications of cloud deployment.

**Note:** AWS S3 and IAM integration have not yet been implemented or tested.

## 10. Evidence Files

The following evidence is saved in `results/final_evidence/`:

- `pytest_results.txt` – full automated test output.
- `evaluation_results.csv` – comparative evaluation results.
- `benchmark_runs.txt` – five repeated benchmark runs.

Screenshots can be added to `results/screenshots/`.

## 11. Documentation

- `docs/PROJECT_DOCUMENTATION.md` – project technical documentation.
- `evaluation/evaluation_results.md` – comparative evaluation report.
- `evaluation/README.md` – evaluation instructions.