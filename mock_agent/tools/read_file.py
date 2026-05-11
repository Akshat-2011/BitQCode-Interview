
def read_file(path: str) -> str:
    """Read contents of a local file

    Args:
        path: Path to the file 
    """
    with open(path, "r") as file:
        content = file.read()
        return {"role": "assistant", "content": content,"type": "tool_result", "name": "read_file"}