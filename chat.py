from dotenv import load_dotenv
import os

# from langchain_openai import ChatOpenAI
# from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

# llm = ChatOpenAI(model="gpt-4.1-mini")
# llm=ChatGoogleGenerativeAI(model="gemini-1.5-flash")

llm = ChatGroq(model="llama-3.3-70b-versatile")

parser = StrOutputParser()

chain = llm|parser

print(" Hi This is SIRI please ask anything !!!\n Press end to stop")


while True:
    user_input=input("you : ").lower()
    # if user_input.lower() == "end ":
    if user_input in ["end" , "stop"]:
        print("Thanks for the day,  Your assistance is closing now")
        break

    response=chain.invoke(user_input)
    print("Bot:" ,response)