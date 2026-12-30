mkdir -p week2/day9
cd week2/day9

uv init --no-workspace --vcs none --python 3.11
uv sync

uv add groq python-dotenv
uv add --dev pytest ruff

code .


01. personal-profile.md
Required

Basic information about you.
- Full name
- Education
- Location
- Professional summary
- Years of experience
- Current career status
- Career objectives

02. professional-experience.md
Required

Your employment history, organized company by company.

For every role:
- Company and duration
- Job title
- Responsibilities
- Technologies used
- Problems solved
- Measurable achievements
- Individual contribution

03. projects.md
Required

Detailed information about your projects.

For every project:
- Project description
- Problem statement
- Architecture
- Tech stack
- Key features
- Design decisions
- Challenges
- Testing status
- Deployment status
- GitHub/npm links

04. technical-skills.md
Required

Categorized technical abilities.
- Programming languages
- Backend frameworks
- Databases
- Cloud and DevOps
- Tools
- System design
- Areas of strength
- Areas currently learning

05. interview-answers.md
Highly recommended

Answers to common HR and engineering questions.
- Tell me about yourself.
- Why did you leave your previous company?
- Explain your career gaps.
- What are your strengths?
- What are your weaknesses?
- Why should we hire you?
- What are your career goals?

06. knowledge-boundaries.md
Critical

Explicitly define what the assistant is and isn't allowed to claim.
- Technologies you have production experience with.
- Technologies you have only studied.
- Projects that are incomplete.
- Unverified achievements.
- Questions it must decline to answer.
- Information that should never be disclosed.