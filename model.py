import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
#Use to create flexible templated prompts for chat models
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from langfuse.langchain import CallbackHandler

from parser import BlogOutline
from prompt import SYSTEM_MESSAGE, USER_MESSAGE

load_dotenv()

# Langfuse callback
langfuse_handler = CallbackHandler()

# Groq Model
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

# Output parser
parser = PydanticOutputParser(
    pydantic_object=BlogOutline
)

# Prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_MESSAGE),
        ("human", USER_MESSAGE)
    ]
)
# Creates a pipeline to generate and parse AI responses
chain = prompt | llm | parser


def generate_blog(topic, audience):

    if not audience:
        audience = "General Audience"

    response = chain.invoke(
        {
            "topic": topic,
            "audience": audience,
            "format_instructions": parser.get_format_instructions()
        },
        config={
            "callbacks": [langfuse_handler]
        }
    )

    return response