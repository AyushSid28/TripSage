from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from src.config.config import GROQ_API_KEY

llm=ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile",
    temperature=0.3
    
    )

itinerary_prompt=ChatPromptTemplate([
    #LLM KO SIKHA RAHE KI TU YE KARE
    ("system","You are a helpful travel assistant.Create a day trip itineary for {city} based on user's interest : {interests}.Provide a brief bulleted itineary"),

    #USER KI INPUT
    ("human","Create a itineary for my day trip")
])


def generate_itineary(city:str,interests:list[str])->str:
    chain = itinerary_prompt | llm
    response = chain.invoke({
        "city": city,
        "interests": ', '.join(interests)
    })
    return response.content