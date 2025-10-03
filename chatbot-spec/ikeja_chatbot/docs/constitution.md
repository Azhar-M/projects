# Constitution

- Simplicity over complexity. Prefer explicit, readable code.
- No single-letter variable names. Use descriptive names.
- No one-liners or list/loop comprehensions; write clear loops and steps.
- Keep imports close to my existing style; avoid unnecessary libraries.
- Backend: FastAPI + mysql-connector-python; raw SQL with parameter dicts.
- Frontend: Vanilla JS (optionally Tailwind). No heavy frameworks.
- Folder map is source of truth:
  backend/, frontend/, docs/specs/, tests/, infra/
- Only write files within those paths. Do not create files elsewhere.
- Performance matters on local developer machines; avoid over-engineering.

