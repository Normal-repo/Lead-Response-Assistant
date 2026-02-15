from prompt import intent_extract
from langchain_core.output_parsers import JsonOutputParser
import json


def extract_intent(query,model):
    chain = intent_extract | model | JsonOutputParser()
    response = chain.invoke({
        "query": query
    })
    return response
