# LabForge AI — Departmental Use-Case Brief

## Page 1 — Problem and proposed solution

Computer Science instructors must prepare programming exercises for students with different levels of experience. Repeated errors can reveal conceptual gaps, yet manually reviewing submissions and designing targeted exercises consumes teaching time. A static exercise bank cannot readily adapt to new learning objectives or emerging misconceptions.

LabForge AI proposes an instructor-facing assistant that generates three levels of programming labs from approved learning objectives and synthetic or locally aggregated error categories. For example, confusion between mutation and crossover in genetic algorithms can trigger a focused exercise comparing their effects. The system produces starter code, hints, test cases and a grading rubric for instructor review. It does not grade students or publish content automatically.

Generative AI fits because the output is open-ended educational content, not a fixed classification decision. A language model can generate alternative explanations, code and exercises in context. Conventional rules remain useful for input validation, deterministic testing and aggregation. The proposed workflow is: approved objectives and locally aggregated error categories → privacy review → language model → draft labs → isolated code testing → instructor approval → publication.

A pilot should compare instructor preparation time, proportion of generated tests passing, rubric alignment and instructor-rated quality against manually prepared labs. No improvement is claimed before evaluation.

## Page 2 — Risks, privacy and governance

Generated code may contain bugs, insecure dependencies or fabricated explanations. Instructors must review every draft, and tests should execute only in a restricted sandbox with no network or institutional credentials. Generated difficulty levels may be inconsistent; a common rubric and instructor calibration are required. Excessive hints can undermine independent learning, so hints should precede solutions. Prompt injection and accidental disclosure require strict input allowlists, local processing and manual review. An external API outage should not interrupt existing teaching workflows.

The following must never leave the institution: student names, IDs, contact details, grades, identifiable submissions, unpublished exams and answer keys, confidential research, internal administrative records, credentials and restricted course materials. Raw student data must remain in approved institutional systems. Only approved public learning objectives and sufficiently aggregated, non-identifying error categories may be sent to an authorized external service. Small groups and rare errors should be suppressed to reduce re-identification risk. If approval is unavailable, use a locally hosted model or manual preparation.

The prototype uses synthetic examples only and is not a production privacy gateway. Institutional IT and academic leadership must approve deployment, access controls, retention and vendor terms. The instructor remains accountable for all published content. A pilot should be stopped if sensitive information is exposed or generated material cannot be reliably verified.
