# Comparative Evaluation Report: RBAC, ABAC, and ReBAC for Healthcare Cloud Data Security

**Degree Programme:** MSc Cyber Security  
**Project Title:** Access Controls for Cloud Data: Implementation & Analysis  
**Date of Evaluation:** November 2026  
**Environment:** macOS (Darwin), Python 3.15.2, pytest 9.2.0, Visual Studio Code  

---

## 1. Introduction

Access control mechanisms constitute the primary defense boundary protecting sensitive electronic Protected Health Information (ePHI) in cloud storage environments. Security standards and healthcare regulatory frameworks, such as the Health Insurance Portability and Accountability Act (HIPAA) Security Rule and the EU General Data Protection Regulation (GDPR), emphasize core principles including data segregation, context-appropriate authorization, and the principle of least privilege.

This report presents a comparative evaluation of three access-control models implemented for a synthetic healthcare security prototype:
1. **Role-Based Access Control (RBAC):** Makes access decisions based on user roles and static permission assignments, augmented with patient-record ownership checks.
2. **Attribute-Based Access Control (ABAC):** Evaluates multi-dimensional policies incorporating user attributes, resource sensitivity, environmental access hours, and declared purpose of access.
3. **Relationship-Based Access Control (ReBAC):** Determines authorization based on explicit clinical care-team relationships between users and patients stored in Python dictionaries and lists.

The evaluation is based on actual, measured evidence collected from running reproducible test scenarios and benchmarking execution latencies on local Python implementations using synthetic data.

> **Academic Notice:** This system is an educational research prototype. It explores access-control concepts and principles aligned with regulatory frameworks such as HIPAA and GDPR, but does not constitute a certified, production-compliant healthcare deployment.

---

## 2. Evaluation Objectives

The evaluation is designed to provide empirical and qualitative evidence to address the project's two core research questions:

1. **Research Question 1 (RQ1):** *How can RBAC, ABAC and ReBAC be implemented to ensure secure and authorised access to sensitive healthcare data in a cloud environment?*
2. **Research Question 2 (RQ2):** *Which of the three access-control models provides the best balance of security, flexibility, complexity, and performance for protecting healthcare data in the cloud?*

Specific criteria examined include:
- **Security:** Granularity of authorization, protection against Broken Object Level Authorization (BOLA / IDOR), least privilege enforcement, and default-deny (fail-closed) behavior.
- **Flexibility:** Policy adaptability to varying clinical situations (department scoping, time-of-day limits, access purpose, care-team reassignments).
- **Complexity:** Implementation overhead, policy management burden, and the risk of role proliferation ("role explosion").
- **Performance:** Decision evaluation latency measured in microseconds ($\mu\text{s}$) across identical workloads.
- **Scalability:** Theoretical and computational behavior when expanding users, records, and relationships.

---

## 3. Testing Methodology

### 3.1 Benchmark Design
- **High-Resolution Monotonic Timing:** Measurements were collected using Python's monotonic timer `time.perf_counter()`.
- **Mitigating Timing Noise:** Each scenario was executed for **10,000 iterations** following **500 warm-up cycles** to ensure CPU cache stabilization and bytecode optimization.
- **Isolated Decision Logic:** File I/O, console logging, and network operations were strictly excluded from timed measurement blocks to isolate pure access-decision logic.
- **Benchmarking Suite:** Executed via `evaluation/compare_models.py` and saved to `evaluation/evaluation_results.csv` and `evaluation/benchmark_runs.txt`.

### 3.2 Distinction Between Multi-Run Averages and Individual Scenario Evaluation
To ensure scientific rigor, this report distinguishes between two separate measurement sets:
1. **Five-Run Benchmark Averages:** Overall model average latencies computed across five independent, repeated benchmark executions (recorded in `evaluation/benchmark_runs.txt`).
2. **Latest Individual Scenario Evaluation:** The specific per-scenario latencies recorded during a separate sixth execution of `evaluation/compare_models.py` (recorded in `evaluation/evaluation_results.csv`).

---

## 4. Test Scenarios

Eight clinical access scenarios were evaluated against synthetic healthcare entities:

