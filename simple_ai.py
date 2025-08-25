"""
A simple AI that can program.

This module contains the core logic for a simple AI that can generate Python code from a natural language prompt.
"""

def generate_code(prompt: str) -> str:
    """
    Generates Python code from a natural language prompt.

    This is a very simple implementation that only understands how to
    generate a function to add two numbers.

    Args:
        prompt: The natural language prompt.

    Returns:
        A string containing the generated Python code, or an error message.
    """
    if "add" in prompt.lower():
        return (
            "def add(a, b):\n"
            '    """Adds two numbers."""\n'
            "    return a + b"
        )
    return "I'm sorry, I don't understand how to do that yet."


def main():
    """
    The main function for the simple AI.
    """
    print("Hello! I am a simple AI that can program.")
    print("I can write a Python function to add two numbers.")
    print("Type 'quit' to exit.")

    while True:
        prompt = input("\n> ")
        if prompt.lower() == "quit":
            break

        code = generate_code(prompt)
        print("\n--- Generated Code ---")
        print(code)
        print("----------------------")


if __name__ == "__main__":
    main()
