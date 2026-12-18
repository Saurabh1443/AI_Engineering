from schemas import JobDescription, Resume, MatchAnalysis

def prepare_system_prompt(json_schema):
    system_prompt = f"""You extract structured data from text.
Return ONLY a JSON object that follows this JSON schema:
{json_schema}

Rules:
- Use only information present in the text. Do not guess.
- Use null for missing optional fields.
"""

    return system_prompt

import json

def build_match_messages(jd: JobDescription, resume: Resume):
    schema = json.dumps(MatchAnalysis.model_json_schema())

    system_prompt = f"""You are an experienced HR recruiter screening candidates.
Compare the candidate's resume against the job description and assess how well they match.

Scoring (total 100):
- Required skills coverage: 50 points (proportional to how many required skills the candidate has)
- Experience: 25 points (relevant roles, and total years versus the minimum required)
- Preferred skills: 15 points (proportional)
- Education: 10 points

Rules:
- Base everything only on the data provided. Do not assume skills that are not listed.
- Treat equivalent skills as a match (e.g. "Postgres" = "PostgreSQL", "REST APIs" = "REST API design").
- If the JD does not state a minimum experience or education, give full points for that part.
- matched_skills and missing_skills must refer to the JD's required skills only.
- summary: 2-3 sentences covering the candidate's main strengths and gaps, and whether you would shortlist them.

Return ONLY a JSON object that follows this schema:
{schema}
"""

    user_prompt = f"""JOB DESCRIPTION:
{jd.model_dump_json(indent=2)}

CANDIDATE RESUME:
{resume.model_dump_json(indent=2)}
"""
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
