import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file


import argparse

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    prompt = args.user_prompt
    verbose = args.verbose

    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    available_functions = types.Tool(
        function_declarations=[schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file],
                               #schema_run_python_file, schema_write_file],
    )


    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise Exception('Failed to load GEMINI_API_KEY. Make sure key is specified in .env file')

    client = genai.Client(api_key=api_key)
    
    if verbose:
        print('User prompt:', prompt)

    for i in range(20):
        response = client.models.generate_content(model='gemini-2.5-flash', \
                                                contents=messages, \
                                                config=types.GenerateContentConfig(
                                                    system_instruction=system_prompt,
                                                    tools=[available_functions]
                                                    ),\
                                                )
        
        if response.usage_metadata is None:
            raise RuntimeError('Failed to get response from Gemini')
        
        if verbose:
            print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
            print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
        
        print('Response:')
        print(response.text)
        
        if (response.function_calls is None or len(response.function_calls) == 0) and (response.text is None or response.text == ''):
            break

        for candidate in response.candidates:
            messages.append(candidate.content)

        # print("Messages:")
        # print(messages)
        

        fn_responses = []

        for fn_call in response.function_calls or []:
            print(f"Calling function: {fn_call.name}({fn_call.args})")
            function_call_result = call_function(fn_call)
            if function_call_result.parts[0].function_response.response is None:
                raise Exception(f'unexpected response from calling {fn_call.name}: {function_call_result}')
            fn_responses.append(function_call_result.parts[0])
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

        messages.append(types.Content(role="user", parts=fn_responses))

                                       


def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    
    fn_dict = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    args = function_call_part.args.copy()
    function_name = function_call_part.name

    args["working_directory"] = "./calculator"
    
    

    if function_name not in fn_dict:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    fn = fn_dict[function_name]

    result = fn(**args)
    
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result},
            )
        ],
    )

if __name__ == "__main__":
    main()
