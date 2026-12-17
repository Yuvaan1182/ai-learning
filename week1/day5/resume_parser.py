import time
import os
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field
from pathlib import Path

load_dotenv()

my_groq_api_key = os.getenv("DEV_GROK_API_KEY")

if not my_groq_api_key:
    raise ValueError("my_groq_api_key NOT FOUND")

client = Groq(api_key=my_groq_api_key)
model = "openai/gpt-oss-120b"

job_description = """ 
Software Development Engineer
Job ID: 10608286 | Amazon.com Services LLC

Almost There, Let’s Close The Final Gap
5 out of 8 keywords matched, three more to boost your resume.

Improve My Match
70
Fair Match
Description
Design and build scalable software systems that enable millions of advertisers to create more effective ad campaigns with intelligent recommendations — leveraging GenAI and agentic AI to accelerate development and solve complex technical challenges at Amazon's global scale. Your work will improve both the advertiser experience and the shopping experience for hundreds of millions of customers.

Our team invents, defines, and delivers advertising products that drive brand discovery and sales, generating billions in revenue and driving long-term growth for Amazon Store businesses. We deliver billions of ad impressions and millions of clicks daily, breaking fresh ground through innovative engineering. We are on a mission to make Amazon the best-in-class destination for shoppers to discover, engage, and purchase relevant products from brands that matter to them. You'll use GenAI-powered development tools to enhance code quality and ship faster in a highly motivated, fast-paced, and collaborative team with an entrepreneurial spirit and commitment to engineering excellence.

Key job responsibilities
- Design and build robust, scalable software systems that enhance product experiences, collaborating closely with product managers, designers, and engineers
- Own the complete lifecycle of software features — system design, implementation, testing, monitoring, and maintenance of production services at scale
- Develop scalable, automated solutions for complex technical challenges including distributed systems, APIs, data pipelines, and user-facing applications
- Design and execute experiments to evaluate software solutions, ensuring data-driven optimization and measurable impact on product metrics
- Contribute directly to critical system components, writing high-quality code that ensures engineering excellence in performance, reliability, and maintainability
- Translate complex business requirements into scalable technical solutions that align with product objectives and user needs
- Participate in code reviews, share knowledge with team members, and contribute to engineering standards that promote code quality and team effectiveness

About the team
The Sponsored Products and Brands team at Amazon Ads is re-imagining the advertising landscape through novel GenAI technologies, revolutionizing how millions of customers discover products and engage with brands across Amazon.com and beyond. We are at the forefront of re-inventing advertising experiences, bridging human creativity with artificial intelligence to transform every aspect of the advertising lifecycle from ad creation and optimization to performance analysis and customer insights. We are a passionate group of innovators dedicated to developing responsible and intelligent AI technologies that balance the needs of advertisers, enhance the shopping experience, and strengthen the marketplace ecosystem. If you're energized by solving complex challenges and pushing the boundaries of what's possible with AI, join us in shaping the future of advertising.

Basic Qualifications
- 3+ years of non-internship professional software development experience
- 2+ years of non-internship design or architecture (design patterns, reliability and scaling) of new and existing systems experience
- 1+ years of Object Oriented Design experience
- Experience programming with at least one software programming language

Preferred Qualifications
- 3+ years of full software development life cycle, including coding standards, code reviews, source control management, build processes, testing, and operations experience
- Bachelor's degree in computer science or equivalent
- Experience working with GenAI-powered development tools and agentic AI assistants (e.g., code generation, AI-assisted debugging, automated testing, and documentation tools) to enhance software development productivity and code quality

Amazon is an equal opportunity employer and does not discriminate on the basis of protected veteran status, disability, or other legally protected status.

Our inclusive culture empowers Amazonians to deliver the best results for our customers. If you have a disability and need a workplace accommodation or adjustment during the application and hiring process, including support for the interview or onboarding process, please visit https://amazon.jobs/content/en/how-we-hire/accommodations for more information. If the country/region you’re applying in isn’t listed, please contact your Recruiting Partner.


The base salary range for this position is listed below. Your Amazon package will include sign-on payments and restricted stock units (RSUs). Final compensation will be determined based on factors including experience, qualifications, and location. Amazon also offers comprehensive benefits including health insurance (medical, dental, vision, prescription, Basic Life & AD&D insurance and option for Supplemental life plans, EAP, Mental Health Support, Medical Advice Line, Flexible Spending Accounts, Adoption and Surrogacy Reimbursement coverage), 401(k) matching, paid time off, and parental leave. Learn more about our benefits at https://amazon.jobs/en/benefits.



USA, WA, SEATTLE - 143,700.00 - 194,400.00 USD annually
"""

class JobD(BaseModel):
    role: str
    required_skills:  list[str]
    preferred_skills:  list[str]
    min_experience:  float | None
    education_requirements:  list[str]
    responsibilities:  list[str]

jobd = JobD.model_json_schema()

