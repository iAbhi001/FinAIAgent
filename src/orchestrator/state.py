from typing import TypedDict, List, Dict, Any, Optional

class AgentState(TypedDict):
    ticker: str
    target_year: int
    raw_filing_data: Optional[Dict[str, Any]]
    validated_financials: Optional[Dict[str, Any]]
    llm_extracted_footnotes: Optional[Dict[str, Any]]
    errors: List[str]
    routing_destination: str
    revision_count: int