# This is the code generator for the database front end.
# The code generator takes the AST from the parser and generates bytecode.
# Bytecode is instructions for the virtual machine in the back end.
# For example, for a SELECT query, it might generate instructions to scan the table.

# This is a very simple code generator. It just creates dummy bytecode.
# In a real database, it would generate actual VM instructions.

def generate_code(ast):
    """
    This function takes an AST and returns bytecode.

    Parameters:
    ast (ASTNode): The root of the AST.

    Returns:
    list: A list of bytecode instructions (strings for now).
    """
    if ast and ast.node_type == "select":
        # Dummy bytecode: just some instructions
        bytecode = [
            "SCAN_TABLE " + ast.data["table"],  # Scan the table
            "RETURN_ROWS"  # Return the rows
        ]
        return bytecode
    else:
        return []

# Example usage:
# ast = ASTNode("select", {"columns": "*", "table": "users"})
# code = generate_code(ast)
# code will be ["SCAN_TABLE users", "RETURN_ROWS"]

# That's it for now. This is just the start. Next, we'll connect it to the back end.