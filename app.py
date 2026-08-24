import streamlit as st

from utils.openai_client import ask_llm
from prompt_builder import zero_shot_to_few_shot, rewrite_prompt
from config import Settings


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Prompt Engineering Assistant",
    page_icon="🤖",
    layout="wide"
)


MARKDOWN_FORMAT = """
Return the response in valid Markdown.
"""


# ============================================================
# HELPER
# ============================================================

def safe_ask_llm(prompt, temperature=0.2):
    """
    Call the LLM and display errors cleanly in Streamlit.
    """
    try:
        return ask_llm(
            prompt,
            system_prompt=Settings.SYSTEM_GUARDRAILS,
            temperature=temperature
        )
    except Exception as exc:
        st.error(f"LLM request failed: {exc}")
        return None


# ============================================================
# PAGE HEADER
# ============================================================

st.title("🤖 Prompt Engineering Assistant")

st.markdown(
    """
Use the tabs below to experiment with different prompt-engineering
techniques and compare LLM responses.
"""
)


# ============================================================
# TABS
# ============================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "1️⃣ Zero-shot → Few-shot",
        "2️⃣ Prompt Structure",
        "3️⃣ Temperature Comparison",
        "4️⃣ Prompt Improvements",
        "5️⃣ Final Prompt + Application",
    ]
)


# ============================================================
# TAB 1 — ZERO-SHOT → FEW-SHOT
# ============================================================

with tab1:

    st.header("Zero-shot → Few-shot Prompt")

    st.write(
        "Convert a simple instruction into a few-shot prompt "
        "using examples."
    )

    instruction = st.text_input(
        "Instruction",
        value="Translate English sentences into French.",
        key="few_instruction"
    )

    st.subheader("Examples")

    col1, col2 = st.columns(2)

    with col1:
        example_input_1 = st.text_input(
            "Example 1 Input",
            value="Hello",
            key="example_input_1"
        )

        example_input_2 = st.text_input(
            "Example 2 Input",
            value="How are you?",
            key="example_input_2"
        )

        example_input_3 = st.text_input(
            "Example 3 Input",
            value="Thank you",
            key="example_input_3"
        )

    with col2:
        example_output_1 = st.text_input(
            "Example 1 Output",
            value="Bonjour",
            key="example_output_1"
        )

        example_output_2 = st.text_input(
            "Example 2 Output",
            value="Comment allez-vous ?",
            key="example_output_2"
        )

        example_output_3 = st.text_input(
            "Example 3 Output",
            value="Merci",
            key="example_output_3"
        )

    query = st.text_input(
        "Enter sentence to translate",
        key="few_query"
    )

    if st.button(
        "🚀 Generate Few-shot Prompt",
        key="generate_few_shot"
    ):

        if not query.strip():
            st.warning("Please enter a sentence.")
        else:

            examples = [
                (example_input_1, example_output_1),
                (example_input_2, example_output_2),
                (example_input_3, example_output_3),
            ]

            prompt = zero_shot_to_few_shot(
                instruction,
                examples,
                query
            )

            st.subheader("Constructed Prompt")

            st.code(
                prompt,
                language="text"
            )

            st.subheader("Model Response")

            with st.spinner("Generating response..."):

                response = safe_ask_llm(
                    prompt,
                    temperature=0.2
                )

            if response:
                st.markdown(response)


# ============================================================
# TAB 2 — STRUCTURED PROMPT
# ============================================================

with tab2:

    st.header("Structured Prompt")

    st.write(
        "Build a structured prompt using Role, Task, Context, "
        "Constraints, and Output Format."
    )

    role = st.text_area(
        "Role",
        placeholder="Example: You are a senior Python developer.",
        key="structured_role"
    )

    task = st.text_area(
        "Task",
        placeholder="Describe what the model should do.",
        key="structured_task"
    )

    context = st.text_area(
        "Context",
        placeholder="Provide relevant background information.",
        key="structured_context"
    )

    constraints = st.text_area(
        "Constraints",
        placeholder="List requirements and restrictions.",
        key="structured_constraints"
    )

    output_format = st.text_area(
        "Output Format",
        placeholder="Describe the desired response format.",
        key="structured_output"
    )

    if st.button(
        "🚀 Generate Structured Prompt",
        key="generate_structured"
    ):

        if not role or not task:

            st.warning(
                "Please provide at least a Role and Task."
            )

        else:

            final_prompt = rewrite_prompt(
                role,
                task,
                context,
                constraints,
                output_format
            )

            final_prompt += "\n\n" + MARKDOWN_FORMAT

            st.subheader("Rewritten Prompt")

            st.code(
                final_prompt,
                language="text"
            )

            st.subheader("Model Response")

            with st.spinner("Generating response..."):

                response = safe_ask_llm(
                    final_prompt,
                    temperature=0.2
                )

            if response:
                st.markdown(response)


