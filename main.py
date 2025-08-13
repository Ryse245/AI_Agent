import os
import sys
import config
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

if len(sys.argv) < 2:
    print("no prompt provided")
    sys.exit(1)

prompt = sys.argv[1]
is_verbose = '--verbose' in sys.argv

messages = [
    types.Content(role="user", parts=[types.Part(text=prompt)]),
]

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)
model_name = 'gemini-2.0-flash-001'

client_calls = 0

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)
#START LOOP HERE
try:
    for count in range(0,config.MAX_CALLS):
        response = client.models.generate_content(
            model=model_name,
            contents=messages,
                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=config.SYSTEM_PROMPT))
        
        if response.text:
             print(response.text)

        for candidate in response.candidates:
                messages.append(candidate.content)

        for call in response.function_calls:
            func_call = types.FunctionCall(
                name=call.name,
                args=call.args
            )
            result = call_function(func_call, is_verbose)
            if not result.parts[0].function_response.response:
                raise Exception("FATAL: NO RESPONSE RECEIVED")
            if is_verbose:
                print(f"-> {result.parts[0].function_response.response["result"]}")
            result_message = types.Content(
                role="user",
                parts=[types.Part(text=result.parts[0].function_response.response["result"])]
            )
            messages.append(result_message)
            
        if is_verbose:
            print(f"User prompt: {prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
except Exception as error:
     print(error)
#END LOOP HERE(?)
    
