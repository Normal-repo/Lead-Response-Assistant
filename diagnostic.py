from prompt import strategy_prompt
from langchain_core.output_parsers import StrOutputParser


parser=StrOutputParser()

def generate_followup_questions(structured_data,model,):
    chain=strategy_prompt | model | parser
    questions=chain.invoke({
        "data": structured_data})
    return questions