


def get_prompt(request, use_case, prompt_data):
    prompt = prompt_data.get('prompt')
    if prompt:
        return prompt
    return 'Default prompt for the given use case.'  # default prompt