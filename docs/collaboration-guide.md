# CampusLens AI - Collaboration Guide

## Responsibilities

Ayush:
- Frontend development
- UI and UX design
- Role-based navigation
- Student, staff, supervisor and admin interfaces
- Frontend API integration
- Android and web testing

Backend and blockchain development:
- Core backend maintenance
- API compatibility
- Database migrations
- Blockchain gateway
- Security and deployment infrastructure

Coordinate changes that affect both responsibilities.

## Frontend Development Branch

frontend-core

Use this branch as the starting point for frontend work.

## Daily Development Workflow

Before starting work:

    git switch frontend-core
    git pull --ff-only origin frontend-core

For larger features, create a separate feature branch:

    git switch -c frontend/role-navigation

Inspect changes before committing:

    git status
    git diff

Stage only intended files.

Use descriptive commit messages.

Example:

    git commit -m "feat: implement role-based navigation"

Publish a feature branch:

    git push -u origin frontend/role-navigation

Review feature changes before merging them into frontend-core.

## Commit Message Conventions

- feat: New functionality
- fix: Bug correction
- refactor: Internal restructuring
- docs: Documentation
- test: Testing
- chore: Maintenance

## Development Rules

- Preserve existing working functionality.
- Do not force-push shared branches.
- Do not merge unrelated backend branches.
- Do not commit secrets or local data.
- Coordinate API changes before implementation.
- Test functionality before publishing changes.
- Use actual backend data wherever available.
- Clearly distinguish mock data from real data.
- Maintain Android and web compatibility.

## Backend Compatibility

frontend-core is based on backend-v1-stable (9b53732).

blockchain-audit shares that backend foundation.

The backend-core and ai-on-postgres-sla branches have
different development histories.

The latest AI integration commit d42b802 has not been
integrated into frontend-core.

Do not blindly merge these branches.

## Communication

Report:

- Completed features
- Current development tasks
- API requirements
- Bugs and blockers
- Backend changes needed
- Testing results
- Important design decisions

## Primary References

- frontend-handover.md
- development-setup.md
- api-contract.md
- ai-contract.md
- ui-design-guidelines.md
- blockchain-integration.md
