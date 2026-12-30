# API Sentinel

> Automated API Validation for Reliable Services.

## Project Overview

API Sentinel is an industry-inspired REST API test automation
framework built using Python, Requests, and Pytest.

The framework provides functional testing, authentication testing,
positive and negative testing, JSON schema validation, centralized
configuration management, reusable API client integration,
regression testing, and HTML reporting.

## Technology Stack

- Python 3.13.0
- Requests
- Pytest
- Pytest HTML
- JSON Schema
- JSONPlaceholder REST API
- DummyJSON REST API
- Visual Studio Code
- Git & GitHub
- GitHub Actions

## Key Features

- CRUD API automation
- Positive and negative test scenarios
- Bearer token authentication testing
- JSON schema validation
- Centralized configuration management
- Reusable API client
- Expected failure handling using Pytest XFAIL
- Full regression testing
- Self-contained HTML test reports
- Continuous Integration using GitHub Actions
- Automated HTML report artifact upload

## Test Coverage

| Test Case ID | Test Scenario | Status |
|---|---|---|
| API_GET_001 | Retrieve a single post | Passed |
| API_GET_002 | Retrieve all posts | Passed |
| API_GET_003 | Retrieve a nonexistent post | Passed |
| API_GET_004 | Validate response fields | Passed |
| API_GET_005 | Validate response data types | Passed |
| API_GET_006 | Validate Content-Type | Passed |
| API_POST_001 | Create a post | Passed |
| API_POST_002 | Request vs response validation | Passed |
| API_POST_003 | Generated resource ID validation | Passed |
| API_POST_004 | Response data type validation | Passed |
| API_POST_005 | Request and response Content-Type validation | Passed |
| API_PUT_001 | Update an existing post | Passed |
| API_PUT_002 | Validate updated response values | Passed |
| API_PUT_003 | Resource ID consistency validation | Passed |
| API_PUT_004 | Update a nonexistent resource | Passed |
| API_PUT_005 | Response data type validation | Passed |
| API_PUT_006 | Request and response Content-Type validation | Passed |
| API_PATCH_001 | Partial resource update | Passed |
| API_PATCH_002 | Validate updated field value | Passed |
| API_PATCH_003 | Validate unchanged fields | Passed |
| API_PATCH_004 | Update a nonexistent resource | XFAIL |
| API_DELETE_001 | Delete an existing resource | Passed |
| API_DELETE_002 | Validate DELETE response body | Passed |
| API_DELETE_003 | Delete a nonexistent resource | Passed |
| API_AUTH_001 | Generate access token | Passed |
| API_AUTH_002 | Login with invalid credentials | Passed |
| API_AUTH_003 | Access protected API with valid token | Passed |
| API_AUTH_004 | Access protected API with invalid token | Passed |
| API_AUTH_005 | Access protected API without token | Passed |
| API_SCHEMA_001 | Validate GET response JSON schema | Passed |

## Latest Regression Results

Execution Date: 30 December 2026

| Metric | Result |
|---|---|
| Total Test Cases | 30 |
| Passed | 29 |
| Expected Failures (XFAIL) | 1 |
| Unexpected Failures | 0 |
| Pass Rate | 96.67% |
| Execution Time | 25.57 seconds |

### Module-wise Test Summary

| Module | Total | Passed | XFAIL |
|---|---:|---:|---:|
| GET | 6 | 6 | 0 |
| POST | 5 | 5 | 0 |
| PUT | 6 | 6 | 0 |
| PATCH | 4 | 3 | 1 |
| DELETE | 3 | 3 | 0 |
| Authentication | 5 | 5 | 0 |
| Schema Validation | 1 | 1 | 0 |
| **Total** | **30** | **29** | **1** |

## Framework Architecture

```text
Test Cases
    |
    v
Reusable API Client
    |
    +---- Centralized Configuration
    |
    v
Python Requests Library
    |
    v
REST API Services
    |
    v
Response Validation
    |
    v
Pytest HTML Report
```

### Centralized Configuration

The config/config.py module manages:

- Base URL
- Authentication Base URL
- Request timeout

This eliminates repeated configuration values across test files
and simplifies framework maintenance.

### Reusable API Client

The clients/api_client.py module provides reusable HTTP methods:

- GET
- POST
- PUT
- PATCH
- DELETE

It centralizes URL construction, request payload handling,
optional headers, and request timeout configuration.

Example:

```python
from clients.api_client import APIClient

api_client = APIClient()

response = api_client.get("/posts/1")

assert response.status_code == 200
```

## Known API Limitation

The JSONPlaceholder demo API returned HTTP 200 instead of the
expected HTTP 404 when a PATCH request was sent for a
nonexistent resource.

This observed behaviour is documented using Pytest's strict
XFAIL marker without changing the expected assertion simply
to make the test pass.

## Testing Concepts Covered

- REST API functional testing
- CRUD operations
- Positive and negative testing
- HTTP status code validation
- Request payload validation
- Response body validation
- Response data type validation
- Request and response header validation
- Dynamic endpoint construction
- Resource ID consistency validation
- Unchanged field validation
- Multi-request data comparison
- Access token generation
- Bearer token authentication
- Valid, invalid, and missing token validation
- JSON schema validation
- Centralized configuration management
- Object-oriented programming
- Code reusability
- Expected failure handling
- Regression testing
- HTML reporting

## Project Structure

```text
api-sentinel/
├── clients/
│   ├── __init__.py
│   └── api_client.py
├── config/
│   ├── __init__.py
│   └── config.py
├── tests/
│   ├── test_get_api.py
│   ├── test_post_api.py
│   ├── test_put_api.py
│   ├── test_patch_api.py
│   ├── test_delete_api.py
│   ├── test_auth_api.py
│   └── test_schema_api.py
├── reports/
│   └── report.html
├── .gitignore
├── requirements.txt
└── README.md
```

The reports directory contains locally generated test reports.

## Installation

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install project dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Test Execution

Run all test cases:

```powershell
python -m pytest tests/ -v
```

Run regression tests with expected failure details:

```powershell
python -m pytest tests/ -v -rx
```

Run individual API tests:

```powershell
python -m pytest tests/test_get_api.py -v -s
python -m pytest tests/test_post_api.py -v -s
python -m pytest tests/test_put_api.py -v -s
python -m pytest tests/test_patch_api.py -v -s
python -m pytest tests/test_delete_api.py -v -s
python -m pytest tests/test_auth_api.py -v -s
python -m pytest tests/test_schema_api.py -v -s
```

## HTML Report Generation

Create the reports directory if it does not exist:

```powershell
mkdir reports
```

Generate a self-contained HTML report:

```powershell
python -m pytest tests/ -v -rx --html=reports/report.html --self-contained-html
```

Open the generated report on Windows:

```powershell
Start-Process reports/report.html
```

## Applications Under Test

### JSONPlaceholder

https://jsonplaceholder.typicode.com/

Used for CRUD API testing and JSON schema validation.

Create, update, and delete operations are simulated and do not
permanently modify server-side resources.

### DummyJSON

https://dummyjson.com/

Used for authentication testing, access token generation,
and protected API validation using public demo credentials.

## Project Roadmap

- [x] Phase 1 - Project Environment Setup
- [x] Phase 2 - GET API Testing
- [x] Phase 3 - POST API Testing
- [x] Phase 4 - PUT API Testing
- [x] Phase 5 - PATCH API Testing
- [x] Phase 6 - DELETE API Testing
- [x] Phase 7 - Authentication Testing
- [x] Phase 8 - JSON Schema Validation
- [x] Phase 9 - Centralized Configuration Management
- [x] Phase 10 - Reusable API Client Integration
- [x] Phase 11 - Full Regression Testing
- [x] Phase 12 - HTML Reporting
- [x] Phase 13 - GitHub Actions CI Integration

## Project Status

Completed - All 13 phases successfully implemented.

- 30 automated API test cases
- 29 passed, 1 expected failure
- Zero unexpected failures
- Local and GitHub Actions execution verified
- Automated regression testing
- HTML report generation and artifact upload
- Windows and Linux compatibility verified

Completion Date: 30 December 2026

## Author

Nilavarasi Raj

GitHub: https://github.com/nilavarasi-raj