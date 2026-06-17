from pydantic import BaseModel


class QueryRequest(BaseModel):
    query: str


class Source(BaseModel):
    content: str
    score: float


class QueryResponse(BaseModel):
    answer: str
    sources: list[Source]