# ============================================================
# TAB 3 — TEMPERATURE COMPARISON
# ============================================================

with tab3:

    st.header("Compare Temperature")

    st.write(
        "Compare the same prompt using temperature 0.2 and 0.8."
    )

    temperature_prompt = st.text_area(
        "Enter the prompt to compare",
        height=150,
        key="temperature_prompt"
    )

    if st.button(
        "🔥 Compare Temperatures",
        key="compare_temperature"
    ):

        if not temperature_prompt.strip():

            st.warning("Please enter a prompt.")

        else:

            guardrails = Settings.SYSTEM_GUARDRAILS

            with st.spinner("Generating both responses..."):

                response_02 = safe_ask_llm(
                    temperature_prompt,
                    temperature=0.2
                )

                response_08 = safe_ask_llm(
                    temperature_prompt,
                    temperature=0.8
                )

            col1, col2 = st.columns(2)

            with col1:

                st.subheader("Temperature = 0.2")

                if response_02:
                    st.markdown(response_02)

            with col2:

                st.subheader("Temperature = 0.8")

                if response_08:
                    st.markdown(response_08)

            st.divider()

            st.subheader("Quality / Creativity Observation")

            st.markdown(
                """
                **Temperature 0.2**

                - More deterministic
                - More consistent
                - Better for production code
                - Better adherence to constraints
                - Lower creativity

                **Temperature 0.8**

                - More creative
                - More variation
                - More alternative solutions
                - Higher chance of unnecessary complexity
                - Less predictable

                **General guidance:** For reliable application/code
                generation, a lower temperature such as 0.2 is
                generally preferable.
                """
            )


# ============================================================
# TAB 4 — PROMPT IMPROVEMENTS
# ============================================================

with tab4:

    st.header("Three Prompt Improvements")

    st.subheader("1. Role Definition")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Before**")

        st.code(
            "Write Python code.",
            language="text"
        )

    with col2:

        st.markdown("**After**")

        st.code(
            """
You are a senior Python developer experienced
in production-ready AI applications.
""",
            language="text"
        )

    st.info(
        "Result: The model produces more professional "
        "and maintainable code."
    )

    st.divider()

    st.subheader("2. Explicit Requirements")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Before**")

        st.code(
            "Create the application.",
            language="text"
        )

    with col2:

        st.markdown("**After**")

        st.code(
            """
Build the application using Python.
Separate logic into functions, validate user input,
use configuration values, and include error handling.
""",
            language="text"
        )

    st.info(
        "Result: The generated code becomes more complete "
        "and reliable."
    )

    st.divider()

    st.subheader("3. Output Format and Constraints")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Before**")

        st.code(
            "Return the code.",
            language="text"
        )

    with col2:

        st.markdown("**After**")

        st.code(
            """
Return valid Python code in Markdown.
Include imports, functions, error handling,
and a main execution loop.
""",
            language="text"
        )

    st.info(
        "Result: The output becomes more structured, "
        "easier to read, and easier to test."
    )


# ============================================================
# TAB 5 — FINAL PROMPT + APPLICATION
# ============================================================

with tab5:

    st.header("Demonstrate Final Prompt + Application")

    role = st.text_area(
        "Role",
        value="""
You are a senior Python developer specializing in reliable
AI-powered applications.
""",
        key="final_role"
    )

    task = st.text_area(
        "Task",
        value="""
Build a Python prompt-engineering application that allows
users to generate few-shot prompts and structured prompts.
The application must send the generated prompt to an LLM
and display the response.
""",
        key="final_task"
    )

    context = st.text_area(
        "Context",
        value="""
The project contains:
- ask_llm()
- Settings
- prompt_builder
- zero_shot_to_few_shot()
- rewrite_prompt()
""",
        key="final_context"
    )

    constraints = st.text_area(
        "Constraints",
        value="""
- Use Python.
- Use reusable functions.
- Validate menu input.
- Handle invalid input gracefully.
- Use Settings.SYSTEM_GUARDRAILS.
- Support configurable temperature.
- Keep the code readable and maintainable.
""",
        key="final_constraints"
    )

    output_format = st.text_area(
        "Output Format",
        value="""
Return complete Python code in valid Markdown.
Include imports, functions, and the main execution loop.
""",
        key="final_output"
    )

    if st.button(
        "🚀 Generate Final Prompt + Application",
        key="generate_final"
    ):

        final_prompt = rewrite_prompt(
            role,
            task,
            context,
            constraints,
            output_format
        )

        final_prompt += "\n\n" + MARKDOWN_FORMAT

        st.subheader("Final Prompt")

        st.code(
            final_prompt,
            language="text"
        )

        st.subheader("Generated Application")

        with st.spinner("Generating application..."):

            response = safe_ask_llm(
                final_prompt,
                temperature=0.2
            )

        if response:
            st.markdown(response)