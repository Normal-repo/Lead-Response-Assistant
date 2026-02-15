import streamlit as st
import json
import ast
import traceback
from model import get_model
from intent_extractor import extract_intent
from diagnostic import generate_followup_questions
from final_response import generate_final_response


@st.cache_resource
def load_model():
    """Load and cache the LLM model."""
    return get_model()


def parse_questions(q_str: str):
    """Try to convert the model's questions output into a Python list."""
    if not q_str:
        return []
    # Prefer Python literal (strategy_prompt asks for a Python list) then JSON
    try:
        return ast.literal_eval(q_str)
    except Exception:
        try:
            return json.loads(q_str)
        except Exception:
            # Fallback: split lines
            return [s.strip() for s in q_str.splitlines() if s.strip()]


def main():
    st.set_page_config(page_title="Lead Response Assistant", page_icon="🏠")
    st.title("Lead Response Assistant 🏠")
    st.write("Enter a customer's report and get structured analysis, diagnostic questions, and a safe assistant reply.")

    sample = "My roof is leaking and it's raining outside. I need help ASAP!"
    query = st.text_area("Customer query", value=sample, height=140)

    cols = st.columns([3, 1])
    with cols[1]:
        st.markdown("**Options**")
        st.caption("Model is cached after first load.")
        if st.button("Clear"):
            st.rerun()

    if st.button("Analyze"):
        with st.spinner("Analyzing query and generating response..."):
            try:
                model = load_model()

                # 1) structured analysis
                structured = extract_intent(query, model)

                # 2) follow-up diagnostic questions (raw string)
                questions_raw = generate_followup_questions(structured, model)
                questions = parse_questions(questions_raw)

                # 3) final assistant message (pass raw questions string like the pipeline expects)
                final = generate_final_response(query, structured, questions_raw, model)

                st.success("Analysis complete ✅")

                st.subheader("Assistant response")
                st.markdown(final)

                st.subheader("Structured analysis")
                try:
                    st.json(structured)
                except Exception:
                    st.write(structured)

                st.subheader("Follow-up diagnostic questions")
                if questions:
                    for i, q in enumerate(questions, start=1):
                        st.write(f"{i}. {q}")
                else:
                    st.write("No follow-up questions suggested.")

                with st.expander("Show raw model outputs"):
                    st.write("**Questions (raw)**")
                    st.text(questions_raw)
                    st.write("**Final response (raw)**")
                    st.text(final)

            except Exception as e:
                st.error("An error occurred while processing the request.")
                st.text(traceback.format_exc())

    st.markdown("---")
    st.caption("Uses the project's intent extraction → diagnostic questions → final response pipeline.")


# Run the Streamlit app (call unguarded so Streamlit always executes the UI)
main()



