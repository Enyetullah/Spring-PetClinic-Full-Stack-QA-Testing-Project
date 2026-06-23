# Phase 4 Pytest API Automation - Spring PetClinic

## Setup

Make sure the backend is running:

```text
http://localhost:9966/petclinic/
```

Then run:

```powershell
cd "D:\projects\Spring Pet QA Test\pytest-api-tests"
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
pytest -v
```

If the API returns `401 Unauthorized`, run:

```powershell
$env:PETCLINIC_AUTH_USER="user"
$env:PETCLINIC_AUTH_PASSWORD="paste-generated-password-here"
pytest -v
```
