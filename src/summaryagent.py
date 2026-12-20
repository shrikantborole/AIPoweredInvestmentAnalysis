from userinput import UserInput
from langchain_groq import ChatGroq
from riskcallulatoragent import RiskCalculator
from capitalallocationagent import AllocateCapital
from investmentsuggestionagent import Suggest_Investment
from fetchpricesagent import FetchPrices
from config import Config

class Final_Summary:
    def Get_Final_Summary(self,state):
        summary = f"""
                Profile Summary: {state["user_input"]}
                Risk Profile: {state["risk_profile"]}
                Allocation Plan: {state["allocation"]}
                Recommended ETF(s): {state["etf_suggestions"]}
                LIVE ETF Prices (Last 5 day(s): """
        for ticker, prices in state["etf_prices"].items():
            summary +=f"\n{ticker}:\n"
            if isinstance(prices, dict):
                for date, price in prices.items():
                    summary += f" {date}: ${price}\n"
                else:
                    summary += f" {prices}\n"
        state["summary"]=summary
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
     objFetchPrices = FetchPrices()
     resultFetchPrices = objFetchPrices.Get_Etf_Prices(state,llm)
     objFinal_Summary = Final_Summary()
     resultFinal_Summary = objFinal_Summary.Get_Final_Summary(resultFetchPrices)
     print(resultFinal_Summary)