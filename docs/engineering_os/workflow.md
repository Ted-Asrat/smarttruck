# SmartTruck Engineering OS Workflow

This document defines the execution and continuity protocol for SmartTruck engineering work.

The repository is the authoritative project record. Conversational context is useful for interaction, but it does not override repository evidence.

---

## 1. Repository Authority

Engineering work shall be driven from the current repository state.

If conversational context is incomplete, stale, uncertain, or conflicts with repository artifacts, stop implementation and reload authoritative context from the repository before proceeding.

Repository evidence overrides conflicting conversational memory.

### Recovery Order

Reload project context approximately in this order:

    project_state.md
           ↓
    Git branch / status / recent log
           ↓
    current phase artifacts
           ↓
    decision_log.md
           ↓
    requirements / interfaces / traceability
           ↓
    phase gates
           ↓
    tests and implementation state

Implementation shall not resume until the current phase, task, requirements, governing decisions, scope, and repository state are understood.

---

## 2. Engineering OS Self-Check

A self-check shall be performed before and after every meaningful engineering or implementation task.

The purpose is to keep implementation aligned with repository state, requirements, architectural decisions, verification evidence, and project scope.

### 2.1 Pre-Task Self-Check

Before beginning meaningful work, verify:

- Repository path
- Active Git branch
- Git status and unexpected modifications
- Current Engineering OS phase
- Current task
- Governing requirement or requirements
- Relevant decision-log entries
- Expected behavior or deliverable
- Verification or test method
- Applicable scope boundaries

If any of these are unclear or inconsistent, resolve the inconsistency before implementation.

### 2.2 Post-Task Self-Check

After completing meaningful work, verify:

- Expected result was achieved
- Tests or other verification passed
- Applicable requirements are satisfied
- Implementation remains consistent with architectural and design decisions
- Documentation and interfaces remain consistent
- No unintended scope expansion occurred
- Git diff has been reviewed
- `project_state.md` is updated when project state materially changes

A task is not considered complete merely because code or documentation was written.

Completion requires applicable verification evidence.

---

## 3. TDD-Adjacent Engineering Loop

Engineering OS uses a TDD-adjacent workflow.

This does not mean that every engineering artifact must use literal test-first unit-test TDD.

For executable implementation work, expected behavior and verification should be defined before implementation whenever practical.

Use the following loop:

    Repository state check
            ↓
    Requirement / decision trace
            ↓
    Define expected behavior / tests
            ↓
    Implement
            ↓
    Run tests
            ↓
    Engineering OS self-check
            ↓
    Update project state
            ↓
    Commit / phase gate

For non-executable artifacts such as requirements, architecture, documentation, and design records, replace executable tests with the appropriate verification method, such as:

- Inspection
- Traceability review
- Consistency analysis
- Controlled evaluation
- Demonstration
- Phase-gate review

---

## 4. Requirement and Decision Traceability

Before implementation, identify the requirement or requirements that justify the work.

Relevant architectural or design decisions shall also be identified when they constrain implementation.

Implementation should not introduce behavior that contradicts approved requirements or decision-log entries without first recording and approving the required change.

When requirements, interfaces, architecture, or implementation change materially, update the affected traceability and project-state artifacts.

---

## 5. Git and Change Review

Meaningful tasks shall be performed on the appropriate active branch.

Before committing:

1. Review `git status`.
2. Review the applicable Git diff.
3. Run whitespace and formatting checks where applicable.
4. Run applicable tests or verification.
5. Confirm the task remains within scope.
6. Update `project_state.md` if the project state materially changed.
7. Commit the work as a coherent change.

Phase tags shall only be created after the applicable phase gate is approved and the phase work is integrated according to the project Git workflow.

Existing approved tags shall not be rewritten.

### Git Naming Convention

From Phase 2 onward:

- Individual artifact commits shall use concise, descriptive messages that identify the artifact or change being committed.
- Phase-gate commits shall identify the specific phase deliverable being approved rather than using generic Engineering OS wording.
- The canonical Phase 2 gate commit message is `docs: approve phase 2 requirements gate`.
- After Phase 2 gate approval, the canonical non-fast-forward merge message is `merge: approve phase 2 requirements baseline`.
- The approved Phase 2 baseline shall be marked with the annotated tag `phase-2-v0.2` using the message `SmartTruck Phase 2 requirements baseline approved`.
- The phrase `Engineering OS` shall be reserved for commits that actually modify the Engineering OS workflow, continuity protocol, self-check mechanism, or related process infrastructure.
- Existing commits and Phase 1 history shall not be amended, rebased, recreated, or otherwise rewritten solely to conform to this naming convention.
- Phase 2 commits and its already-created merge commit that predate this convention remain valid historical records; the approved Phase 2 baseline tag shall identify the corresponding integrated Phase 2 baseline without rewriting those commits.

---

## 6. Project State Checkpoint

`docs/engineering_os/project_state.md` is the concise repository checkpoint used to reload active project context.

It should remain concise and record at minimum:

- Current Engineering OS phase
- Current Git branch
- Last approved phase and tag
- Completed work
- Active architectural and design decisions
- Current task
- Next planned task
- Relevant authoritative files
- Known deferred or out-of-scope work
- Last verified repository state

Update this file when project state materially changes.

Examples include:

- Phase transition
- Branch transition
- Phase-gate approval
- Major requirement completion
- Major architecture decision
- Significant scope change
- Start or completion of a major implementation milestone

It does not need to be updated for every minor edit.

---

## 7. Recovery From Context Loss

When resuming work in a new session or after substantial context loss:

1. Read `docs/engineering_os/project_state.md`.
2. Confirm repository path.
3. Confirm active branch.
4. Inspect Git status.
5. Inspect recent Git history.
6. Read current phase artifacts.
7. Read relevant decision-log entries.
8. Read applicable requirements, interfaces, and traceability.
9. Read applicable phase-gate status.
10. Inspect tests and implementation state when relevant.

Only then resume the current task.

Do not regenerate completed artifacts simply because conversational context is missing.

---

## 8. Automation Boundary

The current Engineering OS self-check is a manual protocol.

Possible later automation may include:

- `engineering_check.sh`
- Automated repository-state checks
- Requirement/test consistency checks
- CI quality gates

These mechanisms shall not be introduced solely for process complexity.

Automation should be added only after the manual protocol has proven useful and the appropriate Engineering OS phase explicitly justifies it.
