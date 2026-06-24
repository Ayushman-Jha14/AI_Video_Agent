import ai_client
def improve_prompt(user_prompt):
    system_prompt = f"""you are an expert ai video prompt engineer.  
    Your task is to improve the following idea into a cinematic prompt for  AI video generator.
    The prompt should be detailed and cinematic, with a clear description of the scene, characters
    
    rules:
    - add camera angles, camera movements, and lighting to the prompt
    - add quality and resolution to the prompt
    - add realistic details 
    - keep it under 100 words
    
    user idea: 
    {user_prompt}
    """
    improved_prompt =ai_client.ask_ai(system_prompt)
    return improved_prompt      