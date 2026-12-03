# CampusLens AI - AI Integration Contract

## Main Entry Point

backend/app/ai/ai_service.py

Function: analyze_signal

The existing backend depends on this function signature
and its returned dictionary keys.

## Input Parameters

- title: str
- description: str
- location_name: Optional[str] = None
- reopen_count: int = 0
- previous_descriptions: list[str] = []
- location_signal_count: int = 0

Preserve backward compatibility when updating this function.

## Required Output Fields

| Field | Type | Purpose |
|-------|------|---------|
| ai_category | string | Predicted issue category |
| ai_sentiment | string | Sentiment classification |
| ai_priority | string | Suggested priority |
| ai_summary | string | Generated issue summary |
| suggested_department | string | Recommended department |
| duplicate_score | number | Duplicate detection score |
| hotspot_score | number | Hotspot score |

## AI Modules

- classifier.py
- classifier_fallback.py
- sentiment.py
- priority_engine.py
- summarizer.py
- duplicate_detector.py
- hotspot_detector.py
- embedding_service.py
- ai_service.py

## Processing Pipeline

1. Normalize signal text.
2. Classify issue and recommend department.
3. Analyze sentiment.
4. Calculate duplicate score.
5. Calculate hotspot score.
6. Calculate priority.
7. Generate summary.
8. Return backend-compatible analysis dictionary.

## Dependencies

- NumPy
- Sentence Transformers
- VADER Sentiment

Embedding models may require an initial model download.

## Fallback Behavior

The AI service uses lazy imports and exception handling
to reduce failures caused by unavailable AI dependencies.

Default fallback values include:

- Category: general
- Department: General Administration
- Sentiment: neutral
- Priority: low
- Duplicate score: 0.0
- Hotspot score: 0.0

Summary fallback uses the first 150 characters of
the available signal text.

## Frontend Integration

AI analysis is performed by the backend.

The frontend consumes AI fields from signal responses.

Do not duplicate AI processing inside the frontend.

Display AI recommendations as recommendations,
not independently verified facts.

Do not invent confidence scores or assume that
duplicate and hotspot scores are percentages.

## Known Limitations

- Fallback values may be returned without an explicit
  indication that an AI component failed.
- Successful signal creation does not prove that every
  AI component executed successfully.
- Classification confidence is normalized internally
  but is not included in the current output contract.
- previous_descriptions uses a mutable default argument.
- ai_orchestration_service.py is currently empty and
  no references to it were found during inspection.
- AI accuracy and model performance require further testing.

## Branch Compatibility

Current frontend branch: frontend-core

The separate ai-on-postgres-sla branch contains
AI integration commit d42b802.

That commit has not been merged into frontend-core.

Any future AI integration must preserve the current
backend workflows, permissions, migrations, SLA services
and response contracts.

Do not blindly merge alternative backend branches.
