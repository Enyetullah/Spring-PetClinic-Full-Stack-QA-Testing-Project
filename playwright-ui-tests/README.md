# Phase 5 Playwright UI Automation - Spring PetClinic

This folder contains automated UI tests for the Spring PetClinic Angular frontend using Python, Pytest, and Playwright.

## Before Running

Make sure both applications are running.

Backend:

```text
http://localhost:9966/petclinic/
```

Frontend:

```text
http://localhost:4200/
```

## Install Dependencies

From this folder:

```powershell
cd "D:\projects\Spring Pet QA Test\playwright-ui-tests"
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium
```

## Run All UI Tests

```powershell
python -m pytest -v
```

## Run Headless

```powershell
python -m pytest -v --headless
```

## Change Frontend URL

The default frontend URL is:

```text
http://localhost:4200
```

To override it:

```powershell
$env:PETCLINIC_UI_BASE_URL="http://localhost:4200"
python -m pytest -v
```
