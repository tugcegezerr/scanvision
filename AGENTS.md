# ScanVision Development Standards

## 1. Repository scope and workflow

- Work from the existing `scanvision` repository root. Do not create a nested project.
- Keep the legacy `smart-document-scanner` directory and ZIP unchanged. Use them as read-only references.
- Read `PROJECT_PLAN.md` before implementing a milestone. When asked to plan, first present the proposed structure, dependencies, and tests, then wait for the user's approval before editing.
- Make one small, testable change at a time. Keep the README and run instructions accurate for the features that currently work.
- Pause at the end of each milestone for review. Do not begin the next milestone until the user approves it.

## 2. Language and documentation

- Communicate with the user in Turkish. Explain technical decisions and image-processing behavior in Turkish.
- Keep the user interface in Turkish for now. Structure interface text so Turkish and English localization can be added later.
- Use English for source filenames, directory names, identifiers, comments, and docstrings. Follow PEP 8 for Python code. Write code comments and docstrings in concise technical English.
- Keep public project documentation bilingual. Each document must contain a Turkish section followed by an equivalent English section. Apply changes to both sections together and preserve matching scope, numbers, commands, and technical details.
- Put working Turkish and English section links at the beginning of `README.md`.
- Document current and planned features separately. Never describe an unimplemented feature as available.
- Preserve code blocks, commands, paths, identifiers, parameter names, CSV schemas, and JSON schemas. Translate their explanations and data dictionaries.
- Keep README content concise. Put detailed educational algorithm explanations in `docs/` when they would make the README unwieldy.
- Use clear Markdown headings, working links, and UTF-8 text. Avoid decorative clutter and excessive emoji.

## 3. Image-processing explanations

For every new image-processing algorithm, document its name, purpose, operation, mathematical basis and formula when applicable, input, output, OpenCV/NumPy functions, parameters and rationale, benefits, limitations, concrete failure cases, project location, and actual tests and results.

Provide Turkish and English explanations. Use GitHub Markdown-compatible LaTeX for mathematical expressions. For each algorithm, make its input, operation, output, and a concrete failure case explicit. Never present synthetic-image results as real-world accuracy.

## 4. Dependencies and local data

- Use the repository-local `.venv` for Python development.
- Record only dependencies used by the current implementation. Keep runtime and development/test dependencies separate when practical.
- Keep private originals, previews, archives, exports, databases, and temporary uploads under `data/`. Do not log document contents.
- Add only explicitly approved, non-sensitive fixtures to version control. Keep generated files, personal images, local databases, credentials, and virtual environments out of Git.

## 5. Testing and reporting

- Run relevant tests after each meaningful implementation change. Report exactly which tests ran, their results, failures, and anything unverified.
- Keep synthetic-image tests separate from real-photo evaluations. State the methods, parameters, sample counts, and environment for measurements.
- Use the same conditions for performance comparisons. Distinguish automated tests from manual checks.
- Attribute manual checks to the person who performed them. Do not report user-performed checks as assistant-performed checks.
- Do not invent results or present estimates as measurements. Do not claim that a test ran when it could not run.

## 6. Access and failure handling

- Clearly tell the user when permission restrictions, file-access errors, network issues, package installation problems, environment limits, or technical failures prevent an operation.
- Request user permission when it is required. Explain the reason and the blocked operation.
- Do not silently skip failed work or report incomplete work as complete. If an alternative method is used, state which method was used and why.
- Give step-by-step commands when the user must perform a manual operation.
- Identify important incomplete work before moving to another milestone.

## 7. Git and GitHub

- Review `git status` and the complete relevant diff before committing.
- Suggest a separate, concise English Conventional Commit message for each meaningful change. Use `feat`, `fix`, `docs`, `refactor`, `test`, `style`, or `chore` according to the change.
- Do not commit or push without the user's explicit approval. Stage only files relevant to the approved change.
- Never include private documents, uploaded photos, databases, temporary files, secrets, or virtual environments in a commit.
- Verify that commit and push commands succeeded. Report a failed push as failed.
- Do not rewrite or otherwise alter existing commit history without explicit authorization.

## 8. End-of-task report

Finish each task with a Turkish status report using these headings. State “Yok” or “Uygulanmadı” where a section has no items.

1. Tamamlanan işlemler
2. Oluşturulan dosyalar
3. Değiştirilen dosyalar
4. Başarısız işlemler
5. İzin ve erişim engelleri
6. Gerçekleştirilen testler ve sonuçları
7. Doğrulanamayan işlemler
8. Kullanıcının manuel olarak yapması gereken işlemler
9. Önerilen commit mesajları
10. Bir sonraki geliştirme adımı
