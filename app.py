from utils.openai_client import ask_llm
from prompt_builder import zero_shot_to_few_shot, rewrite_prompt
from config import Settings


MARKDOWN_FORMAT = """
Return the response in valid Markdown.
"""

MENU = """
==============================

      Prompt Engineering

==============================

1. Zero-shot --> Few-shot Prompt

2. Prompt Structure
   (Role, Task, Context, Constraints, Output Format)

3. Compare Temperature
   (0.2 vs 0.8)

4. Show Prompt Improvements

0. Exit

"""


def few_shot_flow():
    instruction = "Translate English sentences into French."

    examples = [
        ("Hello", "Bonjour"),
        ("How are you?", "Comment allez-vous ?"),
        ("Thank you", "Merci")
    ]

    query = input("\nEnter sentence to translate:\n")

    few_shot_prompt = zero_shot_to_few_shot(
        instruction,
        examples,
        query
    )

    print("\nConstructed Prompt")
    print("-------------------------------------")
    print(few_shot_prompt)

    print("-------------------------------------")
    print("Generating...\n")

    guardrails = Settings.SYSTEM_GUARDRAILS

    print("Using Guardrails:")
    print(guardrails)

    response = ask_llm(
        few_shot_prompt,
        system_prompt=guardrails
    )

    return response


def structured_prompt_flow():
    role = input("Enter Role:\n")

    task = input("\nEnter Task:\n")

    context = input("\nEnter Context:\n")

    constraints = input("\nEnter Constraints:\n")

    output_format = input("\nEnter Output Format:\n")

    final_prompt = rewrite_prompt(
        role,
        task,
        context,
        constraints,
        output_format
    )

    final_prompt += "\n\n" + MARKDOWN_FORMAT

    print("\nRewritten Prompt")
    print("==============================")
    print("\nTarget Presentation Layout Style: Markup")
    print(final_prompt)

    print("-------------------------------------")
    print("Generating...\n")

    guardrails = Settings.SYSTEM_GUARDRAILS

    print("Using Guardrails:")
    print(guardrails)

    response = ask_llm(
        final_prompt,
        system_prompt=guardrails
    )

    return response

def compare_temperatures(final_prompt, guardrails):
    print("\n" + "=" * 60)
    print("TEMPERATURE COMPARISON")
    print("=" * 60)

    print("\nGenerating with Temperature = 0.2...")
    response_low = ask_llm(
        final_prompt,
        system_prompt=guardrails,
        temperature=0.2
    )

    print("\nGenerating with Temperature = 0.8...")
    response_high = ask_llm(
        final_prompt,
        system_prompt=guardrails,
        temperature=0.8
    )

    print("\n" + "=" * 60)
    print("OUTPUT - TEMPERATURE 0.2")
    print("=" * 60)
    print(response_low)

    print("\n" + "=" * 60)
    print("OUTPUT - TEMPERATURE 0.8")
    print("=" * 60)
    print(response_high)

    print("\n" + "=" * 60)
    print("OBSERVATION")
    print("=" * 60)

    print("""
Temperature 0.2:
- More deterministic
- More consistent between runs
- Usually follows the requested structure more closely
- Better suited for production code and structured outputs
- Less creative

Temperature 0.8:
- More variation in the response
- More creative implementation choices
- May provide alternative approaches
- Can introduce unnecessary complexity
- Less predictable and potentially less consistent
""")

    return response_low, response_high


def show_prompt_improvements():

    print("\n" + "=" * 70)
    print("THREE PROMPT IMPROVEMENTS")
    print("=" * 70)

    improvements = """

1. ROLE DEFINITION
------------------
Before:
"Write Python code for the application."

After:
"You are a senior Python developer experienced in building
production-ready AI applications."

Improvement:
Defining a clear role gives the model a specific perspective and
encourages it to produce more professional and maintainable code.


2. EXPLICIT TASK + REQUIREMENTS
-------------------------------
Before:
"Create the application."

After:
"Build the application using Python. Separate the logic into
functions, handle invalid user input, use configuration values
from Settings, and provide clear error handling."

Improvement:
Explicit requirements reduce ambiguity and make the generated code
more complete, predictable, and reliable.


3. OUTPUT FORMAT + CONSTRAINTS
------------------------------
Before:
"Return the code."

After:
"Return valid Python code in Markdown. Include imports, functions,
error handling, and a main execution flow. Do not include
unnecessary explanations inside the code."

Improvement:
Specifying the output format reduces incomplete or incorrectly
formatted responses and makes the generated code easier to test
and use directly.
"""

    print(improvements)


