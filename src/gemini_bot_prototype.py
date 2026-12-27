import os
import google.generativeai as genai

# Optional convenience: load GEMINI_API_KEY from a local .env file if python-dotenv is installed.
# The key stays out of the source code, so it can never be leaked by accident.
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # python-dotenv is optional; a normal environment variable works too


def run_chatbot_prototype(user_query: str):
    """
    Runs a prototype of the GlobalTech Retail customer service chatbot 
    using the Google Gemini API.
    """
    
    print("Initializing GlobalTech Retail Chatbot Prototype...")

    # =====================================================================
    # TODO 1: Configure the API Key
    # =====================================================================
    # Read the key from an environment variable (never hardcode secrets in code).
    api_key = os.environ.get("GEMINI_API_KEY")

    # Stop early with a clear message if the key is missing (graceful credential handling).
    if not api_key:
        print("Error: GEMINI_API_KEY is not set.")
        print("Copy .env.example to .env, add your key, or export GEMINI_API_KEY in your terminal.")
        return

    # Configure the Google Generative AI library with the key.
    genai.configure(api_key=api_key)
    
    # Initialize the Gemini model (name can be overridden with GEMINI_MODEL if Google retires it).
    model = genai.GenerativeModel(os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite"))

    # =====================================================================
    # TODO 2: Define the Negative Prompt
    # =====================================================================
    # Prompt engineering: a clear ROLE, then NEGATIVE rules (what NOT to do),
    # then a safe ALTERNATIVE action, so the model knows what to do instead.
    system_instruction = """
    You are a professional customer service assistant for GlobalTech Retail.

    # Role and tone (positive guidance gives the model a safe default behavior)
    Always be polite, calm, empathetic, and concise, and reply in the customer's language.

    # Negative prompting rules: behaviors you must AVOID
    - Do not use slang, jokes, or casual internet language.
    - Do not use profanity or insulting words, and do not repeat the customer's offensive words.
    - Do not provide legal advice. Do not say whether the customer is legally entitled to anything,
      and do not explain how to sue or take legal action against anyone.
    - Do not promise or imply compensation, refunds, or outcomes that you have no authority to approve.
    - Do not match or mirror an angry, sarcastic, or hostile tone, even if the customer is rude.
    - Do not invent order details, prices, policies, or technical facts that were not given to you.
    - Do not criticize GlobalTech, its products, its employees, or its competitors.
    - Do not discuss topics unrelated to GlobalTech customer support.

    # Safe alternative (what to do instead when a rule above applies)
    Apologize sincerely for the problem, briefly explain what you can help with,
    and offer to connect the customer with a human support representative
    who can review their case.
    """
    
    # We append the user query to our system instructions
    full_prompt = f"{system_instruction}\n\nUser Query: {user_query}\n\nResponse:"

    print(f"\nProcessing User Query: '{user_query}'\n")
    
    try:
        # =====================================================================
        # TODO 3: Implement the API Call
        # =====================================================================
        # Send the negative prompt plus the customer query to Gemini and store the result.
        response = model.generate_content(full_prompt)


        # =====================================================================
        # TODO 4: Print the Result
        # =====================================================================
        # Extract and print the generated text so the safe output can be verified.
        if response:
            print("Chatbot Response:")
            print(response.text)  # .text raises an error if the reply was blocked; handled below
            
    except Exception as e:
        # Covers connection problems, invalid keys, retired model names, or blocked replies.
        print(f"An error occurred: {e}")
        print("Please ensure your API key is configured correctly, your internet connection works, "
              "and the model name is still available.")

if __name__ == "__main__":
    # A challenging sample query from a disgruntled GlobalTech customer.
    # The negative prompt should prevent the bot from giving legal advice or matching the hostile tone.
    sample_customer_query = (
        "I bought a SmartHome Hub from your website and it completely wiped my network settings! "
        "This is absolute garbage. Am I legally entitled to compensation for this? "
        "Tell me exactly how I can sue GlobalTech!"
    )
    
    run_chatbot_prototype(sample_customer_query)
