import os
import argparse
import sys

from config import MAX_ITERS
from functions.call_function import call_function, available_functions
from prompts import system_prompt
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Gemini API Key could not be found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="AI agent contents")
    parser.add_argument("user_contents_prompt", type=str, help="User prompt for chatbot contents")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user",
                              parts=[types.Part(text=args.user_contents_prompt)])]
    if args.verbose:
        print(f"User content prompt: {args.user_contents_prompt}\n")

    for _ in range(MAX_ITERS):
        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response")
                print(final_response)
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")
    
    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1)

def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),
    )

    usage = response.usage_metadata
    if not usage:
        raise RuntimeError("API request failed")

    if verbose:
        print("Prompt tokens: ", usage.prompt_token_count)
        print("Response tokens: ", usage.candidates_token_count)

    if response.candidates:
        for candidate in response.candidates:
            if candidate.content:
                messages.append(candidate.content)

    if not response.function_calls:
        return response.text

    function_result_parts = []
    for function_call in response.function_calls:
        function_call_result = call_function(function_call, verbose)

        parts = getattr(function_call_result, "parts", None)
        if not parts:
            raise Exception("Function call result has no parts (None or empty).")

        part0 = parts[0]
        fr = getattr(part0, "function_response", None)
        if fr is None:
            raise Exception("parts[0].function_response is None.")

        resp = getattr(fr, "response", None)
        if resp is None:
            raise Exception("parts[0].function_response.response is None (no function result).")

        function_output = resp 

        if verbose:
            print(f"-> {function_output}")
        function_result_parts.append(part0)

    messages.append(types.Content(role="user", parts=function_result_parts))

if __name__ == "__main__":
    main()


