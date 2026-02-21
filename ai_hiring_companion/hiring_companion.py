from __future__ import annotations

import json
import re
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List


@dataclass
class ParsedJD:
    role: str
    seniority: str
    domain: str
    skills: List[str]
    responsibilities: List[str]


@dataclass
class Question:
    qid: str
    qtype: str
    prompt: str
    ideal_keywords: List[str]
    points: int


@dataclass
class CandidateResult:
    name: str
    total_score: int
    max_score: int
    strength_areas: List[str]
    recommendation: str


SENIORITY_KEYWORDS = {
    "intern": "Intern",
    "junior": "Junior",
    "associate": "Associate",
    "mid": "Mid",
    "senior": "Senior",
    "lead": "Lead",
    "manager": "Manager",
    "director": "Director",
}

DOMAIN_HINTS = {
    "marketing": ["roas", "campaign", "meta ads", "cpa", "funnel"],
    "finance": ["budget", "forecast", "variance", "p&l", "cash flow"],
    "engineering": ["python", "api", "system design", "backend", "cloud"],
    "operations": ["process", "sop", "sla", "inventory", "logistics"],
    "hr": ["hiring", "interview", "talent", "onboarding", "performance review"],
}

SKILL_LIBRARY = [
    "python",
    "sql",
    "excel",
    "communication",
    "meta ads",
    "google ads",
    "forecasting",
    "data analysis",
    "stakeholder management",
    "a/b testing",
]


def parse_job_description(jd_text: str) -> ParsedJD:
    lowered = jd_text.lower()

    role_match = re.search(r"(?:hiring|looking for|position:?)\s+([\w\s\-/]+)", lowered)
    role = role_match.group(1).strip().title() if role_match else "Generalist Role"

    seniority = "Mid"
    for key, label in SENIORITY_KEYWORDS.items():
        if key in lowered:
            seniority = label
            break

    domain = "general"
    domain_scores: Dict[str, int] = {}
    for d, hints in DOMAIN_HINTS.items():
        domain_scores[d] = sum(1 for h in hints if h in lowered)
    if max(domain_scores.values(), default=0) > 0:
        domain = max(domain_scores, key=domain_scores.get)

    skills = [skill for skill in SKILL_LIBRARY if skill in lowered]
    if not skills:
        skills = ["communication", "data analysis"]

    responsibilities = [
        sent.strip(" -•")
        for sent in re.split(r"[\n\.]", jd_text)
        if len(sent.strip()) > 20
    ][:5]

    return ParsedJD(
        role=role,
        seniority=seniority,
        domain=domain.title(),
        skills=skills,
        responsibilities=responsibilities,
    )


def generate_assessment(parsed_jd: ParsedJD) -> List[Question]:
    base_questions = [
        Question(
            qid="MCQ-1",
            qtype="MCQ",
            prompt=f"Which metric best measures efficiency for a {parsed_jd.domain.lower()} growth campaign?",
            ideal_keywords=["roas", "cpa", "conversion"],
            points=10,
        ),
        Question(
            qid="SA-1",
            qtype="Short Answer",
            prompt=f"List 3 core responsibilities for a {parsed_jd.role.lower()} and how you'd prioritize them in the first 30 days.",
            ideal_keywords=parsed_jd.skills[:3] + ["prioritize", "impact"],
            points=20,
        ),
        Question(
            qid="SCEN-1",
            qtype="Scenario",
            prompt="A KPI has dropped 40% month-over-month. Describe your diagnosis framework and immediate action plan.",
            ideal_keywords=["root cause", "segmentation", "hypothesis", "experiment", "stakeholders"],
            points=30,
        ),
        Question(
            qid="TASK-1",
            qtype="Mini Task",
            prompt="Given a small data table, identify one anomaly and propose an intervention with expected impact.",
            ideal_keywords=["anomaly", "baseline", "intervention", "expected impact"],
            points=40,
        ),
    ]

    return base_questions


def score_response(response: str, ideal_keywords: List[str], max_points: int) -> int:
    text = response.lower()
    matches = sum(1 for kw in ideal_keywords if kw.lower() in text)
    coverage = matches / max(len(ideal_keywords), 1)
    return round(max_points * min(coverage, 1.0))


def evaluate_candidates(questions: List[Question], candidates: List[Dict]) -> List[CandidateResult]:
    results: List[CandidateResult] = []
    max_score = sum(q.points for q in questions)

    for candidate in candidates:
        total = 0
        strength_hits: Dict[str, int] = {}

        for q in questions:
            answer = candidate.get("answers", {}).get(q.qid, "")
            score = score_response(answer, q.ideal_keywords, q.points)
            total += score

            for kw in q.ideal_keywords:
                if kw.lower() in answer.lower():
                    strength_hits[kw] = strength_hits.get(kw, 0) + 1

        strengths = [k for k, _ in sorted(strength_hits.items(), key=lambda x: x[1], reverse=True)[:3]]

        percentage = (total / max_score) * 100 if max_score else 0
        recommendation = "Advance" if percentage >= 70 else "Hold"

        results.append(
            CandidateResult(
                name=candidate["name"],
                total_score=total,
                max_score=max_score,
                strength_areas=strengths,
                recommendation=recommendation,
            )
        )

    return sorted(results, key=lambda r: r.total_score, reverse=True)


def run_demo(jd_path: Path, candidates_path: Path) -> Dict:
    jd_text = jd_path.read_text(encoding="utf-8")
    candidates = json.loads(candidates_path.read_text(encoding="utf-8"))

    parsed = parse_job_description(jd_text)
    questions = generate_assessment(parsed)
    leaderboard = evaluate_candidates(questions, candidates)

    return {
        "parsed_jd": asdict(parsed),
        "assessment": [asdict(q) for q in questions],
        "leaderboard": [asdict(r) for r in leaderboard],
    }


if __name__ == "__main__":
    base = Path(__file__).parent / "sample_data"
    output = run_demo(
        jd_path=base / "sample_jd_marketing.txt",
        candidates_path=base / "candidate_responses.json",
    )
    print(json.dumps(output, indent=2))
