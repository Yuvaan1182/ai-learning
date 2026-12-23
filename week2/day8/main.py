import os

from dotenv import load_dotenv
from groq import Groq
import time


load_dotenv()
my_groq_api_key = os.getenv("DEV_GROK_API_KEY")

if not my_groq_api_key:
    raise ValueError("my_groq_api_key NOT FOUND")

client = Groq(api_key=my_groq_api_key)
model = "openai/gpt-oss-120b"

JD = """
Software Development Engineer I
Hyderabad, TS, IND
Full time
Posted Oct 15, 2026
ID: 10580008
Description
Are you a software engineer who is excited about writing clean, well-tested code that ships to production and impacts millions of customers? At Amazon, you will have the opportunity to build software that operates at massive scale while growing your technical skills alongside talented engineers. As a Software Development Engineer, you will contribute to the full lifecycle of software—from design and development through testing, deployment, and operations. You will tackle well-defined problems, learn new technologies and design patterns, and collaborate with your team to deliver solutions that create real value for customers. If you are a self-starter who thrives on learning and wants to make a meaningful impact early in your career, this is the role for you.

Key job responsibilities
- Design, develop, test, deploy, and maintain software components that are high-quality, well-tested, and production-ready, collaborating with your team across the full software development lifecycle.
- Write logical, well-organized code using optimal data structures and algorithms, making thoughtful trade-offs between factors such as maintainability, efficiency, and complexity.
- Participate in code reviews and operational support, helping identify root causes of issues and advocating for improvements to software quality and reliability.
- Leverage generative artificial intelligence tools where appropriate to augment productivity, evaluating and refining outputs to ensure they meet quality standards and responsible practices.
- Collaborate with team members to refactor and improve existing software, contributing to a codebase that is easy for others to understand, extend, and maintain.

A day in the life
You will start your day reviewing code changes from teammates and providing feedback during code reviews. From there, you might pick up a well-scoped feature, break it into components, and begin writing and testing your implementation. You will join standups and design discussions where you can ask questions, share progress, and learn from more experienced engineers. When operational issues arise, you will help troubleshoot and resolve them, building your understanding of the systems your team owns.

About the team
Our team is focused on building reliable, scalable software that directly improves the customer experience at Amazon. We value collaboration, continuous learning, and writing code we are proud of. You will work alongside engineers who are invested in helping you grow, whether through mentorship, pair programming, or constructive code reviews. We are excited about what lies ahead and are looking for curious, thoughtful engineers who want to grow with us.
Basic qualifications
1+ years of non-internship professional software development experience
Experience programming with at least one software programming language
Preferred qualifications
Bachelor's degree in computer science or equivalent
Our inclusive culture empowers Amazonians to deliver the best results for our customers. If you have a disability and need a workplace accommodation or adjustment during the application and hiring process, including support for the interview or onboarding process, please visit https://amazon.jobs/content/en/how-we-hire/accommodations(opens in a new tab) for more information. If the country/region you’re applying in isn’t listed, please contact your Recruiting Partner.
"""

