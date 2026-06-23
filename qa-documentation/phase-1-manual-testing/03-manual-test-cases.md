# Phase 1 Manual Test Cases - Spring PetClinic

## Test Case Summary

| Total Test Cases | Passed | Failed | Blocked | Needs Improvement | Not Run |
|---:|---:|---:|---:|---:|---:|
| 30 | 30 | 0 | 0 | 0 | 0 |

## Manual Test Cases

### TC-001 - Verify Homepage Loads Successfully

| Field | Details |
|---|---|
| Test Case ID | TC-001 |
| Scenario | Homepage loads successfully |
| Priority | High |
| Preconditions | Backend and frontend are running |
| Test Data | `http://localhost:4200/` |
| Steps | 1. Open Chrome browser.<br>2. Go to `http://localhost:4200/`.<br>3. Observe the homepage. |
| Expected Result | The PetClinic homepage loads successfully without errors. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | screenshots/tc-001-homepage.png |
| Notes | Capture screenshot if homepage loads correctly. |

### TC-002 - Verify Main Navigation Menu Displays

| Field | Details |
|---|---|
| Test Case ID | TC-002 |
| Scenario | Main navigation menu displays |
| Priority | High |
| Preconditions | Homepage is open |
| Test Data | N/A |
| Steps | 1. Open the homepage.<br>2. Check the top navigation menu.<br>3. Verify main menu options are visible. |
| Expected Result | Navigation menu displays expected options such as Home, Owners, Veterinarians, and related menu items. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-003 - Verify Home Navigation Works

| Field | Details |
|---|---|
| Test Case ID | TC-003 |
| Scenario | Home navigation works |
| Priority | Medium |
| Preconditions | Application is open |
| Test Data | N/A |
| Steps | 1. Click the Home menu option.<br>2. Observe the page. |
| Expected Result | User is taken to the homepage. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-004 - Verify Owners Menu Opens Owner Search

| Field | Details |
|---|---|
| Test Case ID | TC-004 |
| Scenario | Owners menu opens owner search |
| Priority | High |
| Preconditions | Application is open |
| Test Data | N/A |
| Steps | 1. Click Owners or Find Owners from the navigation menu.<br>2. Observe the owner search page. |
| Expected Result | Owner search page opens successfully. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | screenshots/tc-004-owner-search.png |
| Notes |  |

### TC-005 - Verify User Can Search for Existing Owner

| Field | Details |
|---|---|
| Test Case ID | TC-005 |
| Scenario | Search for existing owner |
| Priority | High |
| Preconditions | Owner search page is open |
| Test Data | Last Name: `Franklin` or another existing sample owner |
| Steps | 1. Open the owner search page.<br>2. Enter an existing owner last name.<br>3. Click Find Owner.<br>4. Observe search results. |
| Expected Result | Matching owner record appears in the search results. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | screenshots/tc-005-search-owner.png |
| Notes | Use an owner that exists in the sample data. |

### TC-006 - Verify User Can Open Owner Details

| Field | Details |
|---|---|
| Test Case ID | TC-006 |
| Scenario | Open owner details |
| Priority | High |
| Preconditions | Owner search results are displayed |
| Test Data | Existing owner |
| Steps | 1. Search for an existing owner.<br>2. Click the owner name.<br>3. Observe the owner details page. |
| Expected Result | Owner details page displays owner information, pets, and visits if available. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | screenshots/tc-006-owner-details.png |
| Notes |  |

### TC-007 - Verify Add Owner Page Opens

| Field | Details |
|---|---|
| Test Case ID | TC-007 |
| Scenario | Open add owner form |
| Priority | High |
| Preconditions | Application is open |
| Test Data | N/A |
| Steps | 1. Open the Owners area.<br>2. Click Add Owner.<br>3. Observe the form. |
| Expected Result | Add Owner form opens with fields for first name, last name, address, city, and telephone. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-008 - Verify User Can Add New Owner