1. **Scenario 1 (Assigned doctor reads patient record):** An assigned doctor (`doctor_001`) reads an assigned patient's record (`record_001`).
2. **Scenario 2 (Unassigned doctor attempts access):** An unassigned doctor (`doctor_001`) attempts to read a record belonging to another patient (`record_002`).
3. **Scenario 3 (Assigned nurse reads patient record):** An assigned care-team nurse (`nurse_001`) reads a patient's record (`record_001`).
4. **Scenario 4 (Nurse attempts update):** A nurse (`nurse_001`) attempts an unauthorized `update` operation on a patient's record (`record_001`).
5. **Scenario 5 (Patient reads own record):** A patient (`patient_alice`) reads their own healthcare record (`record_001`).
6. **Scenario 6 (Patient attempts cross-patient access):** A patient (`patient_alice`) attempts to read another patient's record (`record_002`) to test horizontal privilege escalation (BOLA / IDOR).
7. **Scenario 7 (Insufficient security clearance):** A user with insufficient security clearance (Clearance 2 / Internal) attempts to access a Confidential record (Sensitivity 3).
8. **Scenario 8 (Administrator access without audit purpose):** A system administrator (`admin_001`) attempts to read a clinical record without an explicit `audit` purpose (e.g. declared purpose is `treatment`).

---

## 5. Empirical Results

The table below presents the actual measurements recorded during the latest individual scenario evaluation (a separate sixth execution of `evaluation/compare_models.py` exported to `evaluation/evaluation_results.csv`):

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

*Note: All latency figures are reported in microseconds ($\mu\text{s}$). As noted in Section 3.2, these individual scenario measurements derive from a separate sixth evaluation run and should not be confused with the multi-run benchmark averages presented below.*

---

## 6. Performance Comparison

### 6.1 Five-Run Benchmark Averages
To reduce timing noise and operating system jitter, five full benchmark runs were conducted and logged in `evaluation/benchmark_runs.txt`. The computed average decision latencies across all five runs are:

- **RBAC:** **0.3196 $\mu\text{s}$** ($0.00032\text{ ms}$)
- **ReBAC:** **0.3758 $\mu\text{s}$** ($0.00038\text{ ms}$)
- **ABAC:** **0.9900 $\mu\text{s}$** ($0.00099\text{ ms}$)

### 6.2 Latency Analysis
1. **RBAC exhibits the lowest execution latency (0.3196 $\mu\text{s}$):** Access decisions rely on dictionary lookups and set-membership checks (`action in ROLE_PERMISSIONS[role]`), minimizing computational instructions.
2. **ReBAC exhibits near-RBAC speed (0.3758 $\mu\text{s}$):** ReBAC incurs only $0.0562\text{ }\mu\text{s}$ of additional overhead compared to RBAC. It performs dictionary key lookups to locate patient relationship entries, followed by linear list-membership checks.
3. **ABAC exhibits the highest latency (0.9900 $\mu\text{s}$):** ABAC is approximately 3.1 times slower than RBAC. This is expected because the ABAC Policy Decision Point (PDP) must evaluate multiple multi-dimensional conditions: parsing and validating time strings against the 08:00–18:00 window, comparing numeric clearance levels against record sensitivity, performing department string equality checks, verifying patient assignment lists, and validating purpose strings.
4. **Local Prototype vs Cloud Latency:** All measurements reflect in-memory Python execution on a local machine. In a cloud environment (e.g., using AWS S3, DynamoDB, or remote identity providers), network transit times (typically 5–50 ms) will dominate over in-memory microsecond decision times.

---

## 7. Security Comparison

| Security Dimension | RBAC (`access_control.py`) | ABAC (`abac.py`) | ReBAC (`rebac.py`) |
|:---|:---|:---|:---|
| **Authorization Basis** | Role-based permissions with patient ownership checks. | Multi-attribute policy rules (role, dept, assignment, clearance, time, purpose). | Explicit relationships between healthcare professionals and patients. |
| **BOLA / IDOR Protection** | Enforces patient ownership, but does not enforce doctor assignment. | High: verifies patient assignment, department matching, and patient ID. | High: verifies direct relationship edges (doctor assignment / care team). |
| **Contextual Awareness** | None: ignores time of day and purpose of access. | High: evaluates access hours (08:00–18:00) and access purpose (`treatment` vs `audit`). | None: focuses on relationship membership rather than environmental context. |
| **Data Classification** | None: treats all records identically regardless of sensitivity. | High: enforces user clearance $\ge$ record sensitivity (Levels 1–4). | None: does not evaluate clearance or sensitivity levels. |
| **Least Privilege Enforcement** | Limited for clinical staff: doctors possess blanket read access to all patient records. | High: access restricted to assigned records, matching department, clearance, and hours. | High: access strictly restricted to assigned patients and care-team members. |

