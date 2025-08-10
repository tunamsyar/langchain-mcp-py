# Weather tool
def weather_tool(city: str) -> str:
  fake_data = {
    "Tokyo": "29 Cloudy",
    "New York": "21 Light Rain",
    "London": "16 Misty"
  }
  return fake_data.get(city, f"Weather data not available for {city}")

# News tool
def news_tool(topic: str) -> str:
  fake_news = {
    "terminator": "AI invents terminator bots",
    "sports": "Tom brady retires"
  }

  return fake_news.get(topic, f"No news available for {topic}")

# Math tool
def math_tool(expression: str) -> str:
  try:
      return str(eval(expression))  # ⚠️ eval is unsafe in prod — replace later
  except:
      return "Invalid math expression."
