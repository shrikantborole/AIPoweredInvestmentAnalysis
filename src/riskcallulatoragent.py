from userinput import UserInput
from langchain_groq import ChatGroq
from config import Config

class RiskCalculator:
    def CalculateRisk(self,state,llm):
        profile = state["user_input"]
        prompt = f"""
        Role:
        You are a financial risk assessment analyst. Your role is to estimate a user's
        investment risk tolerance based on the available profile information.

        Context:
        The user's financial profile includes:
        - Age: {profile['age']}
        - Investment Horizon: {profile['horizon']} years

        Instructions:
        - Assess the user's likely risk tolerance using only the information provided.
        - Classify risk tolerance as exactly one of: Low, Medium, or High.
        - Consider both the user's age and investment horizon.
        - A longer investment horizon may support greater tolerance for investment volatility.
        - A shorter investment horizon may indicate a lower tolerance for volatility.
        - Do not make specific investment recommendations.
        - Clearly state that this is an estimate based on limited information.

        Task:
        Estimate the user's investment risk tolerance and provide a brief justification
        based on their age and investment horizon.

        Output:
        Return the result in exactly this format:

        Risk Tolerance: <Low/Medium/High>
        Justification: <one concise sentence>
        """
        state["risk_profile"]=llm.invoke(prompt)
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
     result = objRiskCalculator.CalculateRisk(resultUserInput,ChatGroq(api_key=API_KEY,model=model))
     #print(result["risk_profile"])