from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

# LLM Model
llm = ChatOpenAI(model="gpt-3.5-turbo")

# Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a question paper generator."),
        ("user",
         "Generate a {difficulty_level} level {question_type} question paper "
         "on {topic} with {num_question} questions.")
    ]
)

# Create Chain
chain = prompt | llm

# Invoke Chain
response = chain.invoke({
    "topic": "science",
    "question_type": "mcqs",
    "difficulty_level": "medium",
    "num_question": 10
})

# Normal Output
print(response.content)