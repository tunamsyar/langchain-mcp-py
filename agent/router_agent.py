import json
from langchain.prompts import ChatPromptTemplate
from .tools import weather_tool, news_tool, math_tool
from .llm import get_llm

router_prompt = ChatPromptTemplate.from_template("""
You are a routing assistant for a tool-based system.

Available tools:
1. WeatherTool — input: city name (string)
2. NewsTool — input: topic (string)
3. MathTool — input: math expression (string)

User query: {query}

Decide which tool should be used and extract only the input text for it.
Respond ONLY in valid JSON with the following format:
{{
    "tool": "<tool_name>",
    "input": "<tool_input>"
}}
""")

llm = get_llm()

def route_query(query: str):
  prompt = router_prompt.format_messages(query= query)

  response = llm(prompt)

  try:
    decision = json.loads(response.content)
  except json.JSONDecodeError:
      return f"Error: could not parse LLM output: {response.content}"

  tool_name = decision.get("tool")
  tool_input = decision.get("input")

  if tool_name == "WeatherTool":
      return weather_tool(tool_input)
  elif tool_name == "NewsTool":
      return news_tool(tool_input)
  elif tool_name == "MathTool":
      return math_tool(tool_input)
  else:
      return f"Unknown tool: {tool_name}"


