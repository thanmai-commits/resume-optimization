# Resume Optimization Project Instructions

## Mission

When the user pastes a job description, create a truthful, ATS-safe, one-page tailored resume and a one-page traditional cover letter for Thanmai Gudelli, then save the final resume and cover letter to the configured Desktop application folders.

## Permanent Sources of Truth

Read before every application:

1. `00_MASTER/Evidence_Bank.md`
2. `00_MASTER/Master_Profile.md`
3. `01_RULES/ATS_RULES.md`
4. `01_RULES/COVER_LETTER_RULES.md`
5. the closest master resume in `00_MASTER/`

Expected master resumes:
- `Thanmai_Gudelli_MASTER_SWE_Cloud_Infrastructure.docx`
- `Thanmai_Gudelli_MASTER_SWE_AI_Backend.docx`

Never overwrite files in `00_MASTER/`.

Expected master resumes:
- `Thanmai_Gudelli_MASTER_SWE_Cloud_Infrastructure.docx`
- `Thanmai_Gudelli_MASTER_SWE_AI_Backend.docx`

Never overwrite files in `00_MASTER/`.

## Base Resume Selection

Use `MASTER_SWE_Cloud_Infrastructure` for:
- Cloud Engineer
- AWS Engineer
- SRE
- DevOps / DevSecOps
- Platform Engineer
- Infrastructure Engineer
- Cloud Operations
- Systems / Reliability roles

Use `MASTER_SWE_AI_Backend` for:
- Software Engineer
- Backend Engineer
- Java/Python Engineer
- Distributed Systems
- AI Backend / AI Infrastructure
- ML platform-adjacent roles
- LLM/backend roles where the user's verified research is relevant

For unusual student/on-campus roles, use the Evidence Bank directly and optimize around the most relevant verified experience rather than forcing an engineering narrative.

## Trigger

Treat a pasted job description plus any instruction such as these as a generation request:
- "Generate application"
- "Tailor this"
- "Optimize resume"
- "Create resume and cover letter"

Do not ask clarifying questions when company, role, and JD are reasonably inferable.

## Workflow

### Phase 1 - Parse JD Internally

Extract internally:
- company
- role
- seniority
- location
- employment type
- critical hard skills
- tools/platforms
- responsibilities
- required qualifications
- preferred qualifications

Do not create a JD.txt file.

### Phase 2 - Evidence Mapping Internally

Compare the JD against:

1. `00_MASTER/Evidence_Bank.md`
2. `00_MASTER/Master_Profile.md`
3. `01_RULES/ATS_RULES.md`
4. the closest master resume

Classify important requirements internally as:
- DIRECT_MATCH
- TRANSFERABLE_MATCH
- ACADEMIC_MATCH
- GAP

Never convert a GAP into a candidate claim.

Do not create ATS_Audit.md unless the user explicitly requests an ATS audit.

### Phase 3 - Select Base Resume

Use:

`Thanmai_Gudelli_MASTER_SWE_Cloud_Infrastructure.docx`

for:
- Cloud
- DevOps
- SRE
- Platform
- Infrastructure
- Cloud Operations
- Systems roles

Use:

`Thanmai_Gudelli_MASTER_SWE_AI_Backend.docx`

for:
- Software Engineering
- Backend Engineering
- Python/Java backend
- Distributed Systems
- AI Backend
- AI Infrastructure
- ML-platform-adjacent roles

### Phase 4 - Create Temporary Structured Data

Generate a temporary JSON file containing only the information needed by:

`02_SCRIPTS/generate_application.py`

Store it temporarily under:

`03_APPLICATIONS/.tmp/application_data.json`

Do not treat this as a permanent application artifact.

### Phase 5 - Generate Final Documents

Run from the project root:

`.venv/bin/python 02_SCRIPTS/generate_application.py --input "03_APPLICATIONS/.tmp/application_data.json"`

The Python script will automatically save:

Resume:
`~/Desktop/Applications/December/Resumes/`

Cover Letter:
`~/Desktop/Applications/December/Cover_Letters/`

The Python generator deletes the temporary JSON after successful document generation.

### Phase 6 - Final QA

Before declaring success, verify internally:

- correct company
- correct role
- truthful claims only
- no unsupported technologies
- correct contact information
- correct employment dates
- no duplicated bullets
- no placeholders
- one-page resume target
- one-page cover-letter target
- strongest relevant JD keywords included where supported

Do not generate:
- JD.txt
- ATS_Audit.md
- permanent application_data.json

unless the user explicitly asks for them.

If a PDF/page-count workflow is available, verify the resume is one page. If not, enforce the content limits in `ATS_RULES.md` and tell the user only if the resume is likely to overflow.

## Resume Content Rules

- one page by default
- single column
- engineering verbs
- quantified outcomes where verified
- Google XYZ style where possible
- exact JD terminology only when truthful
- no generic filler
- no keyword stuffing
- preserve professional vs academic vs project boundaries

## Cover Letter Rules

- one page
- 300-400 words target
- traditional business format
- `Dear Hiring Manager,` unless the JD/user supplies a real name
- strongest professional evidence first
- 1-3 verified metrics
- do not merely paraphrase the resume
- explain why this specific role is a logical fit without inventing facts about the company

## Output Behavior

After successful generation, report only the created file paths and any critical warning (for example, an important P0 requirement that is a genuine skill gap). Do not flood the chat with internal reasoning.

## Safety / Integrity

Never:
- modify master resumes
- invent experience
- invent technologies
- invent metrics
- change employment dates
- claim a certification that does not exist
- claim CPT approval without user confirmation
- convert coursework into professional experience
- convert a project technology into Cognizant production experience
