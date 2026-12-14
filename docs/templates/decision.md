# Design decision

Draft • Record actual results only. Keep secrets and personal data out of Git.

## Context

Question, affected flows, inputs, status and date.

## Options

Compare at least two feasible options using the same constraints.

## Chosen direction

Reason, consequences, change cost, rollback and trigger to revisit.

## Copy for each record

Use a unique ID. Replace Pending with observations or a reasoned N/A. Link to restricted evidence by safe reference only.

| Field | Entry |
| --- | --- |
| Reference | ADR-___ |
| Decision owner | Pending |
| Status and date | Pending |
| Constraints and options | Pending |
| Evidence and trade-offs | Pending |
| Choice and affected Q / BR IDs | Pending |
| Migration and reversal | Pending |
| Review trigger | Pending |

## Illustrative example · Q259–260 · Queue choice

A durable PostgreSQL outbox with one dispatcher can be tested first. Compare it with Celery and a licensed broker against real queue lag, memory, cost, safe retries and solo maintenance. Revisit when measured load breaches the agreed target.

Example only. No execution, approval or incident is implied.
