from pandasai import SmartDataframe
from pandasai.llm.local_llm import LocalLLM
import pandas as pd


class FinancialAnalystAI:
    def __init__(self):
        # Qwen 2.5 Coder 1.5b phù hợp cho việc chạy Local trên Ryzen 7
        self.llm = LocalLLM(api_base="http://localhost:11434/v1", model="qwen2.5-coder:1.5b")

    def analyze(self, df: pd.DataFrame, query: str):
        # Tiêm danh sách cột vào Prompt
        cols = df.columns.tolist()

        instruction = f"""
        You are a Financial Analyst. Use the list of dataframes 'dfs'.
        Current Dataframe: dfs[0]. Columns: {cols}.

        STRICT RULES:
        1. Output ONLY a python code block starting with ```python and ending with ```.
        2. NO CONVERSATION. NO EXPLANATIONS. NO 'Sure, here is the code'.
        3. Use ONLY 'pandas' and 'matplotlib.pyplot'. NEVER use 'requests'.
        4. Final result MUST be assigned to variable 'result'.
        5. Access the data using dfs[0].

        Example:
        ```python
        import matplotlib.pyplot as plt
        result = dfs[0].sort_values('market_cap', ascending=False).head(5)
        ```
        """

        agent = SmartDataframe(
            df,
            config={
                "llm": self.llm,
                "custom_instructions": instruction,
                "additional_context": {"dfs": [df]},  # Fix NameError: df
                "enable_cache": False,
                "enforce_privacy": True
            }
        )
        try:
            return agent.chat(query)
        except Exception as e:
            return f"⚠️ Phân tích bị gián đoạn: {str(e)}"