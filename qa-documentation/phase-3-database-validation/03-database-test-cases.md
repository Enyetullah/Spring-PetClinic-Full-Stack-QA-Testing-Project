# Phase 3 Database Test Cases - Spring PetClinic

## Database Test Case Summary

| Total Test Cases | Passed | Failed | Blocked | Needs Improvement | Not Run |
|---:|---:|---:|---:|---:|---:|
| 18 | 18 | 0 | 0 | 0 | 0 |

## Database Test Cases

| Test Case ID | Test Case | SQL Query Reference | Expected Result | Actual Result | Status | Evidence |
|---|---|---|---|---|---|---|
| DB-001 | Verify H2 database connection works | Query 1 | H2 console connects successfully using `jdbc:h2:mem:petclinic` | Passed. The H2 database console connected successfully and the connection test query returned the expected result. | Pass | `screenshots/db-001-h2-connection.png` |
| DB-002 | Verify owners table contains records | Query 2 | Owners table returns one or more records | Passed. The owners table returned owner records successfully. | Pass | `screenshots/db-002-owners-table.png` |
| DB-003 | Verify created owner exists | Query 3 | Created owner record is found in the owners table | Passed. The created owner record was found in the owners table. | Pass | `screenshots/db-003-created-owner.png` |
| DB-004 | Verify updated owner data is stored | Query 4 | Updated owner city or other edited field is stored correctly | Passed. The updated owner data was stored correctly in the owners table. | Pass |  |
| DB-005 | Verify pets table contains records | Query 5 | Pets table returns one or more records | Passed. The pets table returned pet records successfully. | Pass |  |
| DB-006 | Verify created pet exists | Query 6 | Created pet record is found in the pets table | Passed. The created pet record was found in the pets table. | Pass |  |
| DB-007 | Verify created pet is linked to correct owner | Query 7 | Pet record is connected to the correct owner ID | Passed. The created pet was linked to the correct owner record through the owner ID. | Pass |  |
| DB-008 | Verify updated pet data is stored | Query 8 | Updated pet name or other edited field is stored correctly | Passed. The updated pet data was stored correctly in the pets table. | Pass |  |
| DB-009 | Verify visits table contains records | Query 9 | Visits table returns one or more records | Passed. The visits table returned visit records successfully. | Pass |  |
| DB-010 | Verify created visit exists | Query 10 | Created visit record is found in the visits table | Passed. The created visit record was found in the visits table. | Pass |  |
| DB-011 | Verify visit is linked to correct pet | Query 11 | Visit record is connected to the correct pet ID | Passed. The visit record was linked to the correct pet through the pet ID. | Pass |  |
| DB-012 | Verify pet types reference data exists | Query 12 | Pet types table returns configured pet types | Passed. The pet types table returned configured pet type records successfully. | Pass |  |
| DB-013 | Verify veterinarians table contains records | Query 13 | Vets table returns one or more records | Passed. The vets table returned veterinarian records successfully. | Pass | `screenshots/db-013-vets-table.png` |
| DB-014 | Verify specialties table contains records | Query 14 | Specialties table returns one or more records | Passed. The specialties table returned specialty records successfully. | Pass |  |
| DB-015 | Verify vet-specialty relationships exist | Query 15 | Vet-specialty relationship table returns valid relationship records | Passed. The vet-specialty relationship query returned valid relationship records. | Pass |  |
| DB-016 | Verify users and roles exist | Query 16 | Users and roles tables return application user and role records | Passed. The users and roles query returned application user and role records successfully. | Pass |  |
| DB-017 | Verify no orphan pets exist without owners | Query 17 | Query returns 0 orphan pet records | Passed. The query returned 0 orphan pet records, confirming pets are linked to valid owners. | Pass |  |
| DB-018 | Verify no orphan visits exist without pets | Query 18 | Query returns 0 orphan visit records | Passed. The query returned 0 orphan visit records, confirming visits are linked to valid pets. | Pass |  |

## Notes

All 18 database validation test cases passed successfully.

The database connection, table records, created test data, updated test data, relationship checks, reference data checks, users and roles checks, and orphan record checks behaved as expected.

Because the H2 database is in memory, records may reset when the backend restarts.
