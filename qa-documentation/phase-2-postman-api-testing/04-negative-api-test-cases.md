# Phase 2 Negative API Test Cases - Spring PetClinic

## Negative API Test Summary

| Total Test Cases | Passed | Failed | Blocked | Needs Improvement | Not Run |
|---:|---:|---:|---:|---:|---:|
| 8 | 8 | 0 | 0 | 0 | 0 |

## Negative API Test Cases

| Test Case ID | Request Name | Method | Endpoint | Expected Result | Actual Result | Status | Evidence |
|---|---|---|---|---|---|---|---|
| NEG-001 | Get Non Existing Owner | GET | `/owners/999999` | Status 404 or clear not-found response | Passed. The API returned a not-found response for a non-existing owner ID. | Pass | `screenshots/neg-001-non-existing-owner.png` |
| NEG-002 | Add Owner Missing First Name | POST | `/owners` | Status 400 and validation error | Passed. The API rejected the request and returned a validation error for the missing first name. | Pass |  |
| NEG-003 | Add Owner Invalid Telephone | POST | `/owners` | Status 400 and validation error | Passed. The API rejected the invalid telephone input and returned a validation error. | Pass | `screenshots/neg-003-invalid-telephone.png` |
| NEG-004 | Get Non Existing Pet | GET | `/pets/999999` | Status 404 or clear not-found response | Passed. The API returned a not-found response for a non-existing pet ID. | Pass |  |
| NEG-005 | Add Pet Missing Name | POST | `/owners/{{created_owner_id}}/pets` | Status 400 and validation error | Passed. The API rejected the request and returned a validation error for the missing pet name. | Pass |  |
| NEG-006 | Get Non Existing Visit | GET | `/visits/999999` | Status 404 or clear not-found response | Passed. The API returned a not-found response for a non-existing visit ID. | Pass |  |
| NEG-007 | Add Visit Missing Description | POST | `/owners/{{created_owner_id}}/pets/{{created_pet_id}}/visits` | Status 400 and validation error | Passed. The API rejected the request and returned a validation error for the missing visit description. | Pass |  |
| NEG-008 | Invalid Route | GET | `/invalid-route-xyz` | Status 404 or clear error response | Passed. The API returned a clear error response for the invalid route. | Pass |  |

## Notes

All 8 negative API test cases passed successfully.

The API handled non-existing resource IDs, missing required fields, invalid telephone input, and invalid route requests as expected.

No confirmed API bugs were found during negative API testing.
