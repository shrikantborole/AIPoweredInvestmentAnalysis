from userinput import UserInput
from langchain_groq import ChatGroq
from riskcallulatoragent import RiskCalculator
from capitalallocationagent import AllocateCapital
from investmentsuggestionagent import Suggest_Investment
from fetchpricesagent import FetchPrices
from langgraph.graph import StateGraph,END
from langgraph.graph.message import add_messages
from profileanalyseragent import ProfileAnalyser
from summaryagent import Final_Summary
from config import Config

class Main:
    def Get_EndSummaryForInvestment(self,profile):
        state={}
        
        API_KEY=Config.GROQ_API_KEY
        model=Config.GROQ_MODEL
        llm = ChatGroq(api_key=API_KEY,model=model,max_tokens=Config.MAX_TOKEN)
        objUserInput = UserInput()
        objProfileAnalyser= ProfileAnalyser()
        objRiskCalculator= RiskCalculator()
        objAllocateCapital= AllocateCapital()
        objSuggest_Investment= Suggest_Investment()
        objFetchPrices= FetchPrices()
        objFinal_Summary=Final_Summary()
        
        graph= StateGraph(dict)
        graph.add_node("input",lambda state: objUserInput.GetUser_Input(profile,state))
        graph.add_node("analyzer",lambda state:objProfileAnalyser.Analyse_Profile(state,llm))
        graph.add_node("risk",lambda state:objRiskCalculator.CalculateRisk(state,llm))
        graph.add_node("allocate",lambda state:objAllocateCapital.Asset_Allocation(state,llm))
        graph.add_node("suggest",lambda state:objSuggest_Investment.Investment_suggestion(state,llm))
        graph.add_node("prices",lambda state:objFetchPrices.Get_Etf_Prices(state,llm))
        graph.add_node("summary",lambda state:objFinal_Summary.Get_Final_Summary(state))
        
        graph.set_entry_point("input")
        graph.add_edge("input","analyzer")
        graph.add_edge("analyzer","risk")
        graph.add_edge("risk","allocate")
        graph.add_edge("allocate","suggest")
        graph.add_edge("suggest","prices")
        graph.add_edge("prices","summary")
        graph.set_finish_point("summary")
        runnable = graph.compile()
        #print(runnable)
        result = runnable.invoke({})
        return result

if __name__ == "__main__":
     objMain = Main()
     profile ={
                 "age":25,
                 "name":"Shrikant B",
                 "horizon": 25,
                 "income" : 90000,
                  "goal": "retrirement"
             }
     result = objMain.Get_EndSummaryForInvestment(profile)
     print(result)
     