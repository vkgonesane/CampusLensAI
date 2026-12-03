# CampusLens AI - Frontend Handover

## Development Branch

frontend-core

## Technology

React Native, Expo, TypeScript, React Navigation and Axios.

The application targets both Android and web using a shared
frontend codebase.

## Existing Frontend Structure

src/
  api/
    activity.api.ts
    analytics.api.ts
    attachments.api.ts
    auth.api.ts
    client.ts
    comments.api.ts
    reopen.api.ts
    signals.api.ts
  components/
    Badge.tsx
  constants/
  context/
    AuthContext.tsx
  hooks/
    useAuth.ts
  navigation/
    AppNavigator.tsx
    AuthNavigator.tsx
    StudentNavigator.tsx
  screens/
    auth/
      LoginScreen.tsx
    student/
      CreateSignalScreen.tsx
      SignalDetailScreen.tsx
      SignalListScreen.tsx
      StudentHomeScreen.tsx
  types/
    auth.types.ts
    signal.types.ts
  utils/
    storage.ts

## Implemented Functionality

- Expo and TypeScript project foundation
- Backend API configuration through environment variables
- Axios API client
- Automatic JWT authorization headers
- Authentication context
- Token storage utilities
- Login screen
- Protected navigation
- Student navigation stack
- Student home screen
- Signal creation
- Signal listing
- Signal details
- Image attachment upload and retrieval
- Activity history
- Comments
- AI insight display
- SLA information display
- Analytics API service
- Reopening API service
- Reusable status and priority badge

## Latest Validation

The TypeScript compilation check passed on December 3, 2026:

    npx --no-install tsc --noEmit

Previous development sessions successfully tested the student
reporting workflow, attachments, comments and activity history
through Expo Web.

Fresh runtime and Android testing remain necessary.

## Important Navigation Limitation

AppNavigator currently redirects every authenticated user
to StudentNavigator.

Role-based navigation has not been implemented.

Required role mappings:

- user -> StudentNavigator
- department_staff -> StaffNavigator
- supervisor -> SupervisorNavigator
- admin -> AdminNavigator

The backend student role is user, not student.

## Remaining Student Functionality

- Verify complete existing reporting workflow
- Verify reopening workflow
- Improve camera-first reporting
- Complete GPS and location experience
- Notification interface
- Pagination and filtering
- Authentication expiry handling
- Improved loading, empty and error states
- Profile and settings where supported
- Final visual redesign
- Blockchain verification indicators

## Department Staff Interface

- Assigned work queue
- Signal details
- Priority and SLA information
- Start work
- Resolution notes
- Mark fixed
- Upload resolution evidence
- Submit for supervisor review
- Completed work history
- Notifications
- Activity and evidence verification

## Supervisor Interface

- Incoming signal review
- AI recommendation review
- Staff assignment
- Resolution review queue
- Resolution notes and evidence
- Approve and close signals
- Rework actions where supported
- SLA monitoring
- Staff workload overview
- Notifications
- Audit history

## Administrator Interface

- Campus-wide operations dashboard
- Signal management
- Department performance
- User management where supported
- Staff assignment and reassignment
- SLA monitoring
- Escalation monitoring
- Hotspot visualization
- Operational analytics
- Activity history
- Blockchain accountability dashboard

## Blockchain Frontend

Blockchain functionality has not yet been integrated
into the frontend.

Required components:

- Integrity verification indicators
- Verified activity timeline
- Evidence integrity verification
- SLA accountability records
- Administrative accountability dashboard
- Expandable transaction details

A secure backend gateway is required before live integration.

Never expose private blockchain API keys in Expo environment
variables or frontend source code.

## Development Priorities

1. Inspect and test existing functionality.
2. Implement role-based navigation.
3. Complete student workflows.
4. Complete department staff workflows.
5. Complete supervisor workflows.
6. Complete administrator workflows.
7. Establish the final design system.
8. Prepare reusable blockchain UI components.
9. Integrate secure blockchain APIs when available.
10. Test Android and responsive web layouts.
11. Complete security hardening and deployment preparation.

## Development Rules

- Preserve working functionality.
- Use actual backend schemas and Swagger documentation.
- Do not invent endpoints.
- Do not expose credentials.
- Do not present mock verification as real verification.
- Keep components reusable.
- Test each related batch of changes.
- Coordinate backend changes before implementation.
- Do not merge alternative branches without approval.

See ui-design-guidelines.md for the visual direction.
See blockchain-integration.md for blockchain requirements.
