from  prompt import final_prompt
from langchain_core.output_parsers import StrOutputParser

parser=StrOutputParser()
def generate_final_response(quer,structured_data,question,model):
    chain=final_prompt |model | parser

    response=chain.invoke({
        "query": quer,
        "analysis": structured_data,
        "questions": question
    })

    return response