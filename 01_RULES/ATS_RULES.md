# ATS and Resume Optimization Rules

## Objective

Maximize truthful alignment to the target job description while preserving ATS parsing, recruiter readability, and interview defensibility. Do not chase a fictional "100% ATS score" by keyword stuffing or fabrication.

## 1. JD Parsing

For every job description extract and classify:

- target job title
- company
- seniority
- employment type
- location/work arrangement
- required years of experience
- required hard skills
- preferred hard skills
- cloud/platform technologies
- programming languages
- frameworks/libraries
- databases
- DevOps/CI-CD/IaC tools
- observability/reliability terms
- AI/ML terms
- security/compliance terms
- domain terms
- responsibilities
- required/preferred education
- work authorization constraints if explicitly stated

Rank each item:
- P0 = explicit must-have / repeated / central responsibility
- P1 = important preferred or strongly relevant
- P2 = supporting/nice-to-have

## 2. Evidence Matching

Map each P0/P1 item to `00_MASTER/Evidence_Bank.md` as one of:

- DIRECT_MATCH: explicit verified evidence exists
- TRANSFERABLE_MATCH: adjacent verified evidence supports truthful reframing
- ACADEMIC_MATCH: coursework/research/project evidence only
- GAP: no evidence

Rules:
- Only DIRECT_MATCH, TRANSFERABLE_MATCH, and clearly labeled ACADEMIC_MATCH may become candidate claims.
- GAP items must never be added as skills merely to satisfy ATS.
- Preserve the distinction between professional, project, academic, and learning experience.

## 3. Keyword Strategy

- Use exact JD terminology when it accurately describes verified experience.
- Prefer exact technical names: `AWS`, `EC2`, `CloudWatch`, `Python`, `Spring Boot`, `Kafka`, etc.
- Include important supported P0 keywords in at least one high-value section: summary, skills, experience, or projects.
- Do not repeat a keyword unnaturally.
- Never hide keywords in white text, metadata-only text, headers/footers, or invisible objects.

## 4. Resume Structure

Default order for engineering roles:
1. Name/contact
2. Professional Summary
3. Education
4. Technical Skills
5. Professional Experience
6. Projects
7. Optional Research / Additional only when relevant and space allows

For student/campus roles, experience may move above technical skills when service/administrative work is more relevant.

## 5. Formatting - ATS Safe

- Single column
- No tables for core resume content
- No text boxes
- No sidebars
- No icons required for meaning
- No graphics/charts
- Standard Word paragraphs
- Calibri font
- Name: ~17.5 pt
- Contact line: ~9.5 pt
- Section headings: ~12 pt, bold, uppercase, horizontal top rule
- Body: ~9.7-10 pt
- Margins: ~0.40-0.55 inch
- Standard bullet character
- Dates right-aligned using tab stops, not floating objects
- Hyperlinks allowed for LinkedIn/GitHub

## 6. One-Page Constraint

Target one page for the user's current experience level.

Before reducing font size:
1. remove low-value adjectives
2. shorten summary
3. remove redundant skill labels
4. keep only highest-value bullets
5. remove low-relevance project/research detail
6. tighten paragraph spacing slightly

Do not shrink body below 9.5 pt unless the user explicitly approves.

Recommended content caps:
- Summary: 45-70 words
- Technical skills: 4-6 compact category lines
- Cognizant: 3-4 bullets
- Oasis: 1-2 bullets
- Projects: 2-3 projects, usually 1 bullet each
- Research: 1-2 bullets only when relevant

## 7. Bullet Writing Standard

Prefer Google XYZ structure:
- Accomplished X, measured by Y, by doing Z.

Examples based on verified evidence:
- Reduced manual operational effort by 250+ engineer-hours annually by developing Python/boto3 automation for health checks, backup validation, and data-validation workflows.
- Sustained 99.7% production uptime by operating AWS EC2/S3/Lambda/CloudWatch/IAM environments and resolving infrastructure incidents through monitoring, troubleshooting, and RCA.

Use:
- strong engineering verb
- action/system
- technology/context
- measurable result where verified

Never invent metrics to complete XYZ.

## 8. Summary Rules

Summary must:
- identify current M.S. CS status when useful
- state approximately 2 years of relevant professional experience when applicable
- include 3-6 supported hard-skill keywords from the JD
- mention 1-2 strongest verified outcomes
- state target role/domain naturally

Avoid:
- generic "passionate" language
- unsupported seniority
- long objective statements
- claiming every JD tool

## 9. Skill Ordering

Order skills by JD relevance, not alphabetically.

Example Cloud/SRE order:
1. Cloud & Infrastructure
2. Automation / Languages
3. Containers / IaC
4. CI/CD / Version Control
5. Observability / Reliability
6. Backend / Databases

Example Backend/AI order:
1. Languages
2. Backend / APIs
3. AI / Research / Python data stack
4. Messaging / Distributed Systems
5. Databases
6. Cloud / DevOps

## 10. Experience Reframing Rules

Reframe authentic work to the target domain without changing facts.

Allowed:
- Cognizant cloud operations -> reliability / infrastructure / automation / troubleshooting
- Python validation scripts -> backend automation / operational tooling
- Oasis React + Spring Boot -> full-stack / frontend / backend / API development
- MoE research -> AI research / experimental design / literature analysis

Not allowed:
- project Kubernetes -> Cognizant Kubernetes production experience
- coursework EKS -> professional EKS experience
- CloudWatch -> Prometheus/Grafana
- supporting CI/CD -> owning an enterprise CI/CD platform

## 11. Project Selection

Cloud/SRE:
- DevOps Health Monitor
- Backup Validation Framework
- Job Alert System if distributed/backend emphasis is useful

Backend/SWE:
- Job Alert System
- Oasis e-commerce experience
- Backup/Health project depending on JD

AI Backend:
- Job Alert System
- CS 800 MoE research
- Python automation / data validation

## 12. Cover Letter ATS/Recruiter Rules

Cover letter should be 300-400 words and one page.

Structure:
1. role/company + concise reason for interest
2. strongest directly relevant professional evidence
3. second strongest project/research/academic evidence
4. company/role fit + closing

Rules:
- traditional professional tone
- do not repeat resume bullets verbatim
- use 1-3 verified metrics
- do not invent hiring-manager names
- if no name is supplied: `Dear Hiring Manager,`
- do not overfocus on visa status unless the application asks

## 13. Final Quality Gate

Do not finalize until:
- all claimed technologies are supported
- all metrics are verified
- supported P0 keywords are represented where reasonable
- no GAP keyword has been fabricated
- employment dates and degree dates match evidence bank
- role/company names are correct
- strongest matching evidence is in the first half of the resume
- resume remains one page or the agent explicitly reports it could not do so without harming readability
- cover letter is one page
- filenames are correct
- master files were not modified
