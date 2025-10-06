from python_a2a import A2AServer, skill, agent, run_server, TaskStatus, TaskState
from tavily import TavilyClient
import os
import logging

from dotenv import load_dotenv
load_dotenv()
api_key = os.environ.get("TAVILY_API_KEY")


logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)

@agent(
    name="Tavily Search Agent",
    description="Performs internet search using Tavily API",
    version="1.0.0",
    url="https://yourdomain.com"
)
class TavilySearchAgent(A2AServer):
    """TavilySearchAgent class for performing web searches using the Tavily API.
    This agent class inherits from A2AServer and provides functionality to search the internet
    using Tavily's search API. It handles search requests and formats the results.
    Attributes:
        client (TavilyClient): Instance of TavilyClient initialized with API key for making requests
    Methods:
        search(query: str): 
            Performs a web search using the Tavily API and returns formatted results
        handle_task(task):
            Processes incoming tasks by extracting search queries and returning results
            Returns task with either completed results or input required status
    Example:
        agent = TavilySearchAgent()
        results = agent.search("machine learning basics")
    """


    def __init__(self, **kwargs):
        """
        Initialize the Tavily Agent.
        This class inherits from a parent class and initializes a Tavily API client.
        Parameters
        ----------
        **kwargs : dict
            Arbitrary keyword arguments passed to parent class
        Attributes
        ----------
        client : TavilyClient
            Initialized Tavily API client using provided API key
        """

        super().__init__(**kwargs)
        self.client = TavilyClient(api_key)

    @skill(
        name="Search Internet",
        description="Perform a web search using Tavily API",
        tags=["search", "internet", "tavily"],
        examples="Search 'must visit places in utah in may'"
    )
    def search(self, query: str):
        """
        Perform a search using the Tavily Search API and format the results.
        Args:
            query (str): The search query string to send to Tavily
        Returns:
            str: A formatted string containing search results with titles and URLs.
                If no results are found, returns "No search results found."
                If search fails, returns error message "Search failed: {error}"
        Raises:
            Exception: Logs any errors that occur during the API call to Tavily
        Example:
            >>> tavily_agent.search("artificial intelligence")
            Top results for 'artificial intelligence':
            - Title 1: http://url1.com
            - Title 2: http://url2.com
        """

        try:
            response = self.client.search(query=query)

            results = response.get("results", [])
            if not results:
                return "No search results found."

            summary = "\n".join(
                [f"- {r.get('title')}: {r.get('url')}" for r in results]
            )
            return f"Top results for '{query}':\n{summary}"

        except Exception as e:
            logging.error(f"Error during Tavily search: {e}")
            return f"Search failed: {e}"

    def handle_task(self, task):
        """
        Process and execute a search task based on the provided message content.
        This method handles the search task by extracting the search query from the task message,
        performing the search if a valid query exists, and updating the task status accordingly.
        Args:
            task: The task object containing message data and status information
                - message (dict): Contains the content with search text
                - artifacts (list): Will store search results
                - status (TaskStatus): Tracks task state
        Returns:
            task: The updated task object with either:
                - Completed status and search results in artifacts if query was valid
                - Input required status and prompt message if no query was provided
        Example:
            task = self.handle_task(search_task)
            if task.status.state == TaskState.COMPLETED:
                results = task.artifacts[0]['parts'][0]['text']
        """

        message_data = task.message or {}
        content = message_data.get("content", {})
        text = content.get("text", "") if isinstance(content, dict) else ""

        if text.strip():
            query = text.strip()
            result = self.search(query)
            task.artifacts = [{
                "parts": [{"type": "text", "text": result}]
            }]
            task.status = TaskStatus(state=TaskState.COMPLETED)
        else:
            task.status = TaskStatus(
                state=TaskState.INPUT_REQUIRED,
                message={"role": "agent", "content": {"type": "text", 
                         "text": "Please provide a search query."}}
            )
        return task


# if __name__ == "__main__":
#     agent = TavilySearchAgent(
#         google_a2a_compatible=True,
#         url="https://yourdomain.com"  # Replace with your actual URL
#     )
#     run_server(agent, port=8002, debug=True)