meaning ={
    "bat": "use to hit",
    "ball": "this a air",
    "wicket": "this stump"
    

}
print(meaning.get("ball", "not found"))

meaning["bails"] = "alert wicket down fall"  #run time adding method
print(meaning)
print("updating...")
meaning["ball"] = "this use to hit six" #updating operation
print(meaning)
x = meaning.pop("bails")  #remove elements
print(x)  # assign the value or dustbin
print(meaning.keys())  # shows only keys
print(meaning.values())  # use to show only values of the keys
print(meaning.items())   #show the both keys and values of the dictionary
ball = {"give the decision": "cheating teams"}  #updating dictionary with another dictionary
print(ball)
print(ball.keys())