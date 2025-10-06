import inspect
import logging
import sys
from agent_players.agents import *

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)

class AgentFactory:
    """Factory class for creating and managing different types of agents."""
    
    _registry = {}

    def __init__(self):
        logging.info("Registering all agent types...")
        AgentFactory.register_all()
        logging.info("Registered agent types: %s", AgentFactory.get_registered_types())        

    @classmethod
    def register(cls, agent_type: str, agent_class):
        """Register a new agent type with its corresponding class."""
        cls._registry[agent_type] = agent_class

    @classmethod
    def create(cls, agent_type: str, *args, **kwargs):
        """Create a new agent instance of the specified type."""
        if agent_type not in cls._registry:
            raise ValueError(f"Unknown agent type: {agent_type}")
        
        agent_class = cls._registry[agent_type]
        return agent_class(*args, **kwargs)

    @classmethod
    def get_registered_types(cls):
        """Get a list of all registered agent types."""
        return list(cls._registry.keys())
    
    @classmethod
    def register_all(cls):
        """Automatically register all agent classes from the agents module."""
        # Get all members from the agents module
        for name, obj in inspect.getmembers(sys.modules['agent_players.agents']):
            if inspect.isclass(obj) and name.endswith('Agent'):
                agent_type = name[:-5].lower()  # Remove 'Agent' suffix and convert to lowercase
                cls.register(agent_type, obj)

