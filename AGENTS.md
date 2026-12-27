# ScanVision development guidelines

- Work in the existing scanvision repository root. Keep the legacy smart-document-scanner folder and ZIP unchanged. Use them only for reference.
- Read PROJECT_PLAN.md before implementing a new milestone. When asked to plan, present the proposed structure, dependencies and tests first and wait for approval before editing.
- Explain decisions and image processing in Turkish. For each algorithm, describe its input, operation, output and a concrete failure case. Use English filenames, identifiers and Conventional Commit messages. Start with a Turkish UI.
- Build one small, testable change at a time. Use a local .venv and record only the dependencies the implementation uses. Keep README.md and the run instructions consistent with the actual working features.
- Keep private originals, previews, archives, exports, databases and temporary uploads under data/. Avoid logging document contents. Only use explicitly approved, non-sensitive fixtures in version control.
- Run relevant tests after each change. Report what was tested, failures and anything still unverified. Never report synthetic examples as real-world accuracy.
- Review git status and the diff. Suggest a concise English commit message for each working change. Wait for the user's explicit approval before committing or pushing. Stage only relevant files.
- Pause at the end of each milestone for review.
