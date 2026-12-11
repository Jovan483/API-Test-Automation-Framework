# API Test Automation Framework

A Python-based API test automation framework built to test the [Restful Booker API](https://restful-booker.herokuapp.com/).

The project focuses on validating API functionality, verifying response data, testing authentication, and identifying unexpected API behavior through positive and negative test scenarios.

The framework is built with **Python, Requests, and Pytest**, with **GitHub Actions** used for continuous integration.

## Project Overview

The main goal of this project was to build a structured and reusable API automation framework rather than writing individual test scripts.

The framework covers the main booking operations:

- **GET** – Retrieve all bookings and booking details by ID.
- **POST** – Create new bookings.
- **PUT** – Update existing bookings.
- **PATCH** – Partially update bookings.
- **DELETE** – Delete bookings.
- **Authentication** – Generate and use authentication tokens for protected endpoints.

Both positive and negative test scenarios are included to verify expected behavior and identify how the API handles invalid input.

## Technologies Used

- **Python** – Main programming language.
- **Requests** – Sending HTTP requests and handling API responses.
- **Pytest** – Test execution, assertions, and fixtures.
- **Git** – Version control.
- **GitHub** – Source code repository.
- **GitHub Actions** – Continuous integration and automated test execution.

## Project Structure

```text
API-Test-Automation-Framework/
│
├── .github/
│   └── workflows/
│       └── test.yml
│
├── clients/
│   └── booking_client.py
│
├── config/
│   └── config.py
|
│── screenshots/
│   └── api-test-report.png
|
├── report.html
|
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_booking.py
│   └── test_booking_negative.py
│
├── .gitignore
└── requirements.txt
```

### Folder and File Description

**clients/booking_client.py**

Contains the `BookingClient` class, which centralizes API requests and provides reusable methods for interacting with the booking endpoints.

**config/config.py**

Stores the base URL used by the API client.

**tests/conftest.py**

Contains shared Pytest fixtures used for test setup, authentication, booking creation, and test data cleanup.

**tests/test_auth.py**

Contains authentication-related test scenarios.

**tests/test_booking.py**

Contains positive test scenarios for booking operations, including retrieving, creating, updating, and deleting bookings.

**tests/test_booking_negative.py**

Contains negative test scenarios that check how the API handles invalid data, missing fields, incorrect data types, invalid IDs, and authentication errors.

**.github/workflows/test.yml**

Defines the GitHub Actions workflow responsible for automatically installing dependencies and running the test suite.

**requirements.txt**

Lists the Python dependencies required to run the project.

## Framework Design

The project uses an API Client approach to separate HTTP request logic from test logic.

Instead of sending HTTP requests directly from every test, reusable methods are defined in the `BookingClient` class.

Pytest fixtures are used to share common resources between tests and manage test data.

For example, bookings created during test execution are deleted afterward to avoid leaving unnecessary test data behind.

This structure makes the framework easier to maintain, extend, and reuse.

## Test Coverage

The test suite covers the following areas:

### Authentication

- Successful token generation.
- Authentication response validation.
- Use of authentication tokens for protected operations.

### Positive Testing

- Retrieving all bookings.
- Retrieving a booking by ID.
- Validating response status codes and response structure.
- Creating a new booking.
- Updating a booking using PUT.
- Partially updating a booking using PATCH.
- Deleting a booking.
- Verifying that a deleted booking can no longer be retrieved.

### Negative Testing

- Missing required fields.
- Invalid data types.
- Null and empty values.
- Invalid date formats.
- Invalid booking IDs.
- Invalid authentication tokens.
- Empty request bodies.
- Unexpected API responses and data persistence.

## Negative Testing – API Behavior Findings

During negative testing, several unexpected behaviors were identified.

Some requests that would normally be expected to return a client error (`400 Bad Request`) were accepted with a successful response (`200 OK`) or resulted in a server error (`500 Internal Server Error`).

The following findings are based on the observed behavior during test execution.

| Scenario | Expected behavior | Actual API behavior |
|---|---|---|
| POST with missing required fields | 400 Bad Request | 500 Internal Server Error |
| POST with invalid data types | 400 Bad Request | 500 Internal Server Error or 200 OK, depending on the field |
| POST with invalid date values | 400 Bad Request | 200 OK with malformed date values |
| PUT with invalid totalprice (`"abc"`) | 400 Bad Request | 200 OK; value stored as `null` |
| PUT with invalid depositpaid (`"abc"`) | 400 Bad Request | 200 OK; value converted to `true` |
| PUT with invalid booking ID | 404 Not Found | 405 Method Not Allowed |
| PATCH with invalid totalprice (`"abc"`) | 400 Bad Request | 200 OK; value stored as `null` |
| PATCH with invalid depositpaid (`"abc"`) | 400 Bad Request | 200 OK; value converted to `true` |
| PATCH with invalid checkin date | 400 Bad Request | 200 OK; both dates changed to malformed values |
| PATCH with invalid booking ID | 404 Not Found | 405 Method Not Allowed |
| PATCH with invalid authentication token | 403 Forbidden | 403 Forbidden |

Additional testing also showed that some `null` and empty values were accepted and persisted instead of being rejected.

These findings demonstrate why checking only the HTTP status code is not sufficient. In several scenarios, an apparently successful response was followed by a GET request that confirmed invalid data had actually been stored.

The negative tests preserve the expected behavior as assertions, while known API deviations are marked as expected failures (`xfail`) in Pytest.

## Running the Tests Locally

### 1. Clone the repository

```bash
git clone https://github.com/Jovan483/API-Test-Automation-Framework.git
```

### 2. Navigate to the project directory

```bash
cd API-Test-Automation-Framework
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the test suite

```bash
python -m pytest -v
```

Pytest will execute the test scenarios and display the results in the terminal.

## Continuous Integration – GitHub Actions

GitHub Actions is configured to automatically execute the test suite whenever changes are pushed to the repository or a pull request is created.

The workflow performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs the required dependencies.
4. Runs the complete Pytest test suite.

This allows test execution to be verified automatically without manually running the tests after every code change.

## Test Results

The latest test execution produced the following results:

| Result | Count |
|---|---:|
| Passed | 23 |
| XFailed | 24 |
| Failed | 0 |
| **Total** | **47** |

The `xfail` status is used for scenarios where the API behavior differs from the expected behavior.

Strict xfail handling is enabled so that if a previously failing scenario unexpectedly starts passing, Pytest reports it as an XPASS failure. This helps identify changes in API behavior that may require reviewing the test expectations and removing the corresponding marker.

### HTML Test Report

The project uses **pytest-html** to generate detailed HTML test reports.

[View HTML Test Report](report.html)

### Test Report Preview

![API Test Report](screenshots/api-test-report.png)

To generate a new HTML report, run:

```bash
python -m pytest --html=report.html --self-contained-html
```

## Future Improvements

Potential improvements for the framework include:

- Expanding test coverage with additional edge cases.
- Improving test reporting.
- Adding parameterized tests where appropriate.
- Extending API response and schema validation.
- Improving configuration and test data management.

## Author

**Jovan Grbić**

GitHub: [Jovan483](https://github.com/Jovan483)
