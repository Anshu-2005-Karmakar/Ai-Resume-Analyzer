import os

from dotenv import load_dotenv
from groq import Groq


load_dotenv()


class CareerLLM:

    def __init__(self):

        api_key = os.getenv(
            "GROQ_API_KEY"
        )

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is not set."
            )

        self.client = Groq(
            api_key=api_key
        )

        self.model = (
             "openai/gpt-oss-120b"
        )

    def generate(
        self,
        prompt: str
    ) -> str:

        response = (
            self.client.chat.completions.create(

                model=self.model,

                messages=[
                    {
                        "role": "system",
                        "content": """
These is  an AI career advisor.

Here to analyze a student's
skills against real-world job-market
requirements.

Giving practical, realistic and
structured career advice.

Do not invent job requirements
when relevant retrieved information
is provided.
"""
                    },

                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0.2
            )
        )

        return response.choices[
            0
        ].message.content