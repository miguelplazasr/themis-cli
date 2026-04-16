def render_inbox_claude(name: str) -> str:
    return f"""# Idea: {name}

## Problem
(What problem are you trying to solve?)

## Hypothesis
(What's your proposed solution?)

## Open Questions
(What do you still need to figure out?)

## Context
(Relevant notes from research)
"""


def render_inbox_readme(name: str) -> str:
    return f"""# {name}

## Problem
(What real problem does this project solve?)

## Target Audience
(Who is this for?)

## MVP Scope
(What is the smallest thing that can validate the idea?)

## Out of Scope
(What will NOT be built yet?)

## Success Criteria
(How do we know this is working?)
"""


def render_project_claude(name: str, stack: str, research_notes: str = "") -> str:
    notes_section = ""
    if research_notes:
        notes_section = f"\n## Research Notes\n{research_notes}\n"

    return f"""# {name}

## Stack
- Type: {stack}
- (add frameworks, DB, etc.)

## Conventions
- Commits in English: feat / fix / chore / docs
- Tests required for business logic
- Important decisions → docs/decisions/

## Rules
- Do not implement without understanding the problem first
- Prefer simple and reversible solutions
- Ask before assuming if context is missing
- Explain trade-offs when more than one valid option exists

## Current Status
- Stage: MVP
- Last updated: (update this)
{notes_section}"""


def render_decision_template() -> str:
    return """# 000 - Decision Title

**Date:** YYYY-MM-DD
**Status:** Proposed | Accepted | Rejected

## Context
(What situation led to this decision?)

## Decision
(What did we decide?)

## Alternatives Considered
(What other options were evaluated?)

## Trade-offs
(What do we gain and what do we lose?)
"""
