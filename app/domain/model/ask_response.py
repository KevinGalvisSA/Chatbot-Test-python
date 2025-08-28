from pydantic import BaseModel, Field
from typing import Optional

class askResponse(BaseModel):
    """JSON Response for the result of the question"""

    response: str = Field(..., description="The answer from the question")
    confidence: Optional[float] = Field(None, description="Confidence level of the response")
