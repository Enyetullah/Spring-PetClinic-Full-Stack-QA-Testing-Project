# Phase 2 API Test Plan - Spring PetClinic Postman Testing

## Project Name

Spring PetClinic Full-Stack QA Testing Project

## Application Under Test

Spring PetClinic REST API

## Application URLs

| Area | URL |
|---|---|
| Backend API Root | http://localhost:9966/petclinic/api |
| Swagger UI | http://localhost:9966/petclinic/swagger-ui.html |
| Frontend | http://localhost:4200/ |

## Testing Phase

Phase 2: Postman API Testing

## Testing Objective

The objective of this phase is to test the Spring PetClinic REST API using Postman. Testing focuses on API availability, request/response validation, CRUD workflows, validation handling, negative scenarios, and response status codes.

## Scope

- Owners API
- Pets API
- Visits API
- Pet Types API
- Veterinarians API
- Specialties API
- Negative API testing
- Response status validation
- Response body validation

## Out of Scope

- Frontend manual testing
- Database validation
- Pytest automation
- UI automation
- Performance testing
- Security testing

## Test Environment

| Item | Value |
|---|---|
| Operating System | Windows |
| API Client | Postman |
| Backend | Spring PetClinic REST |
| Backend Port | 9966 |
| API Base URL | http://localhost:9966/petclinic/api |
| Database | H2 in-memory database |

## Postman Environment Variables

| Variable | Purpose |
|---|---|
| `base_url` | Stores the API base URL |
| `owner_id` | Existing owner ID for GET tests |
| `pet_id` | Existing pet ID for GET tests |
| `visit_id` | Existing visit ID for GET tests |
| `pet_type_id` | Existing pet type ID |
| `vet_id` | Existing vet ID |
| `created_owner_id` | Stores owner ID created during Postman testing |
| `created_pet_id` | Stores pet ID created during Postman testing |
| `created_visit_id` | Stores visit ID created during Postman testing |

## Test Approach

API testing will be completed using Postman requests. Each request will include a clear purpose, method, endpoint, request body when needed, expected status code, actual result, status, and notes. Postman test scripts will validate status codes, JSON responses, required fields, and saved environment variables.

## Test Status Values

| Status | Meaning |
|---|---|
| Pass | Actual result matched the expected result |
| Fail | Actual result did not match the expected result |
| Blocked | Test could not be completed because of setup or environment issue |
| Not Run | Test has not been executed yet |
| Needs Improvement | API works, but behavior could be improved |

## Tester

Enyetullah Rahimullah
