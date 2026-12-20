from userinput import UserInput
from langchain_groq import ChatGroq
from config import Config

class ProfileAnalyser:
    def Analyse_Profile(self,state,llm):
        profile = state["user_input"]
        prompt = f"""
        Role:
        You are a professional financial profile analyst. Your job is to analyze a user's
        financial profile objectively and identify important factors that may affect
        their financial planning.

        Context:
        The user has provided the following financial information:
        - Age: {profile['age']}
        - Goal: {profile['goal']}
        - Investment Horizon: {profile['horizon']} years
        - Income: ${profile['income']}

        Instructions:
        - Analyze the profile based only on the information provided.
        - Provide a concise summary of the user's financial situation.
        - Identify key financial constraints or considerations.
        - Consider factors such as age, income, investment horizon, and stated goal.
        - Do not make specific investment recommendations.
        - If important information is missing, mention it briefly.

        Task:
        Analyze the user's profile and determine the key characteristics and financial
        constraints that should be considered for future financial planning.

        Output:
        Return a short, clear response with the following sections:
        1. Profile Summary
        2. Key Financial Constraints
        3. Missing Information (if applicable)
        """

        state["profile_summary"] = llm.invoke(prompt)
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
     objProfileAnalyser = ProfileAnalyser()
     API_KEY=Config.GROQ_API_KEY
     model=Config.GROQ_MODEL
     result = objProfileAnalyser.Analyse_Profile(resultUserInput,ChatGroq(api_key=API_KEY,model=model))
     #print(result["profile_summary"])
        