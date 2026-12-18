import json
from reader import ReaderFactory
from prompts import build_match_messages, prepare_system_prompt
from schemas import Resume, JobDescription, MatchAnalysis, MatchResult
from settings import client, model, BASE_DIR, response_format

RESUMES_DIR = BASE_DIR / "resumes"
jd_path = BASE_DIR / "JobDesc" / "Sample_Job_Description.pdf"
SUPPORTED_EXTENSIONS = {".pdf", ".docx"}


def read_file(path) -> str:
    return ReaderFactory.get_reader(str(path)).read(str(path))


def call_llm(messages: list) -> str:
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0,
        response_format=response_format,
    )
    return response.choices[0].message.content


def extract():
    jd_text = read_file(jd_path)
    jd = JobDescription.model_validate_json(call_llm([
            {"role": "system", "content": prepare_system_prompt(json.dumps(JobDescription.model_json_schema()))},
            {"role": "user", "content": jd_text},
    ]))
    results = []

    for path in sorted(RESUMES_DIR.iterdir()):
        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        resume_text = read_file(path)

        resume = Resume.model_validate_json(call_llm([
            {"role": "system", "content": prepare_system_prompt(json.dumps(Resume.model_json_schema()))},
            {"role": "user", "content": resume_text},
        ]))

        analysis = MatchAnalysis.model_validate_json(call_llm(build_match_messages(jd, resume)))

        result = MatchResult(
            name=resume.name,
            email=resume.email,
            phone=resume.phone,
            source_file=path.name,
            **analysis.model_dump(),
        )

        results.append(result.model_dump_json(indent=2))
    return results

print(extract())    