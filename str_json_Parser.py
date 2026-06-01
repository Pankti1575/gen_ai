from fastapi import FastAPI
from pydantic import BaseModel

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser   #extra Parser add   when add remove response.content only response
#from langchain_core.output_parsers import PydanticOutputParser     

from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

que = []

client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key = os.getenv('OPENAI_API_KEY')
)

class QuestionPaperBody(BaseModel):
    topic: str
    total_marks: int
    questiontype: str
    marksper_question: int

class Question(BaseModel):
    Ques : str
    Option : list[str]
    answer : str

class QuestionPaper(BaseModel):
    topic : str
    passing_marks : int
    questions : list[Question]

#parser = PydanticOutputParser(pydantic_object=QuestionPaper)

@app.post("/questionpaperGenerator/")
def add_questionpaper(data: QuestionPaperBody):

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a question paper generator.give output in {format} format"),#json string =format
        ("user", "Generate a question paper with {questiontype} questions on {topic} for {total_marks} marks where each question has {marksper_question} marks")
    ])
    #parser = StrOutputParser()
    #parser = JsonOutputParser()    # for the parse 


    chain = prompt | client | parser

    response = chain.invoke({
        "topic": data.topic,
        "total_marks": data.total_marks,
        "questiontype": data.questiontype,
        "marksper_question": data.marksper_question,
        "format" : parser.get_format_instructions()
    })

    print("\n================= Question Paper =================\n")
    print(response)

    return {
        "topic": data.topic,
        "questiontype": data.questiontype,
        "questionpaper": response  
    }