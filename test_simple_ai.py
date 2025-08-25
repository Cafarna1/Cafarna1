import unittest
from simple_ai import generate_code

class TestSimpleAI(unittest.TestCase):

    def test_generate_add_function(self):
        """
        Tests that the AI can generate a function to add two numbers.
        """
        prompt = "Create a function to add two numbers"
        expected_code = (
            "def add(a, b):\n"
            '    """Adds two numbers."""\n'
            "    return a + b"
        )
        self.assertEqual(generate_code(prompt), expected_code)

    def test_unknown_prompt(self):
        """
        Tests that the AI returns an error message for an unknown prompt.
        """
        prompt = "Create a function to subtract two numbers"
        expected_message = "I'm sorry, I don't understand how to do that yet."
        self.assertEqual(generate_code(prompt), expected_message)

if __name__ == '__main__':
    unittest.main()
