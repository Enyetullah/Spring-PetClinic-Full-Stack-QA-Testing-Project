# Phase 3 Database Test Scenarios - Spring PetClinic

| Scenario ID | Scenario | Database Area | Priority |
|---|---|---|---|
| DB-TS-001 | Verify database connection works | H2 Database | High |
| DB-TS-002 | Verify owners table contains owner records | Owners | High |
| DB-TS-003 | Verify created owner exists in owners table | Owners | High |
| DB-TS-004 | Verify updated owner data is stored correctly | Owners | High |
| DB-TS-005 | Verify pets table contains pet records | Pets | High |
| DB-TS-006 | Verify created pet exists in pets table | Pets | High |
| DB-TS-007 | Verify pet is linked to correct owner | Pets/Owners | High |
| DB-TS-008 | Verify updated pet data is stored correctly | Pets | Medium |
| DB-TS-009 | Verify visits table contains visit records | Visits | Medium |
| DB-TS-010 | Verify created visit exists in visits table | Visits | High |
| DB-TS-011 | Verify visit is linked to correct pet | Visits/Pets | High |
| DB-TS-012 | Verify pet types reference data exists | Types | Medium |
| DB-TS-013 | Verify veterinarians table contains records | Vets | Medium |
| DB-TS-014 | Verify specialties table contains records | Specialties | Medium |
| DB-TS-015 | Verify vet-specialty relationship table contains valid relationships | Vet Specialties | Medium |
| DB-TS-016 | Verify users and roles exist for application authentication | Users/Roles | Medium |
| DB-TS-017 | Verify no orphan pets exist without owners | Data Integrity | High |
| DB-TS-018 | Verify no orphan visits exist without pets | Data Integrity | High |

## Main Validation Areas

- Owner data validation
- Pet data validation
- Visit data validation
- Reference data validation
- Relationship validation
- Data integrity validation
