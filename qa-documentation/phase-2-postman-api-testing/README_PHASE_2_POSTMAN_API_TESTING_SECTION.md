# Spring PetClinic QA Testing Project - Phase 2 Postman API Testing

This package contains the Phase 2 Postman API testing documentation and starter Postman files for the Spring PetClinic REST backend.

## Before Starting

Make sure the backend is running:

```text
http://localhost:9966/petclinic/
```

The Postman base URL is:

```text
http://localhost:9966/petclinic/api
```

## Files Included

```text
postman/
├── PetClinic_Phase_2_Postman_API_Testing.postman_collection.json
└── PetClinic_Local_Environment.postman_environment.json

qa-documentation/
└── phase-2-postman-api-testing/
    ├── 01-api-test-plan.md
    ├── 02-api-test-scenarios.md
    ├── 03-postman-test-cases.md
    ├── 04-negative-api-test-cases.md
    ├── 05-api-bug-reports-and-findings.md
    ├── 06-phase-2-summary-report.md
    └── screenshots/
```

## How to Import Into Postman

1. Open Postman.
2. Click Import.
3. Import the collection file.
4. Import the environment file.
5. Select `PetClinic Local Environment`.
6. Run the requests one by one.

## Important Note About Authentication

If a request returns `401 Unauthorized`, use Basic Auth in Postman:

```text
Username: user
Password: the generated password shown in the backend terminal
```

The generated password changes when the backend restarts.

## Recommended Execution Order

Run the positive requests first because some later requests depend on saved IDs:

1. API-001 List Owners
2. API-003 Add Owner
3. API-004 Update Owner
4. API-005 Get Updated Owner
5. API-008 Add Pet To Created Owner
6. API-009 Update Created Pet
7. API-010 Get Updated Pet
8. API-012 Add Visit To Created Pet
9. API-013 Get Created Visit
10. API-014 Update Created Visit
11. Reference data tests
12. Negative API tests

## Screenshot Evidence

Save important screenshots in:

```text
qa-documentation/phase-2-postman-api-testing/screenshots/
```
