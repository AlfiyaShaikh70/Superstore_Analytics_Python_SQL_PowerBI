# Beat Claude — AI Hiring Companion (Prototype)

This folder contains a lightweight, deterministic prototype for the HR challenge:

1. **JD Parser** extracts role, seniority, domain, skills, and responsibilities.
2. **Question Generator** builds a mixed assessment (MCQ, short answer, scenario, mini-task).
3. **AI Scorer** evaluates candidate responses using keyword coverage for consistency.
4. **Leaderboard** ranks candidates and recommends who to advance.

## Run the demo

```bash
python3 ai_hiring_companion/hiring_companion.py
```

The script reads:
- `sample_data/sample_jd_marketing.txt`
- `sample_data/candidate_responses.json`

and prints a structured JSON output with parsed JD details, generated assessment, and ranked candidate recommendations.

## Why this baseline helps

- **Consistent scoring**: deterministic rubric-based scoring ensures same answer => same score.
- **Cross-function support**: domain detection covers marketing, finance, engineering, operations, and HR.
- **Fast generation**: entirely local and template-based, so assessment generation is near-instant.
- **Recruiter override ready**: output includes explicit recommendation field (`Advance` / `Hold`) that can be manually overridden in a UI layer.

## Next steps to production

- Replace keyword scorer with LLM rubric grading + calibration examples.
- Add FastAPI backend and React/Lovable frontend for timed assessments.
- Persist attempts/results in PostgreSQL and add audit logs.
- Deploy on cloud (Render/Fly.io/Vercel) and expose live recruiter dashboard URL.
