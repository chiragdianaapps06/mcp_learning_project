""" Model Schema for Query Results """
from pydantic import BaseModel

class QueryRequest(BaseModel):
    question: str