# Spring PetClinic QA Testing Project - Phase 1 Manual Testing

This package contains the Phase 1 manual testing documentation for the Spring PetClinic Full-Stack QA Testing Project.

## Folder Location

Copy the `qa-documentation` folder into your main project folder:

```text
D:\projects\Spring Pet QA Test
```

After copying, the structure should look like this:

```text
Spring Pet QA Test/
│
├── spring-petclinic-rest/
├── spring-petclinic-angular/
│
└── qa-documentation/
    └── phase-1-manual-testing/
        ├── 01-test-plan.md
        ├── 02-test-scenarios.md
        ├── 03-manual-test-cases.md
        ├── 04-negative-and-edge-test-cases.md
        ├── 05-bug-reports-and-findings.md
        ├── 06-phase-1-summary-report.md
        └── screenshots/
```

## How to Use This Package

1. Keep the Spring PetClinic backend running.
2. Keep the Angular frontend running.
3. Open the frontend in the browser:

```text
http://localhost:4200/
```

4. Start executing the test cases in `03-manual-test-cases.md`.
5. Save important screenshots inside the `screenshots` folder.
6. Update each test case with:
   - Actual Result
   - Status
   - Notes
   - Evidence file name, if applicable

## Status Values

| Status | Meaning |
|---|---|
| Pass | Actual result matched expected result |
| Fail | Actual result did not match expected result |
| Blocked | Test could not be completed because of setup or environment issue |
| Not Run | Test has not been executed yet |
| Needs Improvement | Feature works, but behavior could be improved |

## Phase 1 Scope

This phase focuses only on manual frontend testing.

Included:
- Homepage
- Navigation
- Owner search
- Add owner
- Edit owner
- Add pet
- Edit pet
- Add visit
- Veterinarians page
- Form validation
- Negative and edge cases

Not included:
- Postman API testing
- Database validation
- Pytest API automation
- UI automation
- CI testing

Those will be completed in later phases.
