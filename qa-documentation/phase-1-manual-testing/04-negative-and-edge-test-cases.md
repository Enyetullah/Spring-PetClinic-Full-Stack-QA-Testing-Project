# Phase 1 Negative and Edge Test Cases - Spring PetClinic

## Negative and Edge Test Summary

| Total Test Cases | Passed | Failed | Blocked | Needs Improvement | Not Run |
|---:|---:|---:|---:|---:|---:|
| 20 | 20 | 0 | 0 | 0 | 0 |

## Negative and Edge Test Cases

### NET-001 - Submit Add Owner Form With All Fields Empty

| Field | Details |
|---|---|
| Test Case ID | NET-001 |
| Scenario | Empty owner form validation |
| Priority | High |
| Preconditions | Add Owner form is open |
| Test Data | Leave all fields blank |
| Steps | 1. Open Add Owner form.<br>2. Leave all fields empty.<br>3. Submit the form. |
| Expected Result | Form should not submit and validation messages should appear for required fields. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence | screenshots/net-001-empty-owner-form.png |
| Notes |  |

### NET-002 - Submit Add Owner Form Without First Name

| Field | Details |
|---|---|
| Test Case ID | NET-002 |
| Scenario | Missing first name validation |
| Priority | High |
| Preconditions | Add Owner form is open |
| Test Data | Leave First Name empty; fill other fields |
| Steps | 1. Open Add Owner form.<br>2. Leave first name empty.<br>3. Fill remaining required fields.<br>4. Submit the form. |
| Expected Result | Form should not submit and first name validation should appear. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-003 - Submit Add Owner Form Without Last Name

| Field | Details |
|---|---|
| Test Case ID | NET-003 |
| Scenario | Missing last name validation |
| Priority | High |
| Preconditions | Add Owner form is open |
| Test Data | Leave Last Name empty; fill other fields |
| Steps | 1. Open Add Owner form.<br>2. Leave last name empty.<br>3. Fill remaining required fields.<br>4. Submit the form. |
| Expected Result | Form should not submit and last name validation should appear. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-004 - Submit Add Owner Form Without Address

| Field | Details |
|---|---|
| Test Case ID | NET-004 |
| Scenario | Missing address validation |
| Priority | Medium |
| Preconditions | Add Owner form is open |
| Test Data | Leave Address empty; fill other fields |
| Steps | 1. Open Add Owner form.<br>2. Leave address empty.<br>3. Fill remaining required fields.<br>4. Submit the form. |
| Expected Result | Form should not submit and address validation should appear. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-005 - Submit Add Owner Form Without City

| Field | Details |
|---|---|
| Test Case ID | NET-005 |
| Scenario | Missing city validation |
| Priority | Medium |
| Preconditions | Add Owner form is open |
| Test Data | Leave City empty; fill other fields |
| Steps | 1. Open Add Owner form.<br>2. Leave city empty.<br>3. Fill remaining required fields.<br>4. Submit the form. |
| Expected Result | Form should not submit and city validation should appear. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-006 - Submit Add Owner Form Without Telephone

| Field | Details |
|---|---|
| Test Case ID | NET-006 |
| Scenario | Missing telephone validation |
| Priority | High |
| Preconditions | Add Owner form is open |
| Test Data | Leave Telephone empty; fill other fields |
| Steps | 1. Open Add Owner form.<br>2. Leave telephone empty.<br>3. Fill remaining required fields.<br>4. Submit the form. |
| Expected Result | Form should not submit and telephone validation should appear. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-007 - Submit Add Owner Form With Non-Numeric Telephone

| Field | Details |
|---|---|
| Test Case ID | NET-007 |
| Scenario | Invalid telephone format |
| Priority | High |
| Preconditions | Add Owner form is open |
| Test Data | Telephone: `abcdefg` |
| Steps | 1. Open Add Owner form.<br>2. Fill owner details.<br>3. Enter non-numeric telephone value.<br>4. Submit the form. |
| Expected Result | Form should reject invalid telephone input or display validation feedback. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence | screenshots/net-007-invalid-phone.png |
| Notes | Record exact behavior if the frontend allows the value. |

### NET-008 - Submit Add Owner Form With Very Short Telephone

| Field | Details |
|---|---|
| Test Case ID | NET-008 |
| Scenario | Short telephone input |
| Priority | Medium |
| Preconditions | Add Owner form is open |
| Test Data | Telephone: `12` |
| Steps | 1. Open Add Owner form.<br>2. Fill owner details.<br>3. Enter telephone as `12`.<br>4. Submit the form. |
| Expected Result | Form should reject clearly invalid short telephone input or display validation feedback. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-009 - Search for Non-Existing Owner

| Field | Details |
|---|---|
| Test Case ID | NET-009 |
| Scenario | Search non-existing owner |
| Priority | Medium |
| Preconditions | Owner search page is open |
| Test Data | Last Name: `NoSuchOwnerXYZ` |
| Steps | 1. Open owner search page.<br>2. Enter a last name that does not exist.<br>3. Submit search. |
| Expected Result | Application displays a clear no-results message or handles the search gracefully. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence | screenshots/net-009-no-owner-found.png |
| Notes |  |

### NET-010 - Search Owner With Blank Last Name

| Field | Details |
|---|---|
| Test Case ID | NET-010 |
| Scenario | Blank owner search |
| Priority | Medium |
| Preconditions | Owner search page is open |
| Test Data | Blank last name |
| Steps | 1. Open owner search page.<br>2. Leave last name blank.<br>3. Submit search. |
| Expected Result | Application should handle blank search consistently, either by showing all owners or giving validation/no-results feedback. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes | Record exact behavior. |

