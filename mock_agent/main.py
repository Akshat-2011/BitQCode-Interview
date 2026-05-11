from mock_llm_call import mock_llm
from tools.web_search import web_search
from tools.write_file import write_file
from tools.read_file import read_file
import json

messages = []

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

logs = []



def run_agent(task: str) -> list[dict]:
    messages.append({"role": "user", "content": task, "type": "user_message"})
    print(messages)
    for i in range(1,11):
        new_message = mock_llm(messages, TOOLS, logs, i)
        messages.append(new_message)
        # print(messages)

    # return messages


if __name__ == "__main__":
    run_agent("What's the weather in NYC? Save it to a file.")

# events = run_agent("What's the weather in NYC? Save it to a file.")
# print(json.dumps(events, indent=2))