RESUME = """
# YUVAAN SINGH
**Backend Software Engineer | Node.js | TypeScript | Distributed Systems**

Noida, India | +91-XXXXXXXXXX | your.email@example.com  
GitHub: github.com/Yuvaan1182 | LinkedIn: linkedin.com/in/your-profile

## PROFESSIONAL SUMMARY

Backend Software Engineer with 2+ years of experience building scalable backend services, event-driven systems, and production APIs. Experienced in Node.js, TypeScript, Go, Kafka, Redis, MongoDB, and AWS. Worked on distributed data pipelines processing 500K+ records daily, image validation systems, payment and logistics workflows, and production debugging.

## TECHNICAL SKILLS

- **Languages:** JavaScript, TypeScript, Go, PHP, Python
- **Backend:** Node.js, Express.js, REST APIs, Microservices
- **Databases:** MongoDB, MySQL, PostgreSQL, Redis
- **Messaging:** Apache Kafka, RabbitMQ, AWS SQS
- **Cloud & DevOps:** AWS, Docker, Kubernetes, Jenkins, CI/CD
- **Engineering:** Distributed Systems, Event-Driven Architecture, API Design, Debugging, System Design

## PROFESSIONAL EXPERIENCE

### GoKwik (Contract via Asset Solutions)
**Backend Engineer | December 2025 – May 2026**

- Independently developed and maintained backend APIs for payment, logistics, and returns/exchanges workflows using Node.js and TypeScript.
- Worked with MongoDB and Redis to support backend data management and application workflows.
- Integrated asynchronous processing using AWS SQS and contributed to reliable service-to-service communication.
- Handled production debugging, incident resolution, and security fixes across backend services.
- Worked with Kubernetes, Jenkins, and CI/CD pipelines to support frequent deployments and production releases.
- Participated in code reviews and collaborated on backend implementation and API improvements.

### IndiaMART
**Full Stack Developer | February 2023 – October 2024**

- Developed Kafka-based data processing pipelines using Go and PHP, handling 500K+ records daily for supplier-customer data synchronization.
- Improved data synchronization performance by 15–35% through backend pipeline optimizations.
- Built geo-based supplier-customer matching capabilities, improving matching precision by 15%, lead allocation by 25%, and reducing mismatches by 20%.
- Developed an image validation pipeline integrating temporary S3 storage, Go-based ML APIs, and Kafka consumers to filter irrelevant images before permanent storage, reducing irrelevant image entries by approximately 90%.
- Built React-based internal dashboards with PHP backend services for image moderation and approval workflows, improving approval time by 10% and application responsiveness by 30%.
- Worked with MySQL, RabbitMQ, Kafka, React, and REST APIs across internal business systems.

## PROJECTS

### RouteScribe | Open-Source npm Package
**Node.js, TypeScript, Express.js, OpenAPI**

- Built an Express.js runtime OpenAPI generator that captures application routes and generates OpenAPI 3.1 specifications.
- Supports JSON and YAML specification generation.
- Designed the package for integration into existing Express applications with minimal configuration.

GitHub: github.com/Yuvaan1182/routescribe

### Authentication Microservice
**Node.js, TypeScript, PostgreSQL, Redis, Prisma**

- Building a modular authentication service with JWT access tokens, refresh-token rotation, and session management.
- Implemented authentication foundations with Argon2 password hashing, Zod validation, and role-based access control.
- Designed support for MFA/TOTP, device metadata, and Redis-backed background processing.

## EDUCATION

**Atal Bihari Vajpayee Indian Institute of Information Technology and Management, Gwalior**

Bachelor of Technology (B.Tech) in Computer Science and Engineering | 2023
"""


def ask_llm(system_prompt, user_prompt):
    system_message = {"role": "system", "content": system_prompt}
    user_message = {"role": "user", "content": user_prompt}

    messages = [system_message, user_message]
    response = client.chat.completions.create(model=model, messages=messages)

    answer = response.choices[0].message.content
    return answer


def step1_resume_extract():
    # extract skills from resume
    sys_prompt = """
    You are a professional HR assistant, extract the skills from the candidate resume provided.
    Only return the skills no other information. Do not invent any skillsby yourself.

    Output format:
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information.

    """

    usr_prompt = f"""
    Extract the skills from this resume
    {RESUME}
    """

    return ask_llm(sys_prompt, usr_prompt)


def step2_jd_extract():
    # extract skills from resume
    sys_prompt = """
    You are a professional HR assistant, extract the skills from the job discription provided.
    Only return the skills no other information. Do not invent any skillsby yourself.

    Output format:
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information.

    """

    usr_prompt = f"""
    Extract the skills from this JD
    {JD}
    """

    return ask_llm(sys_prompt, usr_prompt)


def step3_match(candidate, jd):
    sys_prompt = """
    You are a professional HR assistant, compare the skills of candidate and skills required from the JD and produce
    a final score between 1 and 100, also produce short verdict whether the candidate is a good fit for the role.
    """

    usr_prompt = f"""
    Compare and match the skills
    JD:
    {JD}
    Candidate:
    {candidate}
    """

    return ask_llm(sys_prompt, usr_prompt)


candidate = step1_resume_extract()
time.sleep(2)
print("candidate", candidate)
jd = step2_jd_extract()
print("JD", jd)
time.sleep(2)
score = step3_match(candidate, jd)
print(score)
