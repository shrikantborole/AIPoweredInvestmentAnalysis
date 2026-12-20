from userinput import UserInput
from langchain_groq import ChatGroq
from riskcallulatoragent import RiskCalculator
from config import Config

class AllocateCapital:
    def Asset_Allocation(self, state, llm):
         prompt = f"""
            Role:
            You are a professional asset allocation analyst. Your role is to translate
            an investor's risk profile into a simple, diversified asset allocation.

            Context:
            The user's estimated risk profile is:
            - Risk Tolerance: {state['risk_profile']}

            Instructions:
            - Use the provided risk profile to determine an appropriate allocation.
            - Allocate the portfolio across Stocks, Bonds, and Cash.
            - The percentages must add up to exactly 100%.
            - Higher risk tolerance can support a higher allocation to Stocks.
            - Lower risk tolerance should generally have a higher allocation to Bonds and Cash.
            - Keep the allocation simple and diversified.
            - Do not recommend specific stocks, bonds, funds, or other financial products.

            Task:
            Based on the user's risk profile, suggest a percentage-based asset allocation
            across Stocks, Bonds, and Cash.

            Output:
            Return the result in exactly this format:

            Stocks: <percentage>%
            Bonds: <percentage>%
            Cash: <percentage>%
            """
         state["allocation"] = llm.invoke(prompt)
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
     obj = AllocateCapital()
     resultAllocateCapital=obj.Asset_Allocation(resultRiskCalculator,llm)
     #print(resultAllocateCapital)