### 7.1 Key Security Findings

#### Scenario 2: Unassigned Doctor Access (RBAC Limitation)
In Scenario 2, RBAC permitted `doctor_001` to read `record_002`, even though `record_002` belongs to `patient_002`, who is not under `doctor_001`'s care. This highlights a fundamental limitation of traditional role-only RBAC in healthcare: role permissions are coarse-grained and hospital-wide. Conversely, **ABAC** and **ReBAC** both denied this request—ABAC because `patient_002` was absent from the doctor's `assigned_patient_ids` attribute, and ReBAC because no clinical assignment edge existed between `doctor_001` and `patient_002`.

#### Scenario 7: Insufficient Security Clearance (Model Applicability)
Scenario 7 is **Not Applicable (N/A)** to RBAC and ReBAC because neither model incorporates security clearance or record sensitivity into its policy logic. Only **ABAC** evaluated this condition, successfully denying access because the doctor's clearance (Level 2 / Internal) was lower than the record's sensitivity (Level 3 / Confidential).

#### Scenario 8: Administrator Access Without Audit Purpose (Differing Denial Reasons)
In Scenario 8, the models demonstrated distinctly different policy behaviors:
- **RBAC permitted access (0.312 $\mu\text{s}$):** RBAC grants administrators blanket read permissions across all records, ignoring the declared access purpose. This represents an over-privileged access condition.
- **ABAC denied access (0.865 $\mu\text{s}$):** ABAC specifically evaluated the environmental `purpose` attribute, denying access because administrators are restricted to purpose `audit`, whereas the declared purpose was `treatment`.
- **ReBAC denied access (0.281 $\mu\text{s}$):** ReBAC denied access for a completely different reason: the administrator possessed no clinical care-team relationship with the patient, triggering default-deny (fail-closed) behavior.

---

## 8. Flexibility Comparison

- **RBAC (Limited Flexibility):** Permissions are tied directly to static roles. Accommodating clinical distinctions (e.g., distinguishing cardiology doctors from pediatric doctors, or primary doctors from consulting doctors) requires creating specialized roles (`CardiologyDoctor`, `PediatricDoctor`), leading to administrative **role explosion**.
- **ABAC (High Flexibility):** Highly adaptable to dynamic healthcare scenarios. Policies can incorporate contextual constraints (e.g., emergency overrides, shifts, declared purpose) without modifying user roles.
- **ReBAC (Relationship-Centric Flexibility):** Highly flexible for collaborative, team-based clinical care. When patient care is transferred or consulting nurses join a care team, administrators simply update the patient's relationship lists (`doctor_ids`, `nurse_ids`). No policy code or role definitions need alteration.

---

## 9. Complexity Comparison

- **RBAC (Low Implementation Complexity):** Easy to implement and audit using a role-permission mapping dictionary. However, managing hundreds of specialized roles in a large hospital enterprise becomes difficult to govern.
- **ABAC (Higher Implementation Complexity):** Requires defining, storing, and synchronizing multiple attribute types across identity systems and electronic health records (EHR). Authoring and auditing complex boolean policies requires rigorous testing to avoid unintended access gaps or conflicts.
- **ReBAC (Moderate Implementation Complexity):** In this prototype, relationships are represented using Python dictionaries and lists. Managing relationship data is straightforward for small deployments, but enterprise-scale implementations require dedicated relationship services, graph-indexing stores, and automated lifecycle management for care-team updates.

---

## 10. Scalability Discussion

