# Phase 2 Postman API Test Cases - Spring PetClinic

## API Test Case Summary

| Total Test Cases | Passed | Failed | Blocked | Needs Improvement | Not Run |
|---:|---:|---:|---:|---:|---:|
| 19 | 19 | 0 | 0 | 0 | 0 |

## Postman API Test Cases

| Test Case ID | Request Name | Method | Endpoint | Expected Result | Actual Result | Status | Evidence |
|---|---|---|---|---|---|---|---|
| API-001 | List Owners | GET | `/owners` | Status 200 and owner data returned | Passed. The request returned status 200 and owner data was displayed successfully. | Pass | `screenshots/api-001-list-owners.png` |
| API-002 | Get Owner By ID | GET | `/owners/{{owner_id}}` | Status 200 and selected owner returned | Passed. The request returned status 200 and the selected owner record was displayed successfully. | Pass |  |
| API-003 | Add Owner | POST | `/owners` | Status 201 and new owner returned | Passed. A new owner was created successfully and the response returned the created owner data. | Pass | `screenshots/api-003-add-owner.png` |
| API-004 | Update Owner | PUT | `/owners/{{created_owner_id}}` | Status 204 or successful update response | Passed. The created owner was updated successfully. | Pass |  |
| API-005 | Get Updated Owner | GET | `/owners/{{created_owner_id}}` | Status 200 and updated owner data returned | Passed. The request returned status 200 and the updated owner data was displayed correctly. | Pass |  |
| API-006 | List Pets | GET | `/pets` | Status 200 and pet data returned | Passed. The request returned status 200 and pet data was displayed successfully. | Pass |  |
| API-007 | Get Pet By ID | GET | `/pets/{{pet_id}}` | Status 200 and selected pet returned | Passed. The request returned status 200 and the selected pet record was displayed successfully. | Pass |  |
| API-008 | Add Pet To Created Owner | POST | `/owners/{{created_owner_id}}/pets` | Status 201 and new pet returned | Passed. A new pet was added successfully to the created owner. | Pass | `screenshots/api-008-add-pet.png` |
| API-009 | Update Created Pet | PUT | `/owners/{{created_owner_id}}/pets/{{created_pet_id}}` | Status 204 or successful update response | Passed. The created pet was updated successfully. | Pass |  |
| API-010 | Get Updated Pet | GET | `/pets/{{created_pet_id}}` | Status 200 and updated pet data returned | Passed. The request returned status 200 and the updated pet data was displayed correctly. | Pass |  |
| API-011 | List Visits | GET | `/visits` | Status 200 and visit data returned | Passed. The request returned status 200 and visit data was displayed successfully. | Pass |  |
| API-012 | Add Visit To Created Pet | POST | `/owners/{{created_owner_id}}/pets/{{created_pet_id}}/visits` | Status 201 and new visit returned | Passed. A new visit was added successfully to the created pet. | Pass | `screenshots/api-012-add-visit.png` |
| API-013 | Get Created Visit | GET | `/visits/{{created_visit_id}}` | Status 200 and created visit returned | Passed. The request returned status 200 and the created visit data was displayed successfully. | Pass |  |
| API-014 | Update Created Visit | PUT | `/visits/{{created_visit_id}}` | Status 204 or successful update response | Passed. The created visit was updated successfully. | Pass |  |
| API-015 | List Pet Types | GET | `/pettypes` | Status 200 and pet types returned | Passed. The request returned status 200 and pet type data was displayed successfully. | Pass |  |
| API-016 | Get Pet Type By ID | GET | `/pettypes/{{pet_type_id}}` | Status 200 and selected pet type returned | Passed. The request returned status 200 and the selected pet type was displayed successfully. | Pass |  |
| API-017 | List Vets | GET | `/vets` | Status 200 and vet data returned | Passed. The request returned status 200 and veterinarian data was displayed successfully. | Pass | `screenshots/api-017-list-vets.png` |
| API-018 | Get Vet By ID | GET | `/vets/{{vet_id}}` | Status 200 and selected vet returned | Passed. The request returned status 200 and the selected veterinarian record was displayed successfully. | Pass |  |
| API-019 | List Specialties | GET | `/specialties` | Status 200 and specialty data returned | Passed. The request returned status 200 and specialty data was displayed successfully. | Pass |  |

## Notes

All 19 Postman API test cases passed successfully.

The owner creation request was executed before the requests that depended on `created_owner_id`.

The pet creation request was executed before the requests that depended on `created_pet_id`.

The visit creation request was executed before the requests that depended on `created_visit_id`.

No confirmed API bugs were found during this positive API test execution.
