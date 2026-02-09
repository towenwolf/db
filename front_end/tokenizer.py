# This is the tokenizer for the database front end.
# The tokenizer takes a SQL query string and breaks it into small pieces called tokens.
# Tokens are like words or symbols that the parser can understand.
# For example, "SELECT * FROM table" becomes ["SELECT", "*", "FROM", "table"]

# This is a very simple tokenizer. It just splits on spaces.
# In a real database, it would handle keywords, operators, etc.

def tokenize(query):
    """
    This function takes a SQL query as a string and returns a list of tokens.

    Parameters:
    query (str): The SQL query to tokenize.

    Returns:
    list: A list of strings, each being a token.
    """
    # Remove extra spaces and split the query into tokens
    # This is dummy simple: just split on spaces
    tokens = query.split()  # split() splits on whitespace
    return tokens

# Example usage:
# If you call tokenize("SELECT * FROM users"), it returns ["SELECT", "*", "FROM", "users"]

# That's it for now. This is just the start. Next, we'll build the parser.