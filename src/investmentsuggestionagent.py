from userinput import UserInput
from langchain_groq import ChatGroq
from riskcallulatoragent import RiskCalculator
from capitalallocationagent import AllocateCapital
from config import Config

class Suggest_Investment:    
    def Investment_suggestion(self,state,llm):
        prompt = f"""
            Role:
            You are a financial investment analyst. Your role is to identify suitable Indian
            ETF options that align with a user's recommended asset allocation.

            Context:
            The user's recommended asset allocation is:
            - {state['allocation']}

            Instructions:
            - Recommend exactly 1 ETF for each category: Stocks, Bonds, and Cash.
            - Include the ETF ticker symbol and name.
            - Provide a short reason explaining why each ETF fits its category.
            - Ensure the suggested ETFs are broadly diversified and appropriate for the
            corresponding asset class.
            - Do not recommend individual stocks.
            - Do not assume information that is not provided.
            - Clearly distinguish between the three asset categories.

            Task:
            Based on the provided asset allocation, suggest one suitable ETF for Stocks,
            one for Bonds, and one for Cash.

            Output:
            Return the result in exactly this format:

            Stocks:
            - ETF: <ETF name>
            - Ticker: <ticker symbol>
            - Reason: <short reason>

            Bonds:
            - ETF: <ETF name>
            - Ticker: <ticker symbol>
            - Reason: <short reason>

            Cash:
            - ETF: <ETF name>
            - Ticker: <ticker symbol>
            - Reason: <short reason>
            
              FINAL VALIDATION BEFORE RESPONDING:
            
               - Confirm that Stocks + Bonds + Cash = 100%.
               - Confirm that all three asset categories have been addressed.
               - Confirm that every recommended ETF is an Indian-listed ETF.
               - Confirm that no numeric identifiers or scheme codes
                 have been returned as tickers.
                - Return NOT_VERIFIED wherever the actual trading symbol
                    cannot be reliably established.
            
              IMPORTANT:
               Do not sacrifice accuracy to complete the recommendations.
               Never hallucinate ETF names or ticker symbols.
            """
        state["etf_suggestions"] = llm.invoke(prompt).content
        return state
if __name__ == "__main__":
     objUserInput = UserInput()
     state= {}
     resultUserInput=objUserInput.GetUser_Input(
            {
                "age":25,
                "name":"Shrikant B",
                "horizon": 25,
                "income" : 90000,
                 "goal": "retrirement"
            },
            state
        )
     objRiskCalculator = RiskCalculator()
     API_KEY=Config.GROQ_API_KEY
     model=Config.GROQ_MODEL
     llm = ChatGroq(api_key=API_KEY,model=model,max_tokens=Config.MAX_TOKEN)
     resultRiskCalculator = objRiskCalculator.CalculateRisk(resultUserInput,llm)
     objAllocateCapital = AllocateCapital()
     resultAllocateCapital=objAllocateCapital.Asset_Allocation(resultRiskCalculator,llm)
     objSuggest_Investment = Suggest_Investment()
     resultSuggest_Investment = objSuggest_Investment.Investment_suggestion(resultAllocateCapital,llm)
     print(resultSuggest_Investment)