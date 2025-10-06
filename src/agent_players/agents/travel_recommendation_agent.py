from python_a2a import A2AServer, skill, agent, run_server, TaskStatus, TaskState
from python_a2a.langchain import to_a2a_server
from langchain_ollama.llms import OllamaLLM



@agent(
    name="Recommendation Agent",
    description="Provide the recommendation must-see places based on weather, travel dates and activities",
    version="1.0.0",
    url="https://yourdomain.com"
)
class RecommendationAgent(A2AServer):
    """A travel recommendation agent that provides suggestions based on weather and activities.
    This agent inherits from A2AServer and uses the Ollama language model to generate
    travel recommendations based on weather conditions, travel dates, and desired activities.
    Attributes:
        None
    Methods:
        get_llm(): Returns an instance of OllamaLLM with the llama2 model
        get_recommendations(weather, travel_dates, activities): Generates travel recommendations
    Example:
        agent = RecommendationAgent()
        recommendations = agent.get_recommendations(
            weather="sunny and warm",
            travel_dates="2024-01-01",
            activities="hiking, sightseeing"
    """

    def get_llm(self):
        llm = OllamaLLM(model="llama2")
        return llm
    
    @skill(
        name="Get Recommendations",
        description="Get travel recommendations based on weather, travel dates and activities",
        tags=["travel", "recommendation"],
        examples="I am a recommendation agent for getting travel recommendations"
    )
    def get_recommendations(self, weather, travel_dates, activities):
        prompt = (
            f"You are a travel assistant. Based on the weather forecast result '{weather}' "
            f"and the recommendations [{activities}], suggest me a few must-see attractions "
            f"on date {travel_dates}."
        )
        try:
            llm = self.get_llm()
            response = llm.invoke(prompt)
            return response
        except Exception as e:
            return f"Error generating recommendations: {e}"