from langchain.tools import tool

class CalculatorTools():

    @tool("Make a calculation")
    def calculate(operation):
        """Useful to perform any mathematical calculations, like sum, subtraction, multiplication, division, etc.
           The input to this tool should be a mathematical expression, a couple examples are '200*7' or '500/25*10' 
        """
        try:
            return eval(operation)
        except SyntaxError:
            return "error : Invalid syntax in mathematical expression"