### 10.1 Algorithmic Complexity in the Local Prototype
- **RBAC:** Employs Python dictionary and set lookups, which provide average $O(1)$ time complexity.
- **ReBAC:** Employs dictionary lookups to find patient relationship records ($O(1)$ average), followed by linear list-membership checks (`doctor_id in doctor_ids`), which run in $O(N)$ time where $N$ is the number of doctors or nurses assigned to that patient. In enterprise deployments with large care teams, relationship lookups should use hash sets or indexed database queries to maintain $O(1)$ performance.
- **ABAC:** Evaluates a series of attribute checks, running in $O(K)$ time where $K$ is the number of policy predicates.

### 10.2 Enterprise and Cloud Scalability Considerations
- **RBAC:** Suffers from administrative scalability limits (role explosion) as organizational complexity grows.
- **ABAC:** Scales well in terms of policy expressiveness, but Policy Decision Points (PDP) may experience latency bottlenecks if attributes must be retrieved dynamically across distributed microservices.
- **ReBAC:** Scales naturally with collaborative organizational workflows, but deep relationship traversals (e.g., Hospital $\rightarrow$ Department $\rightarrow$ Unit $\rightarrow$ Care Team $\rightarrow$ Patient) require specialized graph indexing or caching services.

> **Evaluation Limitation:** This project evaluated eight targeted scenarios using in-memory synthetic data. Large-scale concurrent-user testing was not performed; therefore, scalability assessments are based on algorithmic analysis and theoretical principles.

---

## 11. Limitations

1. **Local Prototype Timing:** Benchmark measurements reflect local in-memory Python operations. They do not represent AWS cloud performance, which will be influenced by network latency, TLS handshakes, database round trips, and cloud service throttling.
2. **Synthetic Data Scope:** The prototype operates on synthetic test identities and records. It does not reflect the scale, historical depth, or messiness of real-world Electronic Health Record (EHR) databases.
3. **Simulated Authentication:** User identities are looked up in trusted in-memory dictionaries. The prototype does not implement cryptographic user authentication (such as OAuth 2.0, OpenID Connect, or JWT validation).
4. **No Active Cloud Infrastructure:** AWS integration (Amazon S3 private buckets, AWS IAM policies, Python `boto3`) has not yet been implemented and represents proposed future work.
5. **No Large-Scale Concurrent Testing:** Measurements reflect sequential, single-decision execution rather than multi-threaded or distributed concurrent load testing.
6. **Regulatory Compliance Status:** The prototype explores access-control concepts relevant to HIPAA and GDPR principles, but is not certified as compliant with any healthcare regulatory standard.

---

## 12. Conclusion & Recommendations

This comparative evaluation analyzed the implementation, security, and performance characteristics of RBAC, ABAC, and ReBAC using a local Python prototype and synthetic healthcare records.

### 12.1 Answering Research Question 1 (Implementation)
- **RBAC** provides a simple, computationally efficient baseline mechanism ($0.3196\text{ }\mu\text{s}$ average latency), but fails to enforce granular clinical assignment boundaries (permitting unassigned doctor access in Scenario 2).
- **ABAC** successfully enforces complex, context-aware constraints ($0.9900\text{ }\mu\text{s}$ average latency), evaluating data sensitivity, operating hours, and declared purpose to support principles like "minimum necessary" access.
- **ReBAC** naturally models clinical workflows ($0.3758\text{ }\mu\text{s}$ average latency), enforcing care-team boundaries to eliminate unassigned staff access without role explosion.

### 12.2 Answering Research Question 2 (Comparative Balance)
No single access-control model is optimal in isolation:
- **RBAC** offers superior speed but insufficient clinical granularity.
- **ABAC** offers superior policy expressiveness and context governance, but incurs higher computational latency and administrative complexity.
- **ReBAC** strikes an effective operational balance between low decision latency and precise entity-to-entity relationship scoping.

### 12.3 Proposed Future Direction: Hybrid Architecture
As a proposed architectural improvement for future cloud healthcare implementations, an organization could explore a **Hybrid ABAC and ReBAC Model**:
- **ReBAC as the Primary Relationship Gate:** Validates whether an active clinical care-team relationship exists between the practitioner and the patient.
- **ABAC as the Contextual Governance Layer:** Evaluates environmental attributes (permitted working hours, emergency override flags, declared purpose) and data sensitivity clearance.

*Note: This hybrid model is a conceptual architectural recommendation arising from this evaluation; it has not been implemented or benchmarked in the current prototype.*
