from typing import List
from pydantic import BaseModel, Field


class Sentiment(BaseModel):

    positive: List[str]
    negative: List[str]
    neutral: List[str]

    overall: str = Field(
        description="Positive, Negative, Neutral or Mixed"
    )

    confidence: float = Field(
        ge=0,
        le=1
    )


class RegionAnalysis(BaseModel):

    region: str

    agriculture: List[str]

    business_opportunities: List[str]

    cultural_activities: List[str]

    sentiment: Sentiment

    data_sources: List[str]


class StateAnalysis(BaseModel):

    state: str

    festival: str

    business_regions: List[RegionAnalysis]


class FinalReport(BaseModel):

    project: str

    analysis_period: str

    states: List[StateAnalysis]