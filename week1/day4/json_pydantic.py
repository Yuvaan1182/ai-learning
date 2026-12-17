
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_groq_api_key = os.getenv("DEV_GROK_API_KEY")

if not my_groq_api_key:
    raise ValueError("my_groq_api_key NOT FOUND")

client = Groq(api_key=my_groq_api_key)

model = "openai/gpt-oss-120b"

# prompt1 = "Hi!"
# # prompt2 = "Explain time travel in detail"
# prompt2 = "Explain time travel in detail but under 100 words"
# prompt3 = "Write a 1000 word essay on Machine Learning"

# prompts = [prompt1, prompt2, prompt3]
role = "user"
complaint = """Subject: Formal Complaint Regarding iPhone Malfunction and Request for Immediate Support

Dear Apple Customer Support Team,

My name is Rahul Sharma, and I am writing to report an issue with my iPhone 14 Pro, which has suddenly stopped functioning properly.

Here are my details:

- Full Name: Rahul Sharma
- Email: rahul.sharma.test@example.com
- Phone Number: +91 98765 43210
- Address: 24, Green Park, New Delhi, Delhi, 110016
- Device: iPhone 14 Pro
- Serial Number: F2LTEST12345
- Purchase Date: 15 March 2024
- Purchase Location: Apple Store, New Delhi

Description of the Issue:

My iPhone suddenly stopped working while I was using it. The screen has become unresponsive, and the device is not starting even after attempting to restart it. I have also tried charging the phone using the original charger, but the issue persists.

This problem has caused significant inconvenience because I rely on my phone for personal communication, work, and important daily activities.

I request that your technical support team investigate this issue and provide an appropriate resolution, preferably a repair or replacement if necessary.

Please let me know the next steps, the nearest authorized service center, and whether my device is eligible for warranty coverage.

I would appreciate an early response and a resolution to this matter.

Thank you for your assistance.

Regards,
Rahul Sharma
Phone: +91 98765 43210
Email: rahul.sharma.test@example.com
"""

prompt = f""" This is a customer ticket. Please extract the personal information from this. {complaint}"""


# structure respnose output
from pydantic import BaseModel
class Ticket(BaseModel):
    name: str
    email: str
    issue: str

schema = Ticket.model_json_schema() 
response_format = {
    "type": "json_object"
}
system_prompt = f""" Extract the information from the ticket strictly based on this schema. {schema} and give a json output."""
system_message = {
"role":"system",
"content": system_prompt
}
message = {
    "role": role,
    "content": prompt
}
messages = [system_message,message]
response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format=response_format
)

result = response.choices[0].message.content
print(result)

# how to read the response 
import json
raw_json = result
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)

print("Reading json response:")
print(ticket.name)
print(ticket.email)
print(ticket.issue)


# python ./json_pydantic.py         
# **Extracted Personal Information**

# | Category                | Details |
# |-------------------------|----------------------------------------------------|
# | **Full Name**           | Rahul Sharma |
# | **Email Address**       | rahul.sharma.test@example.com |
# | **Phone Number**        | +91 98765 43210 |
# | **Mailing Address**     | 24, Green Park, New Delhi, Delhi, 110016, India |
# | **Device Model**        | iPhone 14 Pro |
# | **Serial Number**       | F2LTEST12345 |
# | **Purchase Date**       | 15 March 2024 |
# | **Purchase Location**   | Apple Store, New Delhi |
# | **Additional Contact Info (repeated)** | Phone: +91 98765 43210    Email: rahul.sharma.test@example.com |



#  python ./json_pydantic.py
# **Extracted Personal Information**

# ```json
# {
#   "full_name": "Rahul Sharma",
#   "email": "rahul.sharma.test@example.com",
#   "phone_number": "+91 98765 43210",
#   "address": "24, Green Park, New Delhi, Delhi, 110016",
#   "device": "iPhone 14 Pro",
#   "serial_number": "F2LTEST12345",
#   "purchase_date": "15 March 2024",
#   "purchase_location": "Apple Store, New Delhi"
# }
# ```



# {
#     "name":"Rahul Sharma",
#     "email":"rahul.sharma.test@example.com",
#     "issue":"My iPhone suddenly stopped working while I was using it. The screen has become unresponsive, and the device is not starting even after attempting to restart it. I have also tried charging the phone using the original charger, but the issue persists."
# }
