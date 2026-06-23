# Phase 3 Database Test Plan - Spring PetClinic

## Project Name

Spring PetClinic Full-Stack QA Testing Project

## Application Under Test

Spring PetClinic REST API and H2 Database

## Testing Phase

Phase 3: Database Validation Testing

## Testing Objective

The objective of this phase is to validate that application data is correctly stored, updated, and retrieved from the database after frontend and API workflows are executed.

## Scope

- Owners table
- Pets table
- Visits table
- Veterinarians table
- Pet types table
- Specialties table
- Users table
- Roles table
- Owner and pet relationships
- Pet and visit relationships
- Veterinarian and specialty relationships
- Data integrity checks

## Out of Scope

- Frontend manual testing
- Postman API testing
- Pytest API automation
- UI automation
- Performance testing
- Security testing
- Production database testing

## Test Environment

| Item | Value |
|---|---|
| Operating System | Windows |
| Backend | Spring PetClinic REST |
| Database | H2 in-memory database |
| Backend Port | 9966 |
| H2 Console URL | http://localhost:9966/petclinic/h2-console |
| JDBC URL | jdbc:h2:mem:petclinic |
| Username | SA |
| Password | Leave blank |

## Database Tables Expected

| Table | Purpose |
|---|---|
| `owners` | Stores owner records |
| `pets` | Stores pet records |
| `visits` | Stores visit records |
| `types` | Stores pet type reference data |
| `vets` | Stores veterinarian records |
| `specialties` | Stores specialty reference data |
| `vet_specialties` | Stores vet-specialty relationship data |
| `users` | Stores user account records |
| `roles` | Stores user role records |

## Test Approach

Database validation will be performed using SQL queries in the H2 console. Data created through the frontend or API will be checked directly in the database to confirm that the data is saved correctly.

## Test Status Values

| Status | Meaning |
|---|---|
| Pass | Database result matched the expected result |
| Fail | Database result did not match the expected result |
| Blocked | Test could not be completed because database access was unavailable |
| Not Run | Test has not been executed yet |
| Needs Improvement | Data exists but behavior could be improved |

## Tester

Enyetullah Rahimullah
