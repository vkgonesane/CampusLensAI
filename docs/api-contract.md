# CampusLens AI - API Contract

## Base URL

http://127.0.0.1:8000

Frontend environment variable:

EXPO_PUBLIC_API_URL

Interactive API documentation:

http://127.0.0.1:8000/docs

The backend OpenAPI schema is the authoritative source
for request bodies, response schemas and validation rules.

## Authentication

Protected requests require:

Authorization: Bearer <access_token>

The frontend Axios client automatically attaches the token.

The current request timeout is 15000 milliseconds.

Automatic handling of expired sessions remains pending.

## Authentication Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | /auth/register | Register account |
| POST | /auth/login | Authenticate user |
| POST | /auth/swagger-login | Swagger authentication |
| GET | /auth/me | Current authenticated user |

Login request fields:

- email
- password

## Signal Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | /signals/ | Create signal |
| GET | /signals/ | List signals |
| GET | /signals/{signal_id} | Signal details |
| GET | /signals/{signal_id}/activity | Activity history |
| POST | /signals/{signal_id}/attachments | Upload attachment |
| GET | /signals/{signal_id}/attachments | List attachments |
| POST | /signals/{signal_id}/comments | Create comment |
| GET | /signals/{signal_id}/comments | List comments |
| PUT | /signals/{signal_id}/review | Review signal |
| PUT | /signals/{signal_id}/assign | Assign signal |
| PUT | /signals/{signal_id}/start-work | Start work |
| PUT | /signals/{signal_id}/mark-fixed | Mark fixed |
| PUT | /signals/{signal_id}/send-to-supervisor | Submit for review |
| PUT | /signals/{signal_id}/close | Close signal |
| PUT | /signals/{signal_id}/status | Update status |
| POST | /signals/{signal_id}/reopen | Reopen signal |

## Signal Creation

Current frontend request fields:

Required:
- title
- description

Optional:
- category
- location_name
- latitude
- longitude

## Signal Listing

Current frontend response type:

- total
- page
- per_page
- results

Pagination UI remains pending.

## Attachments

Upload using multipart/form-data.

Form field name: file

The existing frontend has separate web and native
file handling implementations.

Native Android upload testing remains pending.

Attachment metadata includes:

- id
- signal_id
- uploaded_by
- original_filename
- stored_filename
- file_path
- content_type
- file_size_bytes
- created_at

The backend currently serves uploaded files through
a static /uploads mount.

Access control for uploaded evidence requires security
review before production deployment.

## Comments

Create comment request:

    {"comment": "Comment text"}

## Reopening

Reopen request:

    {"reason": "Reason for reopening"}

Complete end-to-end reopening testing remains pending.

## Analytics Endpoints

| Method | Endpoint |
|--------|----------|
| GET | /analytics/overview |
| GET | /analytics/status-breakdown |
| GET | /analytics/priority-breakdown |
| GET | /analytics/category-breakdown |
| GET | /analytics/department-breakdown |
| GET | /analytics/hotspots |

Current frontend overview response type:

- total_signals
- open_signals
- closed_signals
- reopened_signals
- high_priority_signals

## Notification Endpoints

| Method | Endpoint |
|--------|----------|
| GET | /notifications/ |
| GET | /notifications/unread-count |
| PUT | /notifications/{notification_id}/read |

Frontend notification integration remains pending.

## User Endpoints

| Method | Endpoint |
|--------|----------|
| GET | /users/ |

## Health Endpoints

- GET /
- GET /health
- GET /health/db
- GET /db-health

## Frontend API Files

- client.ts: Axios configuration and authentication
- auth.api.ts: Login and current user
- signals.api.ts: Create, list and retrieve signals
- activity.api.ts: Activity history
- attachments.api.ts: Upload and retrieve attachments
- comments.api.ts: Create and retrieve comments
- analytics.api.ts: Analytics overview
- reopen.api.ts: Reopening requests

## Pending Frontend API Services

- Staff workflow actions
- Supervisor workflow actions
- Administrative workflow actions
- Notification management
- User listing
- Additional analytics
- Blockchain gateway integration

## Authorization

Backend role names:

- user
- department_staff
- supervisor
- admin

Frontend navigation must respect these roles.

Backend authorization remains authoritative.
Hiding a button does not enforce access control.

Verify exact role permissions, workflow transitions,
request schemas and response formats using the backend
implementation and OpenAPI documentation.

## Known Limitations

- Role-based frontend navigation is pending.
- Automatic expired-session handling is pending.
- Pagination UI is pending.
- Attachment access control requires review.
- Native Android behavior requires testing.
- Secure blockchain gateway is pending.
