from fastapi import FastAPI
from pydantic import BaseModel

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)


class ProjectMain(BaseModel):
    name: str
    technologies: str


class ProjectPage(BaseModel):
    page_name: str
    users: list[str]
    description: str
    workflow: str
    features: list[str]
    api_used: list[str]
    database_tables: list[str]


class ProjectPaper(BaseModel):
    project_name: str
    technologies_used: list[str]
    total_pages: int
    authentication_required: bool
    user_roles: list[str]
    modules: list[str]
    pages: list[ProjectPage]
    summary: str


parser = PydanticOutputParser(pydantic_object=ProjectPaper)


@app.post("/ProjectDocumentGenerator/")
def add_project(data: ProjectMain):

    prompt = ChatPromptTemplate.from_messages([
      
       ("system","You are a project documentation generator. Return valid JSON. {format}"),
       ("user","Generate complete documentation for project {name} using {technologies} including pages, users, workflow, features, APIs, database tables, modules, authentication and summary.")
])
    chain = prompt | client | parser

    response = chain.invoke({
        "name": data.name,
        "technologies": data.technologies,
        "format": parser.get_format_instructions()
    })

    print("\n================= Project Document =================\n")
    print(response)

    return {
        "project_document": response
    }