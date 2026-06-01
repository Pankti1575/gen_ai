from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

app = FastAPI()
llm=ChatOpenAI(model = "gpt-3.5-turbo")

class Question(BaseModel):
    question : str
    option : list[str]
    ans : str

class QuestionPaper(BaseModel):
    topic : str
    marks : int
    questions : list[Question]

class PaperInput(BaseModel):
    topic: str
    marks: int
    difficulty : str

prompt = ChatPromptTemplate.from_messages([
    ("system","you are a question paper generator"),
    ("user","generate a paper {topic} which marks is {marks} and difficulty level is {difficulty} {format_instructions}")
])

parser = PydanticOutputParser(pydantic_object=QuestionPaper)

chain = prompt| llm | parser

@app.post("/add_paper/")
def add_paper(student : PaperInput):
    response = chain.invoke({
    "topic" : student.topic,
    "marks": student.marks,
    "difficulty" : student.difficulty,
    "num_of_question" : 5,
    "format_instructions" : parser.get_format_instructions()
    
})
    return response


    

