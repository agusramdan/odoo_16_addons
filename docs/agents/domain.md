# Domain Docs

The engineering skills should use the repository's domain documentation when
exploring approval behavior.

## Before exploring

- Read the root `GLOSSARY.md` if it exists.
- Read relevant decisions in `docs/adr/`.
- Read relevant requirements in `docs/specs/`.
- If a glossary does not exist, proceed without creating one up front.

## Context layout

This repository has one approval bounded context. `amr_approval` contains the
core workflow; `amr_approval_demo` is an optional addon that depends on it.

Use a single-context layout: a root `GLOSSARY.md` and `docs/adr/`. No
`GLOSSARY.md` exists yet; create it only when domain work resolves terms that
need to be recorded.
