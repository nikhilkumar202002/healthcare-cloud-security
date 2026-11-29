# Comparative Evaluation Report: RBAC, ABAC, and ReBAC for Healthcare Cloud Data Security

**Degree Programme:** MSc Cyber Security  
**Project Title:** Access Controls for Cloud Data: Implementation & Analysis  
**Date of Evaluation:** November 2026  
**Environment:** macOS (Darwin), Python 3.15.2, pytest 9.2.0, VS Code  

---

## 1. Introduction

Access control mechanisms constitute the primary defense boundary protecting sensitive electronic Protected Health Information (ePHI) in cloud storage environments. Regulatory standards such as the Health Insurance Portability and Accountability Act (HIPAA) and the EU General Data Protection Regulation (GDPR) require healthcare organizations to enforce strict access governance, data segregation, and the principle of least privilege.

This report presents a comparative evaluation of three access control models implemented for a synthetic healthcare cloud security system:
1. **Role-Based Access Control (RBAC)**
2. **Attribute-Based Access Control (ABAC)**
3. **Relationship-Based Access Control (ReBAC)**

The evaluation is based on actual, measured evidence gathered from running reproducible test scenarios and benchmarking execution latencies on local Python prototypes.

---

## 2. Evaluation Objectives

The evaluation is designed to answer the two primary MSc research questions:

1. **Research Question 1 (RQ1):** *How can RBAC, ABAC and ReBAC be implemented to ensure secure and authorised access to sensitive healthcare data in a cloud environment?*
2. **Research Question 2 (RQ2):** *Which of the three access-control models provides the best balance of security, flexibility, complexity, and performance for protecting healthcare data in the cloud?*

Specific criteria examined include:
- **Security:** Granularity of authorization, protection against Broken Object Level Authorization (BOLA / IDOR), least privilege enforcement, and default-deny (fail-closed) behavior.
- **Flexibility:** Policy adaptability to complex clinical constraints (department scoping, time-of-day limits, access purpose).
- **Complexity:** Implementation overhead, policy maintenance burden, and the risk of role explosion.
- **Performance:** Decision evaluation latency measured in microseconds ($\mu\text{s}$) across identical workloads.
- **Scalability:** Computational and administrative scaling behavior when expanding users, records, and relationships.

---

## 3. Testing Methodology

### 3.1 Benchmark Design
- **High-Resolution Timing:** Measurements were gathered using Python's monotonic high-precision timer `time.perf_counter()`.
- **Mitigating Noise:** Each test scenario executed **10,000 iterations** following **500 warm-up cycles** to ensure bytecode compilation and CPU cache stabilization.
- **Isolated Decision Logic:** File I/O, console printing, and network communications were strictly excluded from timed code blocks to isolate pure policy decision overhead.
- **Benchmarking Script:** Automated via `evaluation/compare_models.py` and exported directly to `evaluation/evaluation_results.csv`.

---

## 4. Test Scenarios

The evaluation evaluated eight realistic clinical scenarios against synthetic healthcare entities:

1. **Scenario 1:** Assigned doctor (`doctor_001`) reads an assigned patient's record (`record_001`).
2. **Scenario 2:** Unassigned doctor (`doctor_001`) attempts to read another patient's record (`record_002`).
3. **Scenario 3:** Assigned care-team nurse (`nurse_001`) reads a patient's record (`record_001`).
4. **Scenario 4:** Nurse (`nurse_001`) attempts an unauthorized `update` on a patient's record (`record_001`).
5. **Scenario 5:** Patient (`patient_alice`) reads their own healthcare record (`record_001`).
6. **Scenario 6:** Patient (`patient_alice`) attempts cross-patient access to another patient's record (`record_002`).
7. **Scenario 7:** User with insufficient security clearance (Clearance 2 / Internal) attempts to access a Confidential record (Sensitivity 3).
8. **Scenario 8:** System administrator (`admin_001`) attempts to read a clinical record without an explicit `audit` purpose.

---

## 5. Empirical Results

The empirical results generated from running the evaluation suite (`compare_models.py`) are presented below:

| ID | Scenario Description | RBAC Decision | RBAC Latency ($\mu\text{s}$) | ABAC Decision | ABAC Latency ($\mu\text{s}$) | ReBAC Decision | ReBAC Latency ($\mu\text{s}$) |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1** | Assigned doctor reads patient record | **ALLOWED** | 0.386 | **ALLOWED** | 1.344 | **ALLOWED** | 0.501 |
| **2** | Unassigned doctor attempts access | **ALLOWED** *(Security Gap)* | 0.356 | **DENIED** | 1.231 | **DENIED** | 0.417 |
| **3** | Assigned nurse reads patient record | **ALLOWED** | 0.328 | **ALLOWED** | 1.213 | **ALLOWED** | 0.451 |
| **4** | Nurse attempts to update record | **DENIED** | 0.322 | **DENIED** | 0.860 | **DENIED** | 0.292 |
| **5** | Patient reads own record | **ALLOWED** | 0.343 | **ALLOWED** | 0.960 | **ALLOWED** | 0.346 |
| **6** | Patient attempts cross-patient access (BOLA) | **DENIED** | 0.351 | **DENIED** | 0.953 | **DENIED** | 0.352 |
| **7** | Insufficient security clearance | **N/A** | N/A | **DENIED** | 0.685 | **N/A** | N/A |
| **8** | Administrator access without audit purpose | **ALLOWED** *(Coarse-Grained)* | 0.326 | **DENIED** | 0.877 | **DENIED** | 0.296 |

---

## 6. Performance Comparison

### Average Policy Evaluation Latency (per decision)

The following values represent the mean latency across five benchmark runs:

- **RBAC:** 0.3196 μs
- **ABAC:** 0.9900 μs
- **ReBAC:** 0.3758 μs

### Analysis of Latency

1. **RBAC has the lowest measured latency:** The implementation uses role-permission lookups to determine whether a user can perform a requested action. This results in relatively low execution overhead.

2. **ReBAC has slightly higher latency than RBAC:** The average difference between ReBAC and RBAC is 0.0562 μs. ReBAC checks whether the required relationship exists between a user and a patient. Its relationship membership checks use Python lists.

3. **ABAC has the highest measured latency:** Its average latency is approximately 3.1 times that of RBAC. This implementation evaluates several conditions, including user clearance, record sensitivity, department, patient assignment, access time and purpose.

4. **Local and cloud performance:** These measurements were collected using local Python implementations with in-memory synthetic data. They do not represent AWS or other cloud deployment performance. Actual cloud performance would also depend on network communication, storage access, authentication and infrastructure configuration.
## 7. Security Comparison

| Security Dimension | RBAC | ABAC | ReBAC |
|:---|:---|:---|:---|
| **Granularity** | Role-based permissions with patient ownership checks. | Fine-grained decisions based on multiple attributes. | Access based on relationships between users and patients. |
| **BOLA / IDOR Protection** | Patient ownership is checked, but doctor assignment is not enforced. | Checks patient assignment and other relevant attributes. | Checks whether an authorised relationship exists. |
| **Contextual Awareness** | Does not evaluate access time or declared purpose. | Evaluates access time and purpose. | Focuses on relationship membership rather than environmental context. |
| **Data Classification** | Does not evaluate record sensitivity or user clearance. | Compares user clearance with record sensitivity. | Does not evaluate clearance levels. |
| **Least Privilege Enforcement** | Limited for doctors because the read permission is not restricted to assigned patients. | Restricts access using department, assignment, clearance and other policy conditions. | Restricts access using explicit care-team relationships. |

### Key Security Finding (Scenario 2)

In Scenario 2, the RBAC implementation allowed `doctor_001` to read `record_002`, even though the doctor was not assigned to the patient associated with that record. This occurred because the doctor's role includes the general `read` permission, while the implementation does not check doctor-patient assignment.

The RBAC implementation does, however, enforce patient ownership checks. For example, a patient cannot access another patient's record through the tested RBAC policy.

ABAC denied the unassigned doctor's request because the patient assignment condition was not satisfied. ReBAC also denied the request because no relationship existed between the doctor and the patient.

These results demonstrate that, under the policies implemented and scenarios tested, ABAC and ReBAC provide more granular doctor-patient access control than the current RBAC implementation.

## 8. Flexibility Comparison

- **RBAC (Limited Flexibility):** RBAC provides a straightforward way to assign permissions according to user roles. However, the current implementation does not distinguish between assigned and unassigned patients for doctors. More specialised roles could be introduced to represent different responsibilities, although this may increase role-management complexity.

- **ABAC (High Flexibility):** The implemented ABAC model evaluates multiple attributes, including user role, department, patient assignment, security clearance, record sensitivity, access time and declared purpose. These conditions allow more detailed access decisions without requiring a separate role for every situation. Additional conditions, such as emergency access or location restrictions, could be explored in future development.

- **ReBAC (Relationship-Based Flexibility):** The implemented ReBAC model grants access according to relationships between users and patients. Doctor and nurse assignments are represented using relationship lists. Changes to these relationships can alter access decisions without changing the main authorisation rules. More complex relationship structures and graph-based infrastructure could be investigated in future work.

## 9. Complexity Comparison

