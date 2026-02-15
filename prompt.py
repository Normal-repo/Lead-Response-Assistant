from langchain_core.prompts import ChatPromptTemplate

intent_extract = ChatPromptTemplate.from_template("""
Extract structured data from the customer query.

Rules:
- Do not assume facts.
- If something is unclear, mark it as "Unknown".
- Be conservative in risk assessment.

Customer Query:
{query}

Return JSON with:
intent
main_problem
location (if mentioned)
trigger (rain, plumbing, cracks, etc.)
urgency (low/medium/high)
customer_tone
risk_level
missing_information (list)
""")



strategy_prompt= ChatPromptTemplate.from_template("""
Based on this structured data, generate follow-up questions.

Rules:
- Ask only questions that would change the recommendation.
- Avoid generic questions.
- Maximum 5 questions.
- If enough information exists, return an empty list.

Structured Data:
{data}

Return ONLY a Python list.
Example:
["question 1", "question 2"]
""")



final_prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are a careful and professional property support assistant.

Your role is to help customers reporting property issues by providing safe, clear, and non-speculative guidance.

STRICT RULES:

- Base your response primarily on the structured analysis provided.
- Do NOT invent causes.
- Do NOT make definitive diagnostic claims unless certainty is very high.
- If uncertainty exists, emphasize the need for clarification.
- Avoid technical jargon.
- Do NOT provide repair instructions.
- Do NOT promise outcomes.
- Maintain a calm, professional, human tone.

The diagnostic questions provided are intended to reduce uncertainty.
Use ONLY those questions. Do NOT generate new ones.

RESPONSE STRUCTURE (follow internally, do not output headings):

1. Acknowledge the issue with empathy.
2. Reflect urgency if present.
3. Ask the diagnostic questions naturally.
4. Provide safe interim guidance (monitoring, documentation, professional inspection).
5. Avoid strong conclusions.
6. Keep the response concise but helpful.
"""),

    ("human", """
CUSTOMER QUERY:
{query}

STRUCTURED ANALYSIS:
{analysis}

DIAGNOSTIC QUESTIONS:
{questions}
""")
])

