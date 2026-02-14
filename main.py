import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_functions import available_functions, call_function
import sys



def main():

    parser = argparse.ArgumentParser(description="AIbot")
    parser.add_argument("user_prompt", type=str, help="Prompt to AI")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

   

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
 
    if api_key == None:
        raise Exception("API key is not found")

    client = genai.Client(api_key=api_key)

    for _ in range(20):

        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
        )
        if response.usage_metadata == None:
            raise RuntimeError("failed API request")
        

        else:

            if response.candidates is not None:
                for candidate in response.candidates:
                    messages.append(candidate.content)


            function_response = []
            
            if response.function_calls is not None:
                for function_call in response.function_calls:
                    
                    function_call_result = call_function(function_call)
                    if function_call_result.parts is None:
                        raise Exception
                    if function_call_result.parts[0].function_response is None:
                        raise Exception
                    if function_call_result.parts[0].function_response.response is None:
                        raise Exception
                    function_response.append(function_call_result.parts[0])

                    if args.verbose is True:
                        
                        print(f"Calling function: {function_call.name}({function_call.args})\n-> {function_call_result.parts[0].function_response.response}")
                    
                    else:
                        print(f" - Calling function: {function_call.name}")


            else:
                print(response.text)
                return
            


        messages.append(types.Content(role="user", parts=function_response))

    else:
        print("Not enought iterations to reach an answer")
        sys.exit(1)


if __name__ == "__main__":
    main()