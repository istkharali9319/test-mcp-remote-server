
from fastmcp import FastMCP
import random
import json
import math

# Create FastMCP server
mcp = FastMCP("Simple Calculator Server")


# 1. Addition
@mcp.tool
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


# 2. Subtraction
@mcp.tool
def subtract(a: float, b: float) -> float:
    """Subtract second number from first number."""
    return a - b


# 3. Multiplication
@mcp.tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


# 4. Division
@mcp.tool
def divide(a: float, b: float) -> float:
    """Divide first number by second number."""
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b


# 5. Modulus
@mcp.tool
def modulus(a: float, b: float) -> float:
    """Return the remainder after division."""
    if b == 0:
        raise ValueError("Modulus by zero is not allowed.")
    return a % b


# 6. Power
@mcp.tool
def power(a: float, b: float) -> float:
    """Calculate a raised to the power of b."""
    return a ** b


# 7. Square Root
@mcp.tool
def square_root(number: float) -> float:
    """Calculate the square root of a number."""
    if number < 0:
        raise ValueError("Cannot calculate square root of a negative number.")
    return math.sqrt(number)


# 8. Absolute Value
@mcp.tool
def absolute(number: float) -> float:
    """Return the absolute value of a number."""
    return abs(number)


# 9. Random Number
@mcp.tool
def random_number(
    min_val: int = 1,
    max_val: int = 100
) -> int:
    """Generate a random integer within a given range."""
    if min_val > max_val:
        raise ValueError("Minimum value cannot exceed maximum value.")
    return random.randint(min_val, max_val)


# 10. Percentage
@mcp.tool
def percentage(value: float, total: float) -> float:
    """Calculate what percentage value is of total."""
    if total == 0:
        raise ValueError("Total cannot be zero.")
    return (value / total) * 100


# 11. Average
@mcp.tool
def average(numbers: list[float]) -> float:
    """Calculate the average of a list of numbers."""
    if not numbers:
        raise ValueError("Numbers list cannot be empty.")
    return sum(numbers) / len(numbers)


# 12. Server Information Resource
@mcp.resource("info://server")
def server_info() -> str:
    """Get information about this MCP server."""

    info = {
        "name": "Simple Calculator Server",
        "version": "2.0.0",
        "description": "MCP server providing mathematical operations",
        "tools": [
            "add",
            "subtract",
            "multiply",
            "divide",
            "modulus",
            "power",
            "square_root",
            "absolute",
            "random_number",
            "percentage",
            "average"
        ],
        "author": "Your Name"
    }

    return json.dumps(info, indent=2)


# Start MCP Server
if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000
    )
