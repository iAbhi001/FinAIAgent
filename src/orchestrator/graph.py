from langgraph.graph import StateGraph, START, END
from src.orchestrator.state import AgentState
from src.orchestrator.edges import route_after_extraction, route_after_validation
from src.workers.sec_edgar import extract_sec_data_node
from src.pipeline.validator import validate_financials_node

# Initialize StateGraph with our structured TypedDict
workflow = StateGraph(AgentState)

# Register Workhorse Nodes
workflow.add_node("extract_sec", extract_sec_data_node)
workflow.add_node("validate_metrics", validate_financials_node)

# Fallback/Terminal Nodes placeholders for advanced loops
def fallback_parse_node(state: AgentState):
    state["errors"].append("Triggered LLM alternative extraction track.")
    return {"errors": state["errors"], "revision_count": state.get("revision_count", 0) + 1}

def save_to_db_node(state: AgentState):
    print(f"💾 Saving clean validated record to Database for {state['ticker']}")
    return state

workflow.add_node("fallback_parse", fallback_parse_node)
workflow.add_node("save_to_db", save_to_db_node)

# Set Entrypoint
workflow.add_edge(START, "extract_sec")

# Wire Conditional Transitions
workflow.add_conditional_edges(
    "extract_sec",
    route_after_extraction,
    {
        "validate_metrics": "validate_metrics",
        "fallback_parse": "fallback_parse"
    }
)

workflow.add_conditional_edges(
    "validate_metrics",
    route_after_validation,
    {
        "save_to_db": "save_to_db",
        "quarantine_record": END,
        "human_in_the_loop_or_retry": "fallback_parse"
    }
)

workflow.add_edge("fallback_parse", "validate_metrics")
workflow.add_edge("save_to_db", END)

# Export Compiled Engine
agent_graph = workflow.compile()