### NET-011 - Submit Add Pet Form With Empty Name

| Field | Details |
|---|---|
| Test Case ID | NET-011 |
| Scenario | Empty pet name validation |
| Priority | High |
| Preconditions | Add Pet form is open |
| Test Data | Leave pet name empty |
| Steps | 1. Open Add Pet form.<br>2. Leave name field empty.<br>3. Fill other required fields if possible.<br>4. Submit the form. |
| Expected Result | Form should not submit and pet name validation should appear. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-012 - Submit Add Pet Form Without Birth Date

| Field | Details |
|---|---|
| Test Case ID | NET-012 |
| Scenario | Missing pet birth date validation |
| Priority | High |
| Preconditions | Add Pet form is open |
| Test Data | Leave birth date empty |
| Steps | 1. Open Add Pet form.<br>2. Enter pet name.<br>3. Leave birth date empty.<br>4. Select pet type if possible.<br>5. Submit the form. |
| Expected Result | Form should not submit and birth date validation should appear. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-013 - Submit Add Pet Form Without Pet Type

| Field | Details |
|---|---|
| Test Case ID | NET-013 |
| Scenario | Missing pet type validation |
| Priority | Medium |
| Preconditions | Add Pet form is open |
| Test Data | Do not select pet type |
| Steps | 1. Open Add Pet form.<br>2. Enter pet name and birth date.<br>3. Do not select pet type.<br>4. Submit the form. |
| Expected Result | Form should not submit and pet type validation should appear. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-014 - Submit Add Pet Form With Future Birth Date

| Field | Details |
|---|---|
| Test Case ID | NET-014 |
| Scenario | Future pet birth date |
| Priority | Medium |
| Preconditions | Add Pet form is open |
| Test Data | Future birth date |
| Steps | 1. Open Add Pet form.<br>2. Enter pet name.<br>3. Enter a future birth date.<br>4. Select pet type.<br>5. Submit the form. |
| Expected Result | Application should reject a future pet birth date or handle it with clear validation. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence | |
| Notes | Record exact behavior if accepted. |

### NET-015 - Submit Add Visit Form With Empty Description

| Field | Details |
|---|---|
| Test Case ID | NET-015 |
| Scenario | Empty visit description validation |
| Priority | High |
| Preconditions | Add Visit form is open |
| Test Data | Leave description empty |
| Steps | 1. Open Add Visit form.<br>2. Enter visit date.<br>3. Leave description empty.<br>4. Submit the form. |
| Expected Result | Form should not submit and description validation should appear. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-016 - Submit Add Visit Form Without Date

| Field | Details |
|---|---|
| Test Case ID | NET-016 |
| Scenario | Missing visit date validation |
| Priority | High |
| Preconditions | Add Visit form is open |
| Test Data | Leave date empty |
| Steps | 1. Open Add Visit form.<br>2. Leave date empty.<br>3. Enter description.<br>4. Submit the form. |
| Expected Result | Form should not submit and date validation should appear. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-017 - Submit Add Visit Form With Future Date

| Field | Details |
|---|---|
| Test Case ID | NET-017 |
| Scenario | Future visit date |
| Priority | Medium |
| Preconditions | Add Visit form is open |
| Test Data | Future visit date |
| Steps | 1. Open Add Visit form.<br>2. Enter a future date.<br>3. Enter description.<br>4. Submit the form. |
| Expected Result | Application should either accept the scheduled future visit or handle it consistently according to business rules. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes | This may be acceptable depending on application rules. |

### NET-018 - Open Invalid Frontend Route

| Field | Details |
|---|---|
| Test Case ID | NET-018 |
| Scenario | Invalid route handling |
| Priority | Low |
| Preconditions | Frontend is running |
| Test Data | `http://localhost:4200/invalid-route-xyz` |
| Steps | 1. Open browser.<br>2. Enter invalid frontend route.<br>3. Observe behavior. |
| Expected Result | Application should show a not found page, redirect safely, or display no crash/error state. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### NET-019 - Stop Backend and Check Frontend Behavior

| Field | Details |
|---|---|
| Test Case ID | NET-019 |
| Scenario | Backend unavailable behavior |
| Priority | Medium |
| Preconditions | Frontend is running |
| Test Data | Backend stopped |
| Steps | 1. Stop backend using Ctrl + C.<br>2. Keep frontend running.<br>3. Open Owners or Veterinarians page.<br>4. Observe behavior.<br>5. Restart backend after test. |
| Expected Result | Frontend should show a clear loading failure or handle backend unavailable state without crashing completely. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence | screenshots/net-019-backend-stopped.png |
| Notes | Restart backend immediately after this test. |

### NET-020 - Refresh Browser During Form Entry

| Field | Details |
|---|---|
| Test Case ID | NET-020 |
| Scenario | Refresh during unsaved form entry |
| Priority | Low |
| Preconditions | Add Owner, Add Pet, or Add Visit form is open |
| Test Data | Partially entered form data |
| Steps | 1. Open a form.<br>2. Enter partial data.<br>3. Refresh browser.<br>4. Observe result. |
| Expected Result | Application should reload safely. Unsaved data may be lost, but the app should not crash. |
| Actual Result | Passed. Actual result matched the expected behavior. |
| Status | Pass |
| Evidence |  |
| Notes |  |
