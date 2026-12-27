import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("AI Calling Assistant")


@mcp.tool()
def filter_contacts(
    contacts: list,
    field: str,
    operator: str,
    value: float
):
    """Filter contacts using user-defined conditions."""

    operations = {
        ">": lambda a, b: a > b,
        "<": lambda a, b: a < b,
        ">=": lambda a, b: a >= b,
        "<=": lambda a, b: a <= b,
        "==": lambda a, b: a == b,
        "!=": lambda a, b: a != b
    }

    if operator not in operations:
        return {"error": "Invalid condition"}

    result = []

    for person in contacts:
        try:
            amount = float(person.get(field, 0))
            if operations[operator](amount, value):
                result.append(person)
        except (ValueError, TypeError):
            continue

    return result


@mcp.tool()
def prepare_call(name: str, purpose: str, details: str):
    """Prepare a Hindi calling conversation."""

    return {
        "name": name,
        "purpose": purpose,
        "conversation": f"नमस्ते {name} जी। {details}",
        "status": "कॉल की अनुमति और कॉलिंग सेवा बाकी है।"
    }


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=port
    )
