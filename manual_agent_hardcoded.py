from dotenv import load_dotenv
load_dotenv()
from langchain_mistralai import ChatMistralAI
from langchain.tools import tool 
from langchain_core.messages import HumanMessage, ToolMessage
from tavily import TavilyClient
from rich import print
import os 
import requests 


# Weather tool 
@tool
def get_weather(city : str) -> str:
  """Get current weather of a city"""

  api_key = os.getenv("OPENWEATHER_API_KEY")
  url = f"http://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={api_key}&units=metric"

  response = requests.get(url)
  data = response.json()

  if str(data.get("cod")) != "200":
    return f"Error: {data.get('message', 'Could not fetch weather')}"
  
  temp = data["main"]["temp"]
  desc = data["weather"][0]["description"]

  return f"Weather in {city}: {desc}, {temp} C"


# Tavily tool(news search)

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool 
def get_news(city : str) -> str:
  """Get the latest news about the city"""

  response = tavily_client.search(
    query=f"latest news in {city}",
    search_depth="advanced",
    max_results=3
  )

  results = response.get("results", [])

  if not results:
    return f"No News found for {city}"
  
  news_list = []

  for r in results:
    title = r.get("title", "No title")
    url = r.get("url", "")
    snippet = r.get("content", "")

    news_list.append(
      f"-{title}\n url: {url}\n News:{snippet[:500]}"
    )

  return f"latest news in {city}:\n\n" + "\n\n".join(news_list)


llm = ChatMistralAI(model = "mistral-small-2506")

tools = {
  "get_weather" : get_weather,
  "get_news" : get_news
}

llm_with_tool = llm.bind_tools([get_weather, get_news])

#Agent LOOP

messages = []

print("City intelligence system")
print("type Exit to quit")

while True:
  user_input = input("You : ")
  if user_input.lower() == "exit":
    break 
  messages.append(HumanMessage(content = user_input))

  while True:
    result = llm_with_tool.invoke(messages)

    messages.append(result) 

    # if tools are required
    if result.tool_calls:

      for tool_call in result.tool_calls:
        tool_name = tool_call["name"]

        #(HITL)Human in the loop

        confirm = input(f"\n Agent wants to call '{tool_name}'. Approve? (yes/no)")

        if confirm.lower() != "yes":
          print("Tool call denied\n")
          break 

        #Execute tool
        tool_result = tools[tool_name].invoke(tool_call)

        #ToolMessage in messages
        messages.append(
          ToolMessage(
            content=tool_result,
            tool_call_id = tool_call['id']
          )
        )

      continue

    #final answer
    else:
      print("\n Final Answer: \n")
      print(result.content)
      print("\n" + "="*50 + "\n")
      break