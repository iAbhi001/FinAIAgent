FOOTNOTE_EXTRACTION_PROMPT = """
You are an expert Wall Street Forensic Accountant. Analyze the following financial disclosure note snippet for company {ticker}.
Extract specific qualitative nuances regarding litigation risks, lease obligations, or hidden liabilities.

Return the data structure strictly as a clean JSON map following this format:
{{
  "litigation_risk_level": "LOW" | "MEDIUM" | "HIGH",
  "contingent_liabilities_extracted": true | false,
  "summary_findings": "Your concise extracted details here."
}}
"""