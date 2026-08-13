from pathlib import Path
#from prompts.output_formats import FORMAT_INSTRUCTIONS

#Convert the prompt from zero-shot to few-shot by providing one example of the expected code style.

def zero_shot_to_few_shot(task_instruction, examples, user_input):
    """
    Convert a zero-shot prompt into a few-shot prompt.

    Args:
        task_instruction (str): The original instruction.
        examples (list): List of (input, output) tuples.
        user_input (str): The new input.

    Returns:
        str: Few-shot prompt.
    """
    prompt = task_instruction.strip() + "\n\n"

    for i, (inp, out) in enumerate(examples, 1):
        prompt += f"Example {i}:\n"
        prompt += f"Input: {inp}\n"
        prompt += f"Output: {out}\n\n"

    prompt += f"Now complete the following:\n"
    prompt += f"Input: {user_input}\n"
    prompt += "Output:"

    return prompt


#Rewrite the prompt using Role, Task, Context, Constraints, and Output Format.
def rewrite_prompt(role, task, context, constraints, output_format):
    """
    Creates a structured prompt using Role, Task, Context, Constraints,
    and Output Format.
    """

    prompt = f"""
Role:
{role}

Task:
{task}

Context:
{context}

Constraints:
{constraints}

Output Format:
{output_format}
"""

    return prompt.strip()


#return the response in Markdown with separate sections for folder structure, code, and execution steps.
#   @staticmethod
#    def build_analysis_prompt(data) -> str:
#        """Injects user inputs into the prompt framework template."""

#        format_inst = FORMAT_INSTRUCTIONS[data.output_format].format(
#            employee_name=data.employee_name,
#            department=data.department,
#            priority=data.priority,
#        )

 