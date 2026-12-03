# CampusLens AI - UI Design Guidelines

## Design Objective

Create a distinctive, professional and trustworthy campus
operations platform that feels intentionally designed.

Avoid generic AI-generated dashboard aesthetics.

## Visual Direction

- Calm and minimal
- Strong typography
- Clear visual hierarchy
- Restrained color palette
- Generous but purposeful spacing
- Consistent alignment
- High-quality iconography
- Accessible contrast
- Responsive layouts
- Subtle and purposeful animations

## Avoid

- Excessive cards
- Unnecessary gradients
- Excessive rounded containers
- Decorative dashboard statistics
- Overcrowded maps
- Excessive shadows
- Generic SaaS dashboard layouts
- Unnecessary glassmorphism
- Cryptocurrency-style visuals
- Animations that interrupt normal workflows

## Student Experience

The primary goal is effortless campus issue reporting.

Prioritize:

- Camera-first reporting
- Quick issue description
- Simple location selection
- Clear submission confirmation
- Easy status tracking
- Understandable resolution timelines

Students should not need to understand the internal
AI or blockchain architecture to use the application.

## Department Staff Experience

Prioritize:

- Clear assigned work queue
- Priority and SLA visibility
- Simple workflow actions
- Fast evidence submission
- Minimal navigation complexity

The interface should reduce operational stress.

## Supervisor Experience

Prioritize:

- Review and assignment workflows
- Resolution verification
- Staff workload visibility
- Escalation awareness
- Evidence and activity history

## Administrator Experience

Prioritize:

- Operational overview
- Meaningful analytics
- Department performance
- SLA monitoring
- Hotspot identification
- Accountability and verification

## Map Experience

Maps should be useful rather than decorative.

- Do not force students to interact with a complex map.
- Provide simple location selection during reporting.
- Give staff practical issue location information.
- Reserve advanced hotspot visualization for administrators.
- Avoid displaying excessive markers simultaneously.

## Blockchain Experience

Present blockchain as an accountability feature,
not as a cryptocurrency product.

Use understandable labels such as:

- Integrity verified
- Verification pending
- Integrity mismatch
- Verification unavailable

Only display verified status when supported by actual
verification results.

Technical transaction details should be expandable
rather than dominating the interface.

## Design Inspiration

Previously preferred reference:

Road Issues Reporting System by Mateusz Sajdak on Dribbble.

Use it as visual inspiration, not as a design to copy.

Additional inspiration sources:

- Mobbin
- Dribbble
- Behance
- Refero
- Linear
- Material Design guidelines

## Design System

Before implementing the final visual redesign,
establish reusable design tokens for:

- Colors
- Typography
- Spacing
- Border radii
- Elevation
- Icon sizes
- Status indicators
- Interaction states

Create reusable components instead of independently
styling every screen.

## Platform Strategy

Maintain one shared Expo codebase for Android and web.

Adapt navigation and layout to each screen size rather
than stretching mobile interfaces across desktop screens.

## Final Requirement

Every visual element should have a clear purpose.

Usability, accessibility and operational clarity
take priority over decorative complexity.
