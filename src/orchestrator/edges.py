from src.orchestrator.state import AgentState

def route_after_extraction(state: AgentState) -> str:
    """Decides whether to validate data or trigger LLM repair track."""
    if state.get("errors") and not state.get("raw_filing_data"):
        # Total failure to pull structured data -> fallback to alternative tools/LLMs
        return "fallback_parse"
    return "validate_metrics"

def route_after_validation(state: AgentState) -> str:
    """Verifies if the data met Pydantic validation requirements."""
    if state.get("validated_financials"):
        return "save_to_db"
    
    if state.get("revision_count", 0) >= 2:
        return "quarantine_record"
        
    return "human_in_the_loop_or_retry"