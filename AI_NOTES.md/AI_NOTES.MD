# AI Usage Notes

## AI Tools Used

- ChatGPT

---

## 1. AI-generated vs. self-written work

AI was used to assist with:

- Creating the initial FastAPI project structure
- Designing the REST API endpoints
- Generating boilerplate code for models, storage, and API routes
- Writing basic pytest test cases
- Creating the README documentation

The implementation, debugging, testing, and project setup were completed by me. I manually integrated the generated code, verified that each endpoint worked correctly, and fixed issues encountered during development.

---

## 2. Validation and changes made

I reviewed and tested all generated code.

Changes made include:

- Fixed JSON serialization for date objects using `model_dump(mode="json")`.
- Corrected project structure and imports.
- Added duplicate expense ID validation.
- Tested every endpoint using Swagger UI.
- Added and executed pytest test cases.
- Improved the README with installation and usage instructions.

---

## 3. AI suggestions not used

Some AI suggestions were intentionally not included:

- Docker support
- Database integration (SQLite/PostgreSQL)
- Automatic ID generation

These features were omitted to keep the implementation aligned with the assignment requirements, which specify that JSON or in-memory storage is sufficient.