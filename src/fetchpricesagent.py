import re
import yfinance as yf
from userinput import UserInput
from langchain_groq import ChatGroq
from riskcallulatoragent import RiskCalculator
from capitalallocationagent import AllocateCapital
from investmentsuggestionagent import Suggest_Investment
from config import Config

class FetchPrices:
    def Get_Etf_Prices(self, state, llm):
        text=state["etf_suggestions"]
        #tickers=re.findall(r'\b[A-Z]{2,5}\b',text)
        # Extract ticker symbols appearing after "Ticker:"
        tickers = re.findall(
            r'Ticker\s*:\s*([A-Z0-9]+)',
            text,
            re.IGNORECASE
        )
        # Remove duplicates while preserving order
        tickers = list(dict.fromkeys(t.upper() for t in tickers))
        print(f"Tickers: {tickers}")
        etf_data={}

        for ticker in tickers:
            try:
                print(f"Ticker -> {ticker}.NS")
                hist= yf.Ticker(f"{ticker}.NS").history(period="5d")["Close"]
                etf_data[ticker]={str(date.date()):round(price,2) for date,price in hist.items()}
            except Exception as e:
                etf_data[ticker]= f"Error fetching: {e}"
                print(e)

        state["etf_prices"]=etf_data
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
     print(resultFetchPrices)