system_prompt = f"""
You are an expert HR assistant.

Your job is to analyze job description and extract
structured information from it.

Return ONLY Valid JSON, matching this schema
{jobd}.

IMPORTANT:
Do not return schema itself.
Do not return fields like "properties", "type", or "title".
Fill the schema with actual information extracted from the job description.

If minimum experience is not mentioned, return null.
If information for a list is missing, return an empty list.
Do not invent information.
"""

user_prompt = f""" 
Analyze the following job description
{job_description}
"""

message_system = {
    "role": "system",
    "content": system_prompt
}

message_user = {
    "role":  "user",
    "content": user_prompt
}

response_format = {
    "type": "json_object"
}

messages = [message_system, message_user]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format=response_format
)

answer = response.choices[0].message.content

raw_json = answer


import json
job_data = json.loads(raw_json)
job = JobD(**job_data)

print(job.min_experience)
print(job.education_requirements)



class MatchResult(BaseModel):
    score: float
    details: dict

class Experience(BaseModel):
    company: str | None = None
    role: str | None = None
    description: str | None = None
    duration: float | None = None
    skills_used: list[str] = []


class Resume(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    total_experience: float | None = None

    skills: list[str] = Field(default_factory=list)
    experiences: list[Experience] = Field(default_factory=list)
    education: list[str] = Field(default_factory=list)
    projects: list[str] = Field(default_factory=list)
    certifications: list[str] = Field(default_factory=list)

resume_schema = Resume.model_json_schema()

def final_score(job, resume):
    match_schema = MatchResult.model_json_schema()
    prompt = f"""
    You are an HR recruiter.

    Compare the condidate's resume with the job description.

    JOB Description:
    {job.model_dump_json(indent=2)}

    Candidate Resume:
    {resume.model_dump_json(indent=2)}

    Return JSON matching this schema:
    
    {match_schema}

    Give me:

    1. Candidate Name
    2. Matching skills
    3. Missing important skills
    4. Overall match percentage from 0 to 100
    5. Wether experience requirement is met
    6. A short final verdict

    Keep the response concise and easy to read.
    """

    message = {
        "role": "user",
        "content": prompt
    }

    messages = [message]
    response_format = {
        "type": "json_object"
        }
    response = client.chat.completions.create(
                        model=model,
                        messages=messages,
                        response_format=response_format
                    )
    data = json.loads(response.choices[0].message.content)
    return MatchResult(**data)

def parse_resume(resume_text):
    system_prompt = f""" 
    You are an expert resume parser.

    Extract information from the resume based on its meaning,
    not only based on exact section headings.

    Different resume may use different headings.
    for ex:
    - Experience
    - Professional Experience
    - Work History
    - Employment
    - Internaships

    These may all contain relevant experience.

    Skills may also appear in the skills section, work experience,
    internship or projects.

    Return only valid JSON matching this schema:
    
    {resume_schema}

    IMPORTANT RULES:
    
    1. Do not invent information.
    2. If a value is not available, return null.
    3. If a list has no information, return an empty list.
    4. Include internships inside experiences.
    5. Extract skills mentioned across the entire resume
    """

    user_prompt = f"""
    Parse the following resume:
    
    {resume_text}
    """

    message_system = {
        "role": "system",
        "content": system_prompt
    }
    message_user = {
        "role": "user",
        "content": user_prompt
    }

    messages = [message_system, message_user]
    response_format = {
        "type":  "json_object"
    }

    response = client.chat.completions.create(
                        model=model,
                        messages=messages,
                        response_format=response_format
                    )
    raw_output = response.choices[0].message.content
    data = json.loads(raw_output)
    resume = Resume(**data)

    return resume

from docx import Document
from pypdf import PdfReader

def read_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"
    
    return text
    
    
def read_docx(file_path):
    document = Document(file_path)
    text = ""

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text += paragraph.text + "\n"
    
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    text += cell.text + "\n"

    return text


def read_resume(file_path):
    if file_path.suffix.lower() == ".pdf":
        return read_pdf(file_path)
    if file_path.suffix.lower().lower() == ".docx":
        return read_docx(file_path)
    
    return None

resume_folder = Path("resumes")
all_results = []

for file_path in resume_folder.iterdir():
    if file_path.suffix.lower() not in [".pdf", ".docx"]:
        continue
        
    print("\n Processing:", file_path.name)
    resume_text = read_resume(file_path)
    parsed_resume = parse_resume(resume_text)

    time.sleep(5)
    result = final_score(job, parsed_resume)
    time.sleep(5)
    print("Score: ", result.score)
    all_results.append({
        "name": parsed_resume.name,
        "score": result.score,
        "details": result.details
    })

all_results.sort(
    key=lambda candidate: candidate["score"],
    reverse=True
)

top_2 = all_results[:2]
worst_2 = all_results[-2:]

print("Top 2 candidates:")

for candidate in top_2:
    print(
        candidate["name"],
        "-",
        candidate["score"],
        "-",
        candidate["details"]
    )

print("Lowest 2 candidates")

for candidate in worst_2:
    print(
        candidate["name"],
        "-",
        candidate["score"],
        "-",
        candidate["details"]
    )
