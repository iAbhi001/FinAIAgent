from pydantic import BaseModel, Field, model_validator
from src.orchestrator.state import AgentState

class FinancialValidationModel(BaseModel):
    revenue: int
    net_income: int
    total_assets: int
    total_liabilities: int
    equity: int

    @model_validator(mode="after")
    def check_accounting_balance(self) -> 'FinancialValidationModel':
        calculated_equity = self.total_assets - self.total_liabilities
        if abs(calculated_equity - self.equity) > 500000:  # $500k tolerance window
            raise ValueError(f"Accounting imbalance: Assets({self.total_assets}) - Liabilities({self.total_liabilities}) != Equity({self.equity})")
        return self

def validate_financials_node(state: AgentState) -> dict:
    raw_data = state.get("raw_filing_data")
    if not raw_data:
        return {"errors": ["No raw metrics found to validate."]}
        
    try:
        validated_payload = FinancialValidationModel(**raw_data)
        return {"validated_financials": validated_payload.model_dump(), "errors": []}
    except Exception as e:
        current_errors = state.get("errors", [])
        current_errors.append(f"DPR Core Exception: {str(e)}")
        return {"errors": current_errors, "validated_financials": None}