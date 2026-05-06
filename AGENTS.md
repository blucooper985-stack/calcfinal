# AGENTS.md

## Cursor Cloud specific instructions

This is a single-file Python project that generates a Calculus 2 study guide in PDF and Markdown format.

### Running the application

```
python3 generate_study_guide.py
```

This produces `calc_2_final_study_guide.pdf` and `calc_2_final_study_guide.md` in the workspace root.

### Dependencies

Sole dependency is `reportlab` (PDF generation library), pinned in `requirements.txt`. Install with `pip install -r requirements.txt`.

### Notes

- There is no test suite, linter config, or CI pipeline in this repo.
- The script includes a `validate_content()` function that runs on startup and checks data integrity (20 topics, 80 questions, 4 choices each, valid answer letters).
- No services, databases, or external APIs are required. The script runs entirely offline.