| Field | Details |
|---|---|
| Test Case ID | TC-008 |
| Scenario | Add a new owner |
| Priority | High |
| Preconditions | Add Owner form is open |
| Test Data | First Name: Alex<br>Last Name: Carter<br>Address: 123 Test Street<br>City: Kirksville<br>Telephone: 6601234567 |
| Steps | 1. Open Add Owner form.<br>2. Enter all valid owner details.<br>3. Click Add Owner or submit.<br>4. Observe result. |
| Expected Result | New owner is created successfully and owner details page is displayed. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | screenshots/tc-008-add-owner.png |
| Notes | This owner can be reused for pet and visit tests. |

### TC-009 - Verify Newly Added Owner Can Be Searched

| Field | Details |
|---|---|
| Test Case ID | TC-009 |
| Scenario | Search newly added owner |
| Priority | High |
| Preconditions | New owner has been created |
| Test Data | Last Name: Carter |
| Steps | 1. Open owner search page.<br>2. Search for `Carter`.<br>3. Observe result. |
| Expected Result | Newly added owner appears in search results. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-010 - Verify Edit Owner Page Opens

| Field | Details |
|---|---|
| Test Case ID | TC-010 |
| Scenario | Open edit owner form |
| Priority | High |
| Preconditions | Owner details page is open |
| Test Data | Existing owner |
| Steps | 1. Open owner details page.<br>2. Click Edit Owner.<br>3. Observe the form. |
| Expected Result | Edit Owner form opens with existing owner data populated. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-011 - Verify User Can Edit Owner Information

| Field | Details |
|---|---|
| Test Case ID | TC-011 |
| Scenario | Edit owner information |
| Priority | High |
| Preconditions | Edit Owner form is open |
| Test Data | City: Kirksvile Updated |
| Steps | 1. Open Edit Owner form.<br>2. Change the city field.<br>3. Submit the form.<br>4. Observe owner details page. |
| Expected Result | Owner information is updated and the updated value is displayed. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | screenshots/tc-011-edit-owner.png |
| Notes |  |

### TC-012 - Verify Add Pet Page Opens

| Field | Details |
|---|---|
| Test Case ID | TC-012 |
| Scenario | Open add pet form |
| Priority | High |
| Preconditions | Owner details page is open |
| Test Data | Existing owner |
| Steps | 1. Open owner details page.<br>2. Click Add New Pet.<br>3. Observe the form. |
| Expected Result | Add Pet form opens successfully. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-013 - Verify Pet Type Dropdown Displays Options

| Field | Details |
|---|---|
| Test Case ID | TC-013 |
| Scenario | Verify pet type options |
| Priority | Medium |
| Preconditions | Add Pet form is open |
| Test Data | N/A |
| Steps | 1. Open Add Pet form.<br>2. Click the pet type dropdown.<br>3. Observe available pet types. |
| Expected Result | Pet type dropdown displays available options such as dog, cat, bird, or other configured types. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-014 - Verify User Can Add Pet to Owner

| Field | Details |
|---|---|
| Test Case ID | TC-014 |
| Scenario | Add pet to owner |
| Priority | High |
| Preconditions | Add Pet form is open |
| Test Data | Name: Max<br>Birth Date: 2021-05-10<br>Type: Dog |
| Steps | 1. Open owner details page.<br>2. Click Add New Pet.<br>3. Enter valid pet details.<br>4. Select pet type.<br>5. Submit the form. |
| Expected Result | Pet is added successfully and appears under the owner details page. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | screenshots/tc-014-add-pet.png |
| Notes |  |

### TC-015 - Verify Edit Pet Page Opens

| Field | Details |
|---|---|
| Test Case ID | TC-015 |
| Scenario | Open edit pet form |
| Priority | Medium |
| Preconditions | Owner has at least one pet |
| Test Data | Existing pet |
| Steps | 1. Open owner details page.<br>2. Click Edit Pet for an existing pet.<br>3. Observe the form. |
| Expected Result | Edit Pet form opens with existing pet data populated. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-016 - Verify User Can Edit Pet Information

