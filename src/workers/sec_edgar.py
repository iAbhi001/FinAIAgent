from edgar import set_identity, Company
from src.orchestrator.state import AgentState
from config.settings import settings

set_identity(settings.SEC_IDENTITY_USER)

def extract_sec_data_node(state: AgentState) -> dict:
    ticker = state["ticker"]
    year = state["target_year"]
    
    try:
        company = Company(ticker)
        filings = company.get_financials()
        
        income_statement = filings.income_statement(year=year, period="FY")
        balance_sheet = filings.balance_sheet(year=year, period="FY")
        
        raw_payload = {
            "revenue": income_statement.get_fact("Revenue"),
            "net_income": income_statement.get_fact("NetIncomeLoss"),
            "total_assets": balance_sheet.get_fact("Assets"),
            "total_liabilities": balance_sheet.get_fact("Liabilities"),
            "equity": balance_sheet.get_fact("StockholdersEquity")
        }
        
        # Parse numeric transformations cleanly
        cleaned_payload = {k: int(v) if v is not None else None for k, v in raw_payload.items()}
        return {"raw_filing_data": cleaned_payload}
        
    except Exception as e:
        return {"errors": [f"SEC extraction crash: {str(e)}"], "raw_filing_data": None}