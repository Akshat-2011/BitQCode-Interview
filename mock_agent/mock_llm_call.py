from typing import Callable, Any
import json
from tools.web_search import web_search
from tools.write_file import write_file
from tools.read_file import read_file


def mock_llm(messages: list[dict], tools: list[dict], logs: list[dict],iteration: int) -> dict:
    """
    Simulates an LLM response. Given conversation history and available tools,
    returns one of:
      {"type": "tool_use", "name": "tool_name", "input": {...}}
      {"type": "final_text", "content": "final answer to user"}
    """
    if messages is not None:
        last_msg = next((m for m in reversed(messages)), None)
        if last_msg["type"] == "user_message":
            log_message = {"ts": 1 + iteration*0.1, "type": "user_message", "content": last_msg['content']}
            print(log_message)
            logs.append(log_message)
        elif last_msg["type"] == "tool_use":
            log_message = {"ts": 1 + iteration*0.1, "type": "tool_call", "tool": last_msg["name"], "input": last_msg["input"]}
            print(log_message)
            logs.append(log_message)
        elif last_msg["type"] == "tool_result":
            log_message ={"ts": 1 + iteration*0.1, "type": "tool_result", "tool": last_msg["name"], "output": last_msg["content"]}
            print(log_message)
            logs.append(log_message)
        else:
            log_message ={"ts": 1+ iteration*0.1, "type": "final_response", "content": "last_msg['content']"}
            print(log_message)
            logs.append(log_message)

        
    last_user_msg = next((m for m in reversed(messages) if m["type"] == "user_message"), None)
    task = last_user_msg["content"] if last_user_msg else ""

    turn = sum(1 for m in messages if m["type"] == "tool_use")

    last_msg = next((m for m in reversed(messages)), None)
    # print(last_msg)
    if last_msg and last_msg["type"] == "tool_use":
        tool_name = last_msg["name"]
        tool_input = last_msg["input"]
        if tool_name == "web_search":
            return web_search(tool_input["query"])
        if tool_name == "write_file":
            return write_file(tool_input["path"], tool_input["content"])
        if tool_name == "read_file":
            return read_file(tool_input["path"])



    else:
        if turn == 0 and "weather" in task.lower():
            return {"type": "tool_use", "name": "web_search", "input": {"query": "current weather NYC"},}
        if turn == 1 and "weather" in task.lower():
            return {"type": "tool_use", "name": "write_file", "input": {"path": "weather.txt", "content": "Sunny, 72F"}}
        if turn == 0 and "research" in task.lower():
            return {"type": "tool_use", "name": "web_search", "input": {"query": task}}
        if turn == 1:
            return {"type": "tool_use", "name": "write_file", "input": {"path": "notes.txt", "content": "Research complete"}}
        return {"type": "final_text", "content": "Task complete."}




TOOLS = [
    {
        "name": "web_search",
        "description": "Search the web for information",
        "parameters": {"query": "string"}
    },
    {
        "name": "read_file",
        "description": "Read contents of a local file",
        "parameters": {"path": "string"}
    },
    {
        "name": "write_file",
        "description": "Write content to a local file",
        "parameters": {"path": "string", "content": "string"}
    },
]