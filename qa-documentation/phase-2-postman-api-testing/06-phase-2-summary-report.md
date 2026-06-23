# Phase 2 Summary Report - Spring PetClinic Postman API Testing

## Project Name

Spring PetClinic Full-Stack QA Testing Project

## Phase

Phase 2: Postman API Testing

## Application URLs

| Area | URL |
|---|---|
| Backend API Root | http://localhost:9966/petclinic/api |
| Swagger UI | http://localhost:9966/petclinic/swagger-ui.html |

## Test Execution Summary

| Test Type | Total | Passed | Failed | Blocked | Needs Improvement | Not Run |
|---|---:|---:|---:|---:|---:|---:|
| Postman API Test Cases | 19 | 19 | 0 | 0 | 0 | 0 |
| Negative API Test Cases | 8 | 8 | 0 | 0 | 0 | 0 |
| Overall | 27 | 27 | 0 | 0 | 0 | 0 |

## Areas Tested

| Area | Status | Notes |
|---|---|---|
| Owners API | Pass | Owner list, get, create, update, and retrieve updated owner requests passed |
| Pets API | Pass | Pet list, get, create, update, and retrieve updated pet requests passed |
| Visits API | Pass | Visit list, create, get, and update requests passed |
| Pet Types API | Pass | Pet type list and get by ID requests passed |
| Veterinarians API | Pass | Veterinarian list and get by ID requests passed |
| Specialties API | Pass | Specialty list request passed |
| Negative API Tests | Pass | Non-existing IDs, missing required fields, invalid telephone input, and invalid route tests passed |

## Screenshot Evidence

| Evidence | File |
|---|---|
| List owners request | `screenshots/api-001-list-owners.png` |
| Add owner request | `screenshots/api-003-add-owner.png` |
| Add pet request | `screenshots/api-008-add-pet.png` |
| Add visit request | `screenshots/api-012-add-visit.png` |
| List vets request | `screenshots/api-017-list-vets.png` |
| Non-existing owner negative test | `screenshots/neg-001-non-existing-owner.png` |
| Invalid telephone negative test | `screenshots/neg-003-invalid-telephone.png` |

## Bugs Found

No confirmed API bugs were found during Phase 2 Postman API testing.

| Bug ID | Title | Severity | Status |
|---|---|---|---|
| N/A | No confirmed API bugs found | N/A | N/A |

## Final Result

Phase 2 Postman API testing was completed successfully. All 27 API test cases passed, with 0 failed, 0 blocked, 0 needing improvement, and 0 not run.

## Phase 2 Conclusion

Phase 2 testing confirmed that the tested Spring PetClinic REST API workflows worked as expected in the local test environment. The tested areas included owners, pets, visits, pet types, veterinarians, specialties, validation handling, non-existing resource handling, and invalid route handling.

