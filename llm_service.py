from config.config_manager import ConfigManager

CONFIG = ConfigManager().config
OPENAI_API_KEY = CONFIG.get('OPENAI_API_KEY')


def get_llm_model(request, use_case, llm_data):
    llm_model = llm_data.get('llm_model')
    if llm_model:
        return llm_model
    return 'gpt-4'  # default model


def get_response_from_llm(request, prompt, llm_model=None):
    # Placeholder function to simulate interaction with an LLM
    return f"Response to '{prompt}' using API key {OPENAI_API_KEY}"


