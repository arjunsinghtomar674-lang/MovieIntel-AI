from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List,Optional
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

class Movie(BaseModel):
    title:str
    release_year : Optional[int]
    genre:List[str]
    director:Optional[str]
    cast:List[str]
    rating: Optional[float]
    summary:str


parser = PydanticOutputParser(pydantic_object = Movie)

prompt = ChatPromptTemplate.from_messages([
    ("system","""
Extract Movie Information from the paragraph
       {format_instruction}
"""),
("human","{paragraph}")
])

para = input("Enter the paragraph of the movie : ")

final_prompt = prompt.invoke(
    {"paragraph":para,
     'format_instruction':parser.get_format_instructions()
    }
)


response = model.invoke(final_prompt)
movie_data = parser.parse(response.content)
print(movie_data.model_dump_json(indent=4))