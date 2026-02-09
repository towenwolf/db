# This is the parser for the database front end.
# The parser takes the tokens from the tokenizer and understands the structure of the SQL query.
# It builds a tree-like structure called an Abstract Syntax Tree (AST).
# For example, for "SELECT * FROM table", it might create a structure representing a SELECT statement.

# This is a very simple parser. It only handles basic SELECT statements.
# In a real database, it would handle complex queries, joins, etc.

class ASTNode:
    """
    A simple class to represent a node in the AST.
    For now, it just has a type and some data.
    """
    def __init__(self, node_type, data=None):
        self.node_type = node_type  # e.g., "select", "from"
        self.data = data  # e.g., the table name or columns

def parse(tokens):
    """
    This function takes a list of tokens and returns an AST.

    Parameters:
    tokens (list): List of strings from the tokenizer.

    Returns:
    ASTNode: The root of the AST, or None if parsing fails.
    """
    # Very simple parser: assume tokens are ["SELECT", "*", "FROM", table_name]
    if len(tokens) >= 4 and tokens[0].upper() == "SELECT" and tokens[2].upper() == "FROM":
        # Create a SELECT node
        select_node = ASTNode("select", {"columns": tokens[1], "table": tokens[3]})
        return select_node
    else:
        # For now, if it doesn't match, return None
        return None

# Example usage:
# tokens = ["SELECT", "*", "FROM", "users"]
# ast = parse(tokens)
# ast.node_type will be "select", ast.data will be {"columns": "*", "table": "users"}

# That's it for now. This is just the start. Next, we'll build the code generator.