| Field | Details |
|---|---|
| Test Case ID | TC-016 |
| Scenario | Edit pet information |
| Priority | Medium |
| Preconditions | Edit Pet form is open |
| Test Data | Pet Name: Maximus Updated |
| Steps | 1. Open Edit Pet form.<br>2. Update pet name.<br>3. Submit the form.<br>4. Observe owner details page. |
| Expected Result | Pet information is updated successfully. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | screenshots/tc-016-edit-pet.png |
| Notes |  |

### TC-017 - Verify Add Visit Page Opens

| Field | Details |
|---|---|
| Test Case ID | TC-017 |
| Scenario | Open add visit form |
| Priority | High |
| Preconditions | Owner has at least one pet |
| Test Data | Existing pet |
| Steps | 1. Open owner details page.<br>2. Click Add Visit for a pet.<br>3. Observe the form. |
| Expected Result | Add Visit form opens successfully. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-018 - Verify User Can Add Visit

| Field | Details |
|---|---|
| Test Case ID | TC-018 |
| Scenario | Add visit for pet |
| Priority | High |
| Preconditions | Add Visit form is open |
| Test Data | Date: 2026-06-20<br>Description: General wellness check |
| Steps | 1. Open Add Visit form.<br>2. Enter valid visit date.<br>3. Enter visit description.<br>4. Submit the form. |
| Expected Result | Visit is added successfully and user returns to owner details page. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | screenshots/tc-018-add-visit.png |
| Notes |  |

### TC-019 - Verify Visit Appears in Owner Details

| Field | Details |
|---|---|
| Test Case ID | TC-019 |
| Scenario | Verify created visit appears |
| Priority | High |
| Preconditions | Visit has been added |
| Test Data | General wellness check |
| Steps | 1. Open owner details page.<br>2. Locate the pet section.<br>3. Check visit history. |
| Expected Result | Newly created visit appears with correct date and description. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | |
| Notes |  |

### TC-020 - Verify Veterinarians Page Opens

| Field | Details |
|---|---|
| Test Case ID | TC-020 |
| Scenario | Open veterinarians page |
| Priority | Medium |
| Preconditions | Application is open |
| Test Data | N/A |
| Steps | 1. Click Veterinarians from the navigation menu.<br>2. Observe the page. |
| Expected Result | Veterinarians page opens successfully and displays veterinarian records. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | screenshots/tc-020-vets-page.png |
| Notes |  |

### TC-021 - Verify Veterinarian Specialty Data Displays

| Field | Details |
|---|---|
| Test Case ID | TC-021 |
| Scenario | Verify veterinarian specialty data |
| Priority | Medium |
| Preconditions | Veterinarians page is open |
| Test Data | N/A |
| Steps | 1. Open Veterinarians page.<br>2. Review veterinarian rows.<br>3. Check specialty column or specialty information. |
| Expected Result | Veterinarian data displays with names and specialties where available. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-022 - Verify Page Refresh Keeps Application Usable

| Field | Details |
|---|---|
| Test Case ID | TC-022 |
| Scenario | Refresh page |
| Priority | Medium |
| Preconditions | Any application page is open |
| Test Data | N/A |
| Steps | 1. Open any application page.<br>2. Refresh the browser.<br>3. Observe page behavior.<br>4. Try navigating again. |
| Expected Result | Application reloads correctly and remains usable. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-023 - Verify Browser Back Button Behavior

| Field | Details |
|---|---|
| Test Case ID | TC-023 |
| Scenario | Browser back navigation |
| Priority | Medium |
| Preconditions | User has navigated through multiple pages |
| Test Data | N/A |
| Steps | 1. Navigate from homepage to owner search.<br>2. Open owner details.<br>3. Click browser back button.<br>4. Observe navigation behavior. |
| Expected Result | Browser back button navigates to the previous page without application error. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-024 - Verify Cancel or Back Navigation From Forms

