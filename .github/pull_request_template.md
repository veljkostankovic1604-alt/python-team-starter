## What and why
<!-- One or two sentences. Link the ticket if there is one. -->

## Checklist
- [ ] CI is green (format, lint, types, tests)
- [ ] The change is small and covers one concern
- [ ] New logic has a test, and bug fixes include a regression test
- [ ] Scripts: safe to re-run, `--dry-run` for anything that deletes, sends or writes
- [ ] Scripts: non-zero exit code on failure, timeouts on network calls
- [ ] No secrets, tokens or personal data in code or logs
- [ ] Commit messages follow `feat:` / `fix:` / `docs:` style
