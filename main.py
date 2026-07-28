import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=api_key,
    temperature=0.3
)

prompt = PromptTemplate(
    input_variables=["topic"],
    template="""
    Explain the following topic in simple words and it should be short:

    Topic: {topic}
   """
)

chain1 = prompt | llm
response1 = chain1.invoke({"topic": "Artificial Intelligence"})
print("\nExplanation")
print(response1.content)

summary_of_topic = PromptTemplate(
    input_variables=["topic_details"],
    template="""
    Provide the summary of the following paragraph in simple words:

    Topic: {topic_details}
   """
)

chain2 = summary_of_topic | llm
print("\nSummary")
print(chain2.invoke({"topic_details": response1.content}).content)

"""
chain = prompt | llm
print(chain.invoke({"topic": "Artificial Intelligence"}).content)

prompt = PromptTemplate(
    input_variables=["topic"],
    template=
    Explain the following topic in simple words and it should be short:

    Topic: {topic}
   
)


formatted_prompt = prompt.format(topic="Artificial Intelligence")

response = llm.invoke(formatted_prompt)

print(response.content)
"""


