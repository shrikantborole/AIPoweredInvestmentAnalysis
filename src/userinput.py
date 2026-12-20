class UserInput:
    def GetUser_Input(self,profile,state):
        state["user_input"] = profile
        return state
    
if __name__ == "__main__":
    obj = UserInput()
    state= {}
    result=obj.GetUser_Input(
        {
            "age":25,
            "name":"Shrikant B",
            "horizon": 25,
            "income" : 90000,
             "goal": "retrirement"
        },
        state
    )
    #print(result)
        