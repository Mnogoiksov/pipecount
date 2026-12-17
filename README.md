# PipeCount

A construction estimating workflow prototype for layered PDF plans. The intake checks CAD layer metadata before accepting a job, avoiding charges for unsupported flattened files.

## Capabilities

- Layered PDF validation with optional content group (OCG) detection.
- Authenticated estimate intake, job tracking, credits and Stripe-backed billing integration.
- Backend modules for layer classification, geometry, segment processing, fitting inference and export.
- DXF intake is a future extension. Takeoff accuracy, production billing and end-to-end delivery have not been independently validated for this showcase.

## Application screenshots

Captured from the original Next.js frontend in an isolated local copy, with offline fonts and a newly generated synthetic plan image replacing the original private project drawing and related labels. Prices are prototype UI values, not a commercial offer. No accounts were created or payments processed.

### Landing and intake workflow
![Landing page](screenshots/01-landing.png)

### Workspace registration
![Registration](screenshots/02-registration.png)

### Layered plan viewer and takeoff workspace

![Layered plan viewer and takeoff workspace](screenshots/03-estimate-workspace.png)

The original workspace renders the synthetic plan with a local mock API. The plan passed the real offline layer-validation check described below; the quantity calculation was not executed.

## Offline validation check

The original local Python PDF-validation function was executed against a newly generated [synthetic layered PDF](demo/synthetic-plan.pdf). Result: accepted, 1 page, 3 detected layers (ARCH-WALL, PLUMB-COLD-WATER, PLUMB-SANITARY). This verifies intake validation, not quantity accuracy.

## Architecture

```mermaid
flowchart LR
    A[Next.js workspace] --> B[FastAPI intake]
    B --> C[PyMuPDF layer validation]
    C --> D[Estimate processing]
    B --> E[(Database)]
    B --> F[Billing integration]
```

## Selected code

[PDF validation](samples/pdf_validation.py) is an original application module that depends on the private layer-analysis package. It is not a standalone deployment.

## Stack

TypeScript · Next.js · Python · FastAPI · PyMuPDF · SQLAlchemy · PostgreSQL / SQLite · Stripe

## Repository scope

A technical portfolio showcase, excluding production configuration, account information, payment credentials, private source plans, uploaded drawings, databases and full application code.