- **RBAC (Low Implementation Complexity):** RBAC is relatively straightforward to implement because permissions are assigned to predefined roles. The permissions can be represented using a role-permission mapping. However, managing a large number of specialised roles may increase administrative complexity as an organisation grows.

- **ABAC (Higher Implementation Complexity):** ABAC requires several attributes and policy conditions to be evaluated for each access request. In this project, these include role, department, patient assignment, clearance, record sensitivity, access time and purpose. Maintaining accurate attributes and consistent policies can become challenging in larger systems.

- **ReBAC (Moderate Implementation Complexity):** ReBAC requires relationships between users and patients to be represented and maintained. The current prototype uses Python dictionaries and lists to store these relationships. This is manageable for a small prototype, but larger systems may require dedicated relationship storage, indexing and more advanced relationship management.

## 10. Scalability Discussion

- **Local Prototype Scalability:** The current implementation uses in-memory Python data structures. RBAC uses dictionary and set lookups, which generally have average O(1) lookup complexity. ReBAC uses dictionaries to locate relationship data and lists to check relationship membership; list membership can take O(n) time as the number of relationships increases. ABAC evaluates multiple policy conditions, and its execution cost depends on the number and type of attributes and checks involved.

- **RBAC:** RBAC can be computationally efficient because access decisions are based on role-permission mappings. However, managing many specialised roles and permissions may increase administrative complexity in larger healthcare organisations.

- **ABAC:** ABAC supports detailed access policies, but evaluating multiple attributes may increase processing requirements. In a larger deployment, retrieving attributes from external identity or healthcare systems could also introduce additional overhead.

- **ReBAC:** ReBAC represents user-patient relationships directly. As the number of users, patients and relationships increases, relationship storage and lookup efficiency become important. Larger deployments may benefit from indexed relationship storage, caching or specialised relationship services.

**Evaluation limitation:** This project has not conducted large-scale load testing with millions of users, records or relationships. Therefore, the scalability discussion is based on the implementation structure and theoretical considerations rather than measured large-scale performance.

## 11. Limitations

1. **Local Prototype and Performance Measurements:** All benchmarks were conducted on a local macOS environment using Python and in-memory synthetic data. The measurements represent local policy evaluation time only. They do not include cloud network communication, database operations or external authentication services.

2. **Synthetic Data Scope:** The prototype uses a limited set of synthetic users, relationships and healthcare records. It does not represent the scale or complexity of a production Electronic Health Record (EHR) system.

3. **No Active Cloud Deployment:** AWS integration has not yet been implemented or tested. Services and technologies such as Amazon S3, AWS IAM, DynamoDB and boto3 are part of the proposed future cloud implementation.

4. **Limited Scalability Testing:** The evaluation uses eight access-control scenarios and does not include large-scale load testing with increasing numbers of users, records or relationships.

5. **Prototype Authentication:** The implementation focuses on authorisation decisions using predefined test users. It does not provide a complete production authentication system using mechanisms such as OAuth 2.0 or OpenID Connect.

## 12. Conclusion

This comparative evaluation examined the implementation and performance of RBAC, ABAC and ReBAC using a local Python healthcare access-control prototype. The results provide evidence from the eight implemented test scenarios.

1. **Answering RQ1 (Implementation):**
   - RBAC provides a simple approach to managing permissions through predefined user roles. However, the current implementation does not enforce doctor-patient assignment.
   - ABAC evaluates multiple attributes, including department, patient assignment, security clearance, record sensitivity, access time and declared purpose.
   - ReBAC uses explicit relationships between healthcare users and patients to determine whether access is authorised.

2. **Answering RQ2 (Comparative Evaluation):**
   - No single access-control model is superior in every evaluation category.
   - RBAC achieved the lowest five-run average latency of 0.3196 μs, but allowed the unassigned doctor access in Scenario 2.
   - ABAC achieved a five-run average latency of 0.9900 μs and demonstrated fine-grained attribute-based access decisions in the tested scenarios.
   - ReBAC achieved a five-run average latency of 0.3758 μs and denied access when the required doctor-patient relationship was absent.

3. **Overall Recommendation:**
   - A hybrid approach combining ReBAC and ABAC could be explored for healthcare cloud systems. ReBAC could manage patient-care-team relationships, while ABAC could evaluate contextual conditions such as access purpose, time and data sensitivity.
   - This is a proposed architectural recommendation. It has not yet been implemented or evaluated as a combined model in the current prototype.

The findings are limited to the implemented Python prototype, synthetic test data and local benchmark environment. Future work can extend the project towards private AWS S3 storage, cloud-based identity and permission management, and larger-scale performance testing.

