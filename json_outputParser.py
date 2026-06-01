from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser , JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

# LLM
llm = ChatOpenAI(model="gpt-3.5-turbo")

# Prompt
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a question paper generator. return data in JSON format"),
        ("user","Generate a {difficulty_level} level {question_type} question paper on {topic} with {num_question} questions.")
    ]
)

# Output Parser
parser = JsonOutputParser()

# Chain
chain = prompt | llm | parser

# Response
response = chain.invoke({
    "topic": "science",
    "question_type": "mcqs",
    "difficulty_level": "medium",
    "num_question": 10
})

print(response)