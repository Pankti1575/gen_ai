from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

llm = ChatOpenAI(model="gpt-3.5-turbo")

class Question(BaseModel):
    question : str
    option : list[str]
    answer : str

class QuestionPaper(BaseModel):
    topic : str
    passing_score : int
    questions : list[Question]

prompt = ChatPromptTemplate.from_messages(
    [
    ("system", "you are question paper generator"),
    ("user","Generate a {difficulty_level} level {question_type} question paper on {topic} with {num_question} questions.")
]
)

parser = PydanticOutputParser(pydantic_object=QuestionPaper)

chain = prompt | llm | parser

# Invoke
response = chain.invoke({
    "topic": "Science",
    "question_type": "MCQs",
    "difficulty_level": "Medium",
    "num_question": 5,
    "format_instructions": parser.get_format_instructions()
})

# Output
print(response)







