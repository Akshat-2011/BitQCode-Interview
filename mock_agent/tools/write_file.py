
def write_file(path: str, content:str) -> str:
    """Write contents to path

    Args:
        path: Path to the file to write to
        content: Content to be written to the file
    """
    with open(path, "w") as file:
        file.write(content)
    return {"role": "assistant", "content": "File written","type": "tool_result", "name": "write_file"}