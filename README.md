# Spring PetClinic QA Testing Portfolio

## Project Overview

This project is a full-stack QA testing portfolio based on the Spring PetClinic application. The goal of this project was to test the application through multiple QA phases, starting with manual testing and moving into API testing, database validation, API automation, and UI automation.

The repository focuses on my QA work, test documentation, test evidence, and automation code.

## Application Under Test

Spring PetClinic was used as the application under test.

| Area | URL |
|---|---|
| Frontend | http://localhost:4200 |
| Backend | http://localhost:9966/petclinic |
| Backend API | http://localhost:9966/petclinic/api |
| Swagger UI | http://localhost:9966/petclinic/swagger-ui.html |
| Database | H2 in-memory database |

## Testing Summary

| Phase | Testing Area | Total Tests | Passed | Failed | Notes |
|---|---|---:|---:|---:|---|
| Phase 1 | Manual UI Testing | 50 | 50 | 0 | Functional, negative, and edge case testing |
| Phase 2 | Postman API Testing | 27 | 27 | 0 | Positive and negative API testing |
| Phase 3 | Database Validation | 18 | 18 | 0 | SQL validation using H2 database |
| Phase 4 | Pytest API Automation | 22 | 22 | 0 | Automated API regression tests |
| Phase 5 | Playwright UI Automation | 10 | 10 | 0 | Automated frontend UI tests |
| Total | Full QA Portfolio | 127 | 127 | 0 | No confirmed bugs found |

## Tools and Technologies Used

| Category | Tools |
|---|---|
| Manual Testing | Test cases, test scenarios, bug reports, summary reports |
| API Testing | Postman |
| Database Testing | H2 Console, SQL |
| API Automation | Python, Pytest, Requests |
| UI Automation | Python, Pytest, Playwright |
| Version Control | Git, GitHub |
| Application Stack | Spring Boot REST API, Angular frontend, H2 database |

## Repository Structure

```text
qa-documentation/
├── phase-1-manual-testing/
├── phase-2-postman-api-testing/
├── phase-3-database-validation/
├── phase-4-pytest-api-automation/
└── phase-5-playwright-ui-automation/

postman/
├── PetClinic_Phase_2_Postman_API_Testing.postman_collection.json
└── PetClinic_Local_Environment.postman_environment.json

database-testing/
└── petclinic-db-validation-queries.sql

pytest-api-tests/
├── requirements.txt
├── pytest.ini
└── tests/

playwright-ui-tests/
├── requirements.txt
├── pytest.ini
└── tests/
```

## Phase 1: Manual UI Testing

Phase 1 focused on testing the Spring PetClinic frontend manually.

Testing included:

- Homepage and navigation testing
- Owner search testing
- Add owner workflow
- Edit owner workflow
- Add pet workflow
- Edit pet workflow
- Add visit workflow
- Veterinarians page testing
- Negative and edge case testing

Final result:

```text
50 test cases passed
0 failed
0 blocked
0 confirmed bugs
```

## Phase 2: Postman API Testing

Phase 2 focused on testing the backend REST API using Postman.

Testing included:

- Owners API
- Pets API
- Visits API
- Pet Types API
- Veterinarians API
- Specialties API
- Negative API testing

Final result:

```text
27 API tests passed
0 failed
0 confirmed bugs
```

## Phase 3: Database Validation

Phase 3 focused on validating that frontend and API actions were correctly reflected in the H2 database.

Testing included:

- Owners table validation
- Pets table validation
- Visits table validation
- Pet types validation
- Veterinarians validation
- Specialties validation
- Users and roles validation
- Relationship checks
- Orphan record checks

Final result:

```text
18 database validation tests passed
0 failed
0 confirmed bugs
```

## Phase 4: Pytest API Automation

Phase 4 converted important API test scenarios into automated regression tests using Python, Pytest, and Requests.

Testing included:

- Owner API automation
- Pet API automation
- Visit API automation
- Reference data API automation
- Negative API automation

Final result:

```text
22 automated API tests passed
0 failed
0 errors
0 confirmed bugs
```

## Phase 5: Playwright UI Automation

Phase 5 automated important frontend workflows using Python, Pytest, and Playwright.

Testing included:

- Homepage loading
- Main navigation
- Owner search page
- Add owner page
- Owner creation workflow
- Veterinarians page
- Empty form validation
- Invalid route behavior

Final result:

```text
10 automated UI tests passed
0 failed
0 errors
0 confirmed bugs
```

## How to Run the Pytest API Tests

Start the backend first:

```powershell
cd "D:\projects\Spring Pet QA Test\spring-petclinic-rest"
$env:JAVA_HOME="C:\Program Files\Microsoft\jdk-17.0.19.10-hotspot"
$env:Path="$env:JAVA_HOME\bin;$env:Path"
.\mvnw.cmd spring-boot:run
```

Then run the API automation tests:

```powershell
cd "D:\projects\Spring Pet QA Test\pytest-api-tests"
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -v
```

## How to Run the Playwright UI Tests

Start the backend:

```powershell
cd "D:\projects\Spring Pet QA Test\spring-petclinic-rest"
$env:JAVA_HOME="C:\Program Files\Microsoft\jdk-17.0.19.10-hotspot"
$env:Path="$env:JAVA_HOME\bin;$env:Path"
.\mvnw.cmd spring-boot:run
```

Start the frontend:

```powershell
cd "D:\projects\Spring Pet QA Test\spring-petclinic-angular"
npm start
```

Run the UI automation tests:

```powershell
cd "D:\projects\Spring Pet QA Test\playwright-ui-tests"
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -v
```

## Notes

The original Spring PetClinic backend and frontend source code are not included in this repository. This repository is focused on QA documentation, test design, test execution, and automation work.

## Author

Enyetullah Rahimullah