while True:

    print(MENU)

    choice = input("Choose Prompt Type: ").strip()

    if choice == "0":
        print("Exiting...")
        break

    elif choice == "1":
        response = few_shot_flow()

    elif choice == "2":
        response = structured_prompt_flow()

    elif choice == "3":

        final_prompt = input(
            "\nEnter prompt for temperature comparison:\n"
        )

        guardrails = Settings.SYSTEM_GUARDRAILS

        compare_temperatures(
            final_prompt,from utils.openai_client import ask_llm
from prompt_builder import zero_shot_to_few_shot, rewrite_prompt
from config import Settings


MARKDOWN_FORMAT = """
Return the response in valid Markdown.
"""


MENU = """
==============================

      Prompt Engineering

==============================

1. Zero-shot --> Few-shot Prompt

2. Prompt Structure
   (Role, Task, Context, Constraints, Output Format)

3. Compare Temperature
   (0.2 vs 0.8)

4. Show Prompt Improvements

5. Demonstrate Final Prompt + Application

0. Exit

"""


def few_shot_flow():

    instruction = "Translate English sentences into French."

    examples = [
        ("Hello", "Bonjour"),
        ("How are you?", "Comment allez-vous ?"),
        ("Thank you", "Merci")
    ]

    query = input("\nEnter sentence to translate:\n")

    prompt = zero_shot_to_few_shot(
        instruction,
        examples,
        query
    )

    print("\nConstructed Prompt")
    print("-------------------------------------")
    print(prompt)

    print("\nGenerating...\n")

    response = ask_llm(
        prompt,
        system_prompt=Settings.SYSTEM_GUARDRAILS,
        temperature=0.2
    )

    return response


def structured_prompt_flow():

    role = input("Enter Role:\n")
    task = input("\nEnter Task:\n")
    context = input("\nEnter Context:\n")
    constraints = input("\nEnter Constraints:\n")
    output_format = input("\nEnter Output Format:\n")

    final_prompt = rewrite_prompt(
        role,
        task,
        context,
        constraints,
        output_format
    )

    final_prompt += "\n\n" + MARKDOWN_FORMAT

    print("\nRewritten Prompt")
    print("-------------------------------------")
    print(final_prompt)

    print("\nGenerating...\n")

    response = ask_llm(
        final_prompt,
        system_prompt=Settings.SYSTEM_GUARDRAILS,
        temperature=0.2
    )

    return final_prompt, response


def compare_temperatures():

    prompt = input(
        "\nEnter the prompt to compare:\n"
    )

    guardrails = Settings.SYSTEM_GUARDRAILS

    response_02 = ask_llm(
        prompt,
        system_prompt=guardrails,
        temperature=0.2
    )

    response_08 = ask_llm(
        prompt,
        system_prompt=guardrails,
        temperature=0.8
    )

    print("\n" + "=" * 60)
    print("TEMPERATURE = 0.2")
    print("=" * 60)
    print(response_02)

    print("\n" + "=" * 60)
    print("TEMPERATURE = 0.8")
    print("=" * 60)
    print(response_08)

    print("\n" + "=" * 60)
    print("QUALITY / CREATIVITY OBSERVATION")
    print("=" * 60)

    print("""
Temperature 0.2:
- More deterministic
- More consistent
- Better for production code
- Better adherence to constraints
- Lower creativity

Temperature 0.8:
- More creative
- More variation
- More alternative solutions
- Higher chance of unnecessary complexity
- Less predictable

For reliable application/code generation, Temperature 0.2
is generally preferable.
""")


def show_prompt_improvements():

    print("""
============================================================
THREE PROMPT IMPROVEMENTS
============================================================

1. ROLE DEFINITION

Before:
"Write Python code."

After:
"You are a senior Python developer experienced in
production-ready AI applications."

Result:
The model produces more professional and maintainable code.


2. EXPLICIT REQUIREMENTS

Before:
"Create the application."

After:
"Build the application using Python. Separate logic into
functions, validate user input, use configuration values,
and include error handling."

Result:
The generated code becomes more complete and reliable.


3. OUTPUT FORMAT AND CONSTRAINTS

Before:
"Return the code."

After:
"Return valid Python code in Markdown. Include imports,
functions, error handling, and a main execution loop."

Result:
The output becomes more structured, easier to read,
and easier to test.
""")


def demonstrate_final_prompt():

    role = """
You are a senior Python developer specializing in reliable
AI-powered applications.
"""

    task = """
Build a Python prompt-engineering application that allows
users to generate few-shot prompts and structured prompts.
The application must send the generated prompt to an LLM
and display the response.
"""

    context = """
The project contains:
- ask_llm()
- Settings
- prompt_builder
- zero_shot_to_few_shot()
- rewrite_prompt()
"""

    constraints = """
- Use Python.
- Use reusable functions.
- Validate menu input.
- Handle invalid input gracefully.
- Use Settings.SYSTEM_GUARDRAILS.
- Support configurable temperature.
- Keep the code readable and maintainable.
"""

    output_format = """
Return complete Python code in valid Markdown.
Include imports, functions, and the main execution loop.
"""

    final_prompt = rewrite_prompt(
        role,
        task,
        context,
        constraints,
        output_format
    )

    final_prompt += "\n\n" + MARKDOWN_FORMAT

    print("\n" + "=" * 70)
    print("FINAL PROMPT")
    print("=" * 70)
    print(final_prompt)

    print("\n" + "=" * 70)
    print("GENERATED APPLICATION")
    print("=" * 70)

    response = ask_llm(
        final_prompt,
        system_prompt=Settings.SYSTEM_GUARDRAILS,
        temperature=0.2
    )

    print(response)


while True:

    print(MENU)

    choice = input("Choose Prompt Type: ").strip()

    if choice == "0":
        print("Exiting...")
        break

    elif choice == "1":
        response = few_shot_flow()

        print("\nModel Response")
        print("==============================")
        print(response)

    elif choice == "2":
        final_prompt, response = structured_prompt_flow()

        print("\nModel Response")
        print("==============================")
        print(response)

    elif choice == "3":
        compare_temperatures()

    elif choice == "4":
        show_prompt_improvements()

    elif choice == "5":
        demonstrate_final_prompt()

    else:
        print("\nInvalid choice. Please select 0-5.\n")
            guardrails
        )

    elif choice == "4":
        show_prompt_improvements()


    else:
        print("\nInvalid choice. Please select 0, 1, 2, 3, or 4.")
        continue

    print("\nModel Response")
    print("==============================")
    print(response)
    print()