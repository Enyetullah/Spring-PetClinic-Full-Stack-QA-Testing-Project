# Spring PetClinic QA Testing Project - Phase 5 Playwright UI Automation

This phase automates frontend UI testing using Python, Pytest, and Playwright.

## Main Goal

The goal of this phase is to automate important frontend workflows so they can be repeated quickly during regression testing.

## Test Areas

- Homepage loading
- Navigation
- Owner search page
- Add owner page
- Create owner workflow
- Veterinarians page
- Negative UI validation
- Invalid route behavior

## How to Run

```powershell
cd "D:\projects\Spring Pet QA Test\playwright-ui-tests"
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -v
```

## Before Running

Start the backend and frontend first.

Backend:

```powershell
cd "D:\projects\Spring Pet QA Test\spring-petclinic-rest"
$env:JAVA_HOME="C:\Program Files\Microsoft\jdk-17.0.19.10-hotspot"
$env:Path="$env:JAVA_HOME\bin;$env:Path"
.\mvnw.cmd spring-boot:run
```

Frontend:

```powershell
cd "D:\projects\Spring Pet QA Test\spring-petclinic-angular"
npm start
```
