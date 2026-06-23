# Phase 1 Test Plan - Spring PetClinic Manual Testing

## Project Name

Spring PetClinic Full-Stack QA Testing Project

## Application Under Test

Spring PetClinic

## Application URLs

| Area | URL |
|---|---|
| Frontend | http://localhost:4200/ |
| Backend API | http://localhost:9966/petclinic/ |
| Swagger UI | http://localhost:9966/petclinic/swagger-ui.html |

## Testing Phase

Phase 1: Manual Functional Testing

## Testing Objective

The objective of this phase is to manually test the main user workflows of the Spring PetClinic application through the frontend UI. The testing focuses on navigation, owner management, pet management, visit management, veterinarian pages, form validation, and negative scenarios.

## Scope

The following areas are included in this phase:

- Homepage navigation
- Owners page
- Owner search
- Add owner
- Edit owner
- Owner details
- Add pet
- Edit pet
- Add visit
- Veterinarians page
- Form validation
- Negative and edge cases

## Out of Scope

The following areas are not included in this phase:

- API testing
- Postman testing
- Database validation
- Pytest automation
- UI automation
- Performance testing
- Security testing

These areas will be tested in later phases.

## Test Environment

| Item | Value |
|---|---|
| Operating System | Windows |
| Browser | Chrome |
| Backend | Spring PetClinic REST |
| Frontend | Spring PetClinic Angular |
| Backend Port | 9966 |
| Frontend Port | 4200 |
| Database | H2 in-memory database |

## Test Data

The application uses sample PetClinic data loaded by the backend. Additional test data will be created manually through the frontend during testing.

Suggested manual test owner:

| Field | Value |
|---|---|
| First Name | Alex |
| Last Name | Carter |
| Address | 123 Test Street |
| City | Kirksville |
| Telephone | 6601234567 |

Suggested manual test pet:

| Field | Value |
|---|---|
| Name | Max |
| Birth Date | 2021-05-10 |
| Type | Dog |

Suggested manual test visit:

| Field | Value |
|---|---|
| Date | 2026-06-20 |
| Description | General wellness check |

## Test Approach

Manual testing will be performed by using the application through the browser. Each test case will include clear steps, expected results, actual results, status, notes, and screenshot evidence where needed.

## Test Status Values

| Status | Meaning |
|---|---|
| Pass | The actual result matches the expected result |
| Fail | The actual result does not match the expected result |
| Blocked | The test cannot be completed because of an environment or setup issue |
| Not Run | The test has not been executed yet |
| Needs Improvement | The feature works, but behavior could be improved |

## Screenshot Evidence

Screenshots will be saved in the following folder:

```text
qa-documentation/phase-1-manual-testing/screenshots/
```

## Risks and Assumptions

| Item | Description |
|---|---|
| Backend dependency | The frontend depends on the REST backend running on port 9966 |
| Database reset | The H2 in-memory database may reset when the backend restarts |
| Local environment | Results may vary if backend or frontend is not running correctly |
| Test data | Some records may already exist from sample data or previous tests |

## Entry Criteria

- Backend application is running successfully
- Frontend application is running successfully
- Browser can open `http://localhost:4200/`
- Manual test documentation is created

## Exit Criteria

- Manual functional test cases are executed
- Negative and edge test cases are executed
- Actual results and statuses are recorded
- Bugs or observations are documented
- Phase 1 summary report is completed

## Tester

Enyetullah Rahimullah
