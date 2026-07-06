import datetime
import time
import random

#step 1
name = input("Welcome, Enter your name :")

presenthour = datetime.datetime.now().hour
if 5 <= presenthour <= 12:
    print("Good Morning, ",name)
elif 12 <= presenthour <= 17:
    print("Good Afternoon, ",name)
elif 17 <= presenthour <= 20:
    print("Good Evening, ",name)
else:
    print("Hello,", name)



print("----Namaste!, Welcome to Rule Based AI Chatbot----")
print("You can ask me basic question, Type 'Bye' to Exit from the bot")

#this is list ye random quotes dega and ye index wise rehta hai 
quotes = [
    "Believe in yourself.",
    "Success comes with hard work.",
    "Never give up.",
    "Every expert was once a beginner.",
    "Keep learning and keep growing."
]

#Chatbot Memory Creation [Dictionary of responses(dict banaya maine)]
#step 2
responses = {
    "hello" : "Hi, Welcome. How can I help you?",
    "how are you" : "I am very fine, Thankyou",
    "who are you" : "I am Smart AI Chatbot",
    "motivate me" : "Keep going! Every bug you fix makes you a better coder",
    "happy" : "That's great to hear! Keep that positive energy going",
    "sad" : "Don't worry! Even code breaks sometimes, but it alwaysruns again ",
    "time": f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}",
    "bye": "Goodbye! Keep learning and keep smiling",
    "date": f"Today's date is {datetime.datetime.now().strftime('%d-%m-%Y')}",
    "day": datetime.datetime.now().strftime("%A")

}

#step 3
#Function/Method to get response of chatbot(match hoga(userquestion) tho return karege)
def getResponseofBot(userQuestion):
    userQuestion = userQuestion.lower()

    if "motivate me" in userQuestion:
        return random.choice(quotes)
    
    if userQuestion.startswith("calculate"):
        expression = userQuestion.replace("calculate","")
        answer = eval(expression) #x = 3+2 ->eval("2+3") ->eval means Ye string ko Python expression bana deta hai.
        return f"The Answer is {answer}"


    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey] # iska matlab return karo responses ka hello key ka value.
   
    return "Hmm... I'm not sure about that yet, but I'll learn soon!"


#step 4
#Take user input
while True:

    userinput = input("Please ask your question :")
    reply = getResponseofBot(userinput)
    print("Bot Response :",reply)


    with open("ChatHistory.txt", "a") as file:
        current_time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        file.write(f"\n[{current_time}]\n")
        file.write(f"User : {userinput}\n")
        file.write(f"Bot  : {reply}\n")
        file.write("---------------------------------\n")

    if "bye" in userinput.lower():
        break