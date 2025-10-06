from python_a2a import A2AServer, skill, agent, run_server, TaskStatus, TaskState

import os
import requests
import logging

from dotenv import load_dotenv
load_dotenv()
api_key = os.environ.get("OPENWEATHER_API_KEY")

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)


@agent(
    name="Weather Agent",
    description="Provides weather information",
    version="1.0.0",
    url="https://zzz.example.com"
)
class WeatherAgent(A2AServer):
    """Weather Agent for fetching current weather information from OpenWeather API.
    This agent inherits from A2AServer and provides weather forecasting capabilities
    by interfacing with the OpenWeatherMap API. It can process natural language
    requests for weather information and return formatted responses.
    Attributes:
        None
    Methods:
        get_weather(location): Fetches current weather for a given location
        handle_task(task): Processes incoming weather-related requests
    Skills:
        - Get Weather: Returns current weather conditions for a specified location
    Example:
        >>> agent = WeatherAgent()
        >>> agent.get_weather("London")
        "The weather in London is cloudy with a temperature of 65°F."
    Note:
        Requires a valid OpenWeatherMap API key to be set in the environment
        for successful operation.
    """
    
    @skill(
        name="Get Weather",
        description="Get current weather for a location",
        tags=["weather", "forecast"],
        examples="I am a weather agent for getting weather forecast from Open weather"
    )
    def get_weather(self, location):
        """
        Retrieves current weather information for a specified location using OpenWeatherMap API.
        Args:
            location (str): Name of the city or location to get weather for.
        Returns:
            str: A formatted string containing the weather information including:
                 - City name
                 - Weather description 
                 - Temperature in Fahrenheit
                 If there's an error, returns an error message indicating the issue:
                 - "Weather service not available (missing API key)" if API key is missing
                 - Error message from the API request if request fails
                 - "Could not parse weather data" if response parsing fails
        Raises:
            requests.RequestException: If there's an error making the API request
            KeyError: If the expected data is missing from the API response
            TypeError: If the API response is not in the expected format
        Example:
            >>> get_weather("London")
            "The weather in London is partly cloudy with a temperature of 72°F."
        """

        if not api_key:
            return "Weather service not available (missing API key)."
        
        try:
            url = (
                f"https://api.openweathermap.org/data/2.5/weather?"
                f"q={location}&units=imperial&appid={api_key}"
            )
            logging.debug(f"Request URL: {url}")  # Log the full request URL

            response = requests.get(url, timeout=5)
            response.raise_for_status()
            logging.debug(f"Response Status Code: {response.status_code}")  # Log status code
            logging.debug(f"Response Text: {response.text}")  # Log raw response text
            
            data = response.json()
            
            temp = data["main"]["temp"]
            description = data["weather"][0]["description"]
            city_name = data["name"]

            logging.debug(f"Parsed Data: Temp = {temp}, Description = {description}, City = {city_name}")
            
            return f"The weather in {city_name} is {description} with a temperature of {temp}°F."
        
        except requests.RequestException as e:
            return f"Error fetching weather: {e}"
        except (KeyError, TypeError):
            return "Could not parse weather data."
    
    def handle_task(self, task):
        """
        Handles weather-related tasks by processing user messages and generating appropriate responses.
        This method parses incoming messages for weather queries, extracts location information,
        and returns weather data for the specified location. If the message doesn't contain a
        valid weather query, it prompts the user for more specific input.
        Args:
            task: A Task object containing the message and other relevant data.
                Expected to have attributes:
                - message (dict): Contains message data with content
                - artifacts (list): For storing response data
                - status (TaskStatus): For tracking task state
        Returns:
            task: The modified Task object with:
                - Weather information in task.artifacts if successful
                - Input prompt in task.status if clarification needed
                - Updated task status (COMPLETED or INPUT_REQUIRED)
        Example:
            For message "What's the weather in London?":
            - Extracts "London" as location
            - Returns weather data for London
            - Sets task status to COMPLETED
            For invalid queries:
            - Sets status to INPUT_REQUIRED
            - Requests specific location
        """

        # Extract location from message
        message_data = task.message or {}
        content = message_data.get("content", {})
        text = content.get("text", "") if isinstance(content, dict) else ""
        
        if "weather" in text.lower() and "in" in text.lower():
            location = text.split("in", 1)[1].strip().rstrip("?.")
            
            # Get weather and create response
            weather_text = self.get_weather(location)
            task.artifacts = [{
                "parts": [{"type": "text", "text": weather_text}]
            }]
            task.status = TaskStatus(state=TaskState.COMPLETED)
        else:
            task.status = TaskStatus(
                state=TaskState.INPUT_REQUIRED,
                message={"role": "agent", "content": {"type": "text", 
                         "text": "Please ask about weather in a specific location."}}
            )
        return task

# Run the server
# if __name__ == "__main__":
#     agent = WeatherAgent(google_a2a_compatible=True, url="https://zzz.example.com")
#     run_server(agent, port=8001, debug=True)