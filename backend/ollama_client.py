import requests

OLLAMA_API_URL = "http://localhost:11434/api/generate"

def generate_blog(title, keywords, num_words, num_images, model="mistral"):
    """
    Send request to local Ollama model and generate SEO blog.
    """
    prompt_template = open("prompts/blog_prompt.txt").read()
    prompt = prompt_template.format(
        title=title,
        keywords=keywords,
        num_words=num_words,
        num_images=num_images,
    )

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload)
        response.raise_for_status()
        data = response.json()
        return data.get("response", "Error: No response from Ollama model.")
    except Exception as e:
        return f"Error connecting to Ollama: {e}"
