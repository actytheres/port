import requests
from datetime import date

def get_weather(city="Thiruvananthapuram"):
    """Fetch today's weather as a one-line text summary."""
    url = f"https://wttr.in/{city}?format=3"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text.strip()  # Cleans up surrounding blank spacing
    except Exception as e:
        return f"Weather unavailable ({e})"
    
def get_quote():
    """Fetch a random motivational quote from ZenQuotes."""
    url = "https://zenquotes.io/api/random"
    try:
        # Step 1: Send the web request with a 10-second timeout safety net
        response = requests.get(url, timeout=10)
        
        # Step 2: Raise an error if the server failed (e.g., 404 or 500 errors)
        response.raise_for_status()
        
        # Step 3: Parse the incoming raw JSON text into a Python list/dict
        data = response.json()
        
        # Extract the quote text ("q") and author ("a") from the first list item
        quote_text = data[0]["q"]
        author = data[0]["a"]
        
        return f'"{quote_text}" — {author}'
        
    except Exception as e:
        # Graceful fallback: keeps the bot running even if the API goes down
        return f"Quote unavailable ({e})"
def build_summary():
    """Assemble the full daily summary from all data sources."""
    today = date.today().strftime("%A, %d %B %Y")
    weather = get_weather()
    quote = get_quote()
    
    summary = f"""=================================
PULSE - Daily Summary
{today}
=================================

WEATHER
  {weather}

TODAY'S QUOTE
  {quote}

================================="""
    
    return summary
def run():
    """Orchestrate the bot: build the summary, print it, and save to a file."""
    # 1. Generate the fully formatted text block
    content = build_summary()
    
    # 2. Print it out directly inside your terminal screen
    print(content)
    
    # 3. Write and save the file to your folder permanently
    with open("daily_summary.txt", "w", encoding="utf-8") as f:
        f.write(content)

# The __main__ guard - ensures this only fires when you execute bot.py directly
if __name__ == "__main__":
    run()
