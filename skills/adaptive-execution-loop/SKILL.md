---
name: adaptive-execution-loop
description: Keep any multi-step execution focused with one compact task.md. Use when the outcome is clear enough to name but the path, taste criteria, verifier, or implementation details may evolve, especially for multi-step, design/taste-heavy, local-to-production, or end-to-end work where Codex needs durable success criteria without over-documenting.
---

# Adaptive Execution Loop

Use one `task.md` as the operating surface for any multi-step work. The file exists to keep the north star, success criteria, constraints, and outcome-quality learnings visible while Codex executes.

## When To Use

- The user wants complete durable execution.
- The work depends on subjective quality, taste, iteration, or unclear verification.
- The task needs local and possibly production proof.
- The task may span enough steps that intent could drift.

Do not use this skill for simple tasks that can be completed and verified immediately.

## What Is Involved

1. Create or update `docs/execution/<task-slug>/task.md`.
2. Write one north star outcome: the final real-world state, not the method.
3. Name one concrete pilot case: the exact object, campaign, user journey, URL, record, account, file, or scenario that will prove the work first.
4. Convert success into tangible checkbox criteria with verifiers.
5. Capture preferences and constraints that should shape decisions.
6. Work against the checkboxes until each in-scope criterion has proof.
7. Add learnings only when they improve outcome quality, prevent a repeated mistake, or prove/disprove a success criterion.

For design or taste-heavy work, such as a landing page builder, make the taste measurable enough to act on: target users, required screens/states, visual qualities to preserve, examples or anti-examples if provided, and screenshot/browser verification points.

## Task Format

Use this exact structure:

```markdown
# Task: <short name>

## North Star
One concrete outcome. Describe the final real-world state, not the method.

## Pilot Case
The specific first real case/scenario this task will use as proof. Include exact ids, URLs, inputs, accounts, or artifacts when known. If the user did not provide one, choose the highest-signal existing failing or representative case and state why.

## Success Criteria
- [ ] Tangible outcome 1, with how it will be verified.
- [ ] Tangible outcome 2, with how it will be verified.
- [ ] Local proof captured.
- [ ] Production proof captured, if in scope.

## Preferences / Constraints
- Constraint or preference.
- Risk boundary.
- Do-not-break rule.

## Learnings (outcome quality based)
- `timestamp` command/action -> result/proof artifact.
```

## Discipline

- Keep `task.md` compact and decision-relevant.
- Every task must include a concrete `Pilot Case`. Do not leave the pilot implicit in generic success criteria.
- Do not add routine command logs.
- Do not create extra tracker files unless the user explicitly asks.
- Do not let learnings become a diary.
- If a verifier is wrong, fix the verifier instead of rewriting the task goal.
- Ask only the highest-leverage question when a success criterion or constraint cannot be inferred.

## Scripts

- `scripts/init_task.py`
  Create the task folder and seed `task.md`.

## Templates

Use `assets/task-template/task.md` as the default structure. Keep the headings stable so humans and LLMs can navigate it quickly.
