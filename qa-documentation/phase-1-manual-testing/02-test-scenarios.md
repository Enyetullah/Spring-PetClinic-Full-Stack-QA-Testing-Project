# Phase 1 Test Scenarios - Spring PetClinic Manual Testing

## Test Scenario Summary

This document lists the main manual testing scenarios for the Spring PetClinic frontend application.

## Functional Test Scenarios

| Scenario ID | Scenario | Area | Priority |
|---|---|---|---|
| TS-001 | Verify homepage loads successfully | Homepage | High |
| TS-002 | Verify main navigation menu works | Navigation | High |
| TS-003 | Verify owners page opens successfully | Owners | High |
| TS-004 | Verify user can search for existing owners | Owners | High |
| TS-005 | Verify user can view owner details | Owners | High |
| TS-006 | Verify user can add a new owner | Owners | High |
| TS-007 | Verify user can edit an existing owner | Owners | High |
| TS-008 | Verify user can add a pet to an owner | Pets | High |
| TS-009 | Verify user can edit an existing pet | Pets | Medium |
| TS-010 | Verify user can add a visit for a pet | Visits | High |
| TS-011 | Verify visit appears in owner details after creation | Visits | High |
| TS-012 | Verify veterinarians page loads successfully | Veterinarians | Medium |
| TS-013 | Verify pet types are available when adding a pet | Pets | Medium |
| TS-014 | Verify required field validation on add owner form | Validation | High |
| TS-015 | Verify required field validation on add pet form | Validation | High |
| TS-016 | Verify required field validation on add visit form | Validation | High |
| TS-017 | Verify invalid owner search behavior | Negative Testing | Medium |
| TS-018 | Verify direct navigation to invalid routes | Negative Testing | Low |
| TS-019 | Verify cancel/back navigation behavior | Navigation | Medium |
| TS-020 | Verify application remains usable after page refresh | Navigation | Medium |

## Main Workflows Covered

### Owner Workflow

- Search owner
- Add owner
- Edit owner
- View owner details

### Pet Workflow

- Add pet
- Edit pet
- Connect pet to owner

### Visit Workflow

- Add visit
- View visit under pet history

### Veterinarian Workflow

- Open veterinarians page
- Verify veterinarian data displays correctly

### Validation Workflow

- Submit empty forms
- Submit forms with missing required fields
- Check visible validation messages

## Traceability to Test Case Files

| Scenario Area | Test Case File |
|---|---|
| Functional UI workflows | `03-manual-test-cases.md` |
| Negative and edge cases | `04-negative-and-edge-test-cases.md` |
| Bugs and observations | `05-bug-reports-and-findings.md` |
| Final results | `06-phase-1-summary-report.md` |
