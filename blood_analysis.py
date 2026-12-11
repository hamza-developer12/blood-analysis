
import os
import base64

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_openrouter import ChatOpenRouter
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


# Initialize LLMs
vision_llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    api_key=os.getenv("GROQ_API_KEY")
)

diet_llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY")
)


# Stage 1: Extract Blood Values
def extract_blood_values(image_bytes, mime_type):

    image_b64 = base64.b64encode(image_bytes).decode("utf-8")

    extraction_prompt = """
Extract all blood test results from this image.

For each test provide:
- Test name
- Result value and unit
- Reference range
- Status: HIGH, LOW, NORMAL or UNKNOWN

Use only reference ranges printed in the report.
Do not guess unreadable values.
Keep output concise.
If the image is unrelated just please upload right image
"""

    message = HumanMessage(
        content=[
            {
                "type": "text",
                "text": extraction_prompt
            },
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:{mime_type};base64,{image_b64}"
                }
            }
        ]
    )

    response = vision_llm.invoke([message])

    return response.content


# Stage 2: Generate Diet Plan
def generate_diet_plan(blood_values):

    diet_prompt = f"""
    You are a general nutrition information assistant.

    Based on the blood work analysis below, provide:

    1. A short health summary in 4-5 lines
       explaining the results in simple language.

    2. A general, balanced and practical diet plan
       having only two sections:

       ### Foods to Avoid
       ### Foods to Eat More Of

    Instructions:
    - Keep the diet globally applicable.
    - Do not restrict it to Indian or Pakistani cuisine.
    - Include commonly available foods.
    - Do not prescribe medical treatment.
    - Do not assume a diagnosis from blood results alone.
    - Do not invent missing information.
    - Recommend professional medical review where appropriate.

    Blood Work Analysis:
    {blood_values}
    """

    response = diet_llm.invoke(diet_prompt)

    parser = StrOutputParser()

    return parser.invoke(response)
