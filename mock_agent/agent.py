from langchain_community.chat_models import FakeMessagesListChatModel
from langchain_core.messages import AIMessage
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate

from tools.web_search import web_search
from tools.write_file import write_file
from tools.read_file import read_file


tools = [web_search, write_file, read_file]

responses = 