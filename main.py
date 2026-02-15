from intent_extractor import extract_intent
from diagnostic import generate_followup_questions
from model import get_model
from final_response import generate_final_response

model=get_model()
query="My roof is leaking and it's raining outside. I need help ASAP!"
result=extract_intent(query,model)

questions=generate_followup_questions(result,model)

result=generate_final_response(query,result,questions,model)
print(result)