# CampusLens AI - Development Setup

## Prerequisites

Reference development environment:

- Python 3.13.1
- Node.js 24.14.0
- npm 11.9.0
- PostgreSQL
- Git
- VS Code
- Android Studio (for Android emulator testing)

## 1. Clone the Repository

    git clone -b frontend-core https://github.com/vkgonesane/CampusLensAI.git
    cd CampusLensAI

## 2. Configure the Backend

Open PowerShell in the repository root.

    cd backend
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    python -m pip install -r requirements-dev.txt
    Copy-Item .env.example .env

Configure the backend .env file with:

- DATABASE_URL
- SECRET_KEY
- JWT_ALGORITHM
- ACCESS_TOKEN_EXPIRE_MINUTES

Create a local PostgreSQL database named campuslens,
or use another database name and update DATABASE_URL.

Use your own PostgreSQL credentials and a strong,
randomly generated JWT secret.

Do not use production credentials for development.

## 3. Apply Database Migrations

From the backend directory:

    python -m alembic upgrade head

## 4. Start the Backend

    python -m uvicorn app.main:app --reload --port 8000

Available URLs:

- API: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health
- Database health: http://127.0.0.1:8000/health/db

Keep this terminal running.

## 5. Configure the Frontend

Open another PowerShell terminal in the repository root.

    cd frontend
    npm ci
    Copy-Item .env.example .env

The default frontend configuration is:

    EXPO_PUBLIC_API_URL=http://127.0.0.1:8000

## 6. Start Expo Web

    npm run web

Expected development URL:

    http://localhost:8081

The backend currently permits local web origins
on ports 8081 and 19006.

## 7. Android Development

Android is supported by the shared Expo codebase,
but complete native testing is still pending.

For a physical Android device, localhost refers
to the device itself, not the development computer.

Start the backend with:

    python -m uvicorn app.main:app --host 0.0.0.0 --port 8000

Set EXPO_PUBLIC_API_URL to the development computer's
local network IP address and port 8000.

Both devices must be on a suitable trusted network.
Check Windows Firewall permissions if necessary.

For the standard Android Studio emulator,
10.0.2.2 can normally reach the host computer.

Use an Expo-compatible Android client or development build.

Do not expose the development backend publicly.

## 8. Frontend Validation

From the frontend directory:

    npx --no-install tsc --noEmit

## 9. Backend Validation

From the backend directory with the virtual
environment activated:

    python -m pip check

Review test database configuration before running pytest.

Tests must not modify production or important local data.

## 10. Blockchain Service

The blockchain service is maintained separately
on the blockchain-audit branch.

It is not required for ordinary frontend development.

See blockchain-integration.md for integration requirements.

## Troubleshooting

### Backend connection failure

- Confirm the backend is running.
- Verify the frontend API URL.
- Verify database connectivity.
- Check CORS configuration.
- Restart Expo after environment variable changes.

### Authentication failure

- Verify the account exists.
- Verify credentials.
- Check token expiry.
- Inspect the Swagger API response.

### Missing dependencies

Install the repository dependencies before changing versions.
Coordinate dependency upgrades with the team.

## Security

Never commit:

- Private .env files
- JWT secrets
- Database credentials
- Blockchain API keys
- Local databases
- Uploaded evidence
- Virtual environments
- node_modules

The .env.example files are safe configuration templates.

## Validation Status

The existing frontend passed TypeScript compilation.
A clean installation on another computer and fresh
end-to-end testing remain pending.