| Field | Details |
|---|---|
| Test Case ID | TC-024 |
| Scenario | Cancel or back from form |
| Priority | Medium |
| Preconditions | Add or edit form is open |
| Test Data | N/A |
| Steps | 1. Open Add Owner, Edit Owner, Add Pet, or Add Visit form.<br>2. Click Back, Cancel, or browser back if available.<br>3. Observe result. |
| Expected Result | User can leave the form without submitting invalid or unwanted data. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes | Record exact behavior because button labels may vary. |

### TC-025 - Verify Owner Details Show Complete Owner Information

| Field | Details |
|---|---|
| Test Case ID | TC-025 |
| Scenario | Verify owner details completeness |
| Priority | High |
| Preconditions | Owner details page is open |
| Test Data | Existing owner |
| Steps | 1. Open owner details page.<br>2. Check owner name, address, city, and telephone.<br>3. Check pet information if available. |
| Expected Result | Owner details page displays complete owner information and related pet data. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-026 - Verify Multiple Owners Search Result Behavior

| Field | Details |
|---|---|
| Test Case ID | TC-026 |
| Scenario | Search with broad owner last name input |
| Priority | Medium |
| Preconditions | Owner search page is open |
| Test Data | Partial or common last name if supported |
| Steps | 1. Open owner search page.<br>2. Enter a broad or partial last name.<br>3. Submit search.<br>4. Observe results. |
| Expected Result | Application handles broad search input and displays matching owner results or a clear message. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-027 - Verify Add Owner Form Preserves Entered Data Before Submit

| Field | Details |
|---|---|
| Test Case ID | TC-027 |
| Scenario | Verify form input before submit |
| Priority | Low |
| Preconditions | Add Owner form is open |
| Test Data | Valid owner data |
| Steps | 1. Enter owner data into the form.<br>2. Review all fields before submitting. |
| Expected Result | Entered data remains visible in the correct fields before submit. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes |  |

### TC-028 - Verify Application Handles Sequential Workflow

| Field | Details |
|---|---|
| Test Case ID | TC-028 |
| Scenario | End-to-end owner, pet, and visit workflow |
| Priority | High |
| Preconditions | Backend and frontend are running |
| Test Data | New owner, pet, and visit data |
| Steps | 1. Add a new owner.<br>2. Add a pet to the owner.<br>3. Add a visit to the pet.<br>4. Return to owner details.<br>5. Verify all data appears correctly. |
| Expected Result | Complete workflow finishes successfully and all created data appears correctly. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence | screenshots/tc-028-end-to-end-workflow.png |
| Notes | |

### TC-029 - Verify Frontend Communicates With Backend

| Field | Details |
|---|---|
| Test Case ID | TC-029 |
| Scenario | Verify frontend/backend communication |
| Priority | High |
| Preconditions | Backend and frontend are running |
| Test Data | Owner or vet page |
| Steps | 1. Open the frontend.<br>2. Navigate to Owners or Veterinarians.<br>3. Observe whether data loads from the backend. |
| Expected Result | Frontend successfully loads data from the backend without connection errors. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes | If data does not load, check that backend is running on port 9966. |

### TC-030 - Verify Application Can Be Used After Creating Test Data

| Field | Details |
|---|---|
| Test Case ID | TC-030 |
| Scenario | Verify app stability after data creation |
| Priority | Medium |
| Preconditions | Test owner, pet, and visit have been created |
| Test Data | Created test records |
| Steps | 1. Create test data using owner, pet, and visit forms.<br>2. Navigate to other pages.<br>3. Return to the created owner details.<br>4. Observe application behavior. |
| Expected Result | Application remains stable and created data can still be viewed during the session. |
| Actual Result | Passed. Actual result matched the expected result. |
| Status | Pass |
| Evidence |  |
| Notes | The H2 database may reset after backend restart. |
