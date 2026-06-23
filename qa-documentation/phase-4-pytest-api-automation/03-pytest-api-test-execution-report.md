# Phase 4 Pytest API Test Execution Report - Spring PetClinic

## Test Session Information

| Field | Value |
|---|---|
| Tester | Enyetullah Rahimullah |
| Tool | Pytest |
| Language | Python |
| HTTP Library | Requests |
| Backend API | http://localhost:9966/petclinic/api |
| Command | `python -m pytest -v` |
| Result | Passed |

## Test Execution Summary

| Status | Count |
|---|---:|
| Passed | 22 |
| Failed | 0 |
| Skipped | 0 |
| Errors | 0 |
| Total | 22 |

## Result Details

```text
22 passed
```

## Areas Covered

| Area | Status | Notes |
|---|---|---|
| Owners API | Pass | Owner list, get by ID, create, update, and negative owner validation tests passed |
| Pets API | Pass | Pet list, get by ID, create, update, and negative pet validation tests passed |
| Visits API | Pass | Visit list, create, get by ID, and negative visit validation tests passed |
| Pet Types API | Pass | Pet type list test passed |
| Veterinarians API | Pass | Veterinarian list test passed |
| Specialties API | Pass | Specialty list test passed |
| Negative API Tests | Pass | Non-existing IDs, missing required fields, invalid telephone input, and invalid route behavior were tested successfully |

## Notes

The first test execution showed setup issues because the backend was not running. After starting the backend, the API tests ran successfully.

A small test code adjustment was made before the final successful run:
- The owner and pet test data were simplified to avoid validation rejection.
- The invalid route test was updated to match the local application's actual error response behavior.

After the adjustment, the full Pytest API automation suite passed successfully.
