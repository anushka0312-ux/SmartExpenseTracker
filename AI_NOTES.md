# AI Usage Notes

## AI Tool Used

ChatGPT (OpenAI)

## How AI Helped

- Helped design the project structure.
- Assisted in creating FastAPI CRUD endpoints.
- Helped debug routing and import issues.
- Assisted in writing API tests.
- Helped prepare project documentation.

## Manual Work Done

- Implemented and tested all API endpoints.
- Verified responses using Swagger UI.
- Fixed project structure and configuration issues.
- Executed and verified all test cases.# AI Usage Notes

## AI Tools Used

- ChatGPT (OpenAI)

## 1. AI-generated vs. manually written

I used ChatGPT to:

- Understand the assignment requirements.
- Generate an initial FastAPI project structure.
- Generate sample CRUD endpoint implementations.
- Generate example pytest test cases.
- Draft the README documentation.

I manually:

- Created and organized the project structure.
- Integrated the generated code into the project.
- Fixed import issues and project structure problems.
- Tested every endpoint using FastAPI Swagger UI.
- Verified all CRUD operations.
- Ran pytest and resolved test configuration issues.
- Updated the documentation.

## 2. Validation and changes

I did not use AI-generated code without verification.

I validated every endpoint using Swagger UI and confirmed:

- Expense creation
- Fetching expenses
- Updating expenses
- Deleting expenses
- Filtering by category
- Expense summary

I also executed:

python -m pytest

and confirmed that all tests passed successfully.

During development I modified AI-generated code to:

- Fix import errors.
- Correct routing.
- Improve project structure.
- Ensure compatibility with pytest.
- Correct API behavior after manual testing.

## 3. AI suggestions not used

Some suggested project structures and testing configurations were simplified or modified after manual verification because they were unnecessary for this assignment.

I also chose to keep JSON file storage instead of introducing a database because the assignment explicitly stated that no database was required.