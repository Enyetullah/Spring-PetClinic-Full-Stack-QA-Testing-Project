# Phase 1 Summary Report - Spring PetClinic Manual Testing

## Project Name

Spring PetClinic Full-Stack QA Testing Project

## Phase

Phase 1: Manual Functional Testing

## Application URLs

| Area | URL |
|---|---|
| Frontend | http://localhost:4200/ |
| Backend API | http://localhost:9966/petclinic/ |
| Swagger UI | http://localhost:9966/petclinic/swagger-ui.html |

## Test Execution Summary

| Test Type | Total | Passed | Failed | Blocked | Needs Improvement | Not Run |
|---|---:|---:|---:|---:|---:|---:|
| Manual Functional Test Cases | 30 | 30 | 0 | 0 | 0 | 0 |
| Negative and Edge Test Cases | 20 | 20 | 0 | 0 | 0 | 0 |
| Overall | 50 | 50 | 0 | 0 | 0 | 0 |

## Areas Tested

| Area | Status | Notes |
|---|---|---|
| Homepage | Pass | Homepage loaded successfully |
| Navigation | Pass | Main navigation and browser navigation worked as expected |
| Owner Search | Pass | Existing, newly added, blank, and non-existing owner searches were handled as expected |
| Add Owner | Pass | New owner was created successfully |
| Edit Owner | Pass | Existing owner information was updated successfully |
| Owner Details | Pass | Owner details displayed complete information |
| Add Pet | Pass | Pet was added successfully to an owner |
| Edit Pet | Pass | Existing pet information was updated successfully |
| Add Visit | Pass | Visit was added successfully for a pet |
| Veterinarians Page | Pass | Veterinarian records displayed successfully |
| Form Validation | Pass | Required field and invalid input validations behaved as expected |
| Negative and Edge Cases | Pass | Invalid inputs, blank inputs, invalid route, backend unavailable behavior, and refresh behavior were tested successfully |
| Page Refresh | Pass | Application remained usable after refresh |
| Frontend/Backend Communication | Pass | Frontend loaded data from the backend successfully |

## Screenshot Evidence

| Evidence | File |
|---|---|
| Homepage loaded successfully | `screenshots/tc-001-homepage.png` |
| Owner search page | `screenshots/tc-004-owner-search.png` |
| Search existing owner | `screenshots/tc-005-search-owner.png` |
| Owner details page | `screenshots/tc-006-owner-details.png` |
| Add owner workflow | `screenshots/tc-008-add-owner.png` |
| Edit owner workflow | `screenshots/tc-011-edit-owner.png` |
| Add pet workflow | `screenshots/tc-014-add-pet.png` |
| Edit pet workflow | `screenshots/tc-016-edit-pet.png` |
| Add visit workflow | `screenshots/tc-018-add-visit.png` |
| Veterinarians page | `screenshots/tc-020-vets-page.png` |
| End-to-end workflow | `screenshots/tc-028-end-to-end-workflow.png` |
| Empty owner form validation | `screenshots/net-001-empty-owner-form.png` |
| Invalid telephone validation | `screenshots/net-007-invalid-phone.png` |
| Non-existing owner search | `screenshots/net-009-no-owner-found.png` |
| Backend stopped behavior | `screenshots/net-019-backend-stopped.png` |

## Bugs Found

No confirmed bugs were found during Phase 1 manual testing.

| Bug ID | Title | Severity | Status |
|---|---|---|---|
| N/A | No confirmed bugs found | N/A | N/A |

## Final Result

Phase 1 manual functional testing was completed successfully. All 50 test cases passed, with 0 failed, 0 blocked, 0 needing improvement, and 0 not run.

## Phase 1 Conclusion

Phase 1 manual testing confirmed that the main Spring PetClinic frontend workflows and negative/edge case behaviors worked as expected in the local test environment. The tested workflows included homepage loading, navigation, owner search, owner creation, owner editing, pet creation, pet editing, visit creation, veterinarian page display, form validation, invalid input handling, invalid route handling, page refresh behavior, and frontend/backend communication.

