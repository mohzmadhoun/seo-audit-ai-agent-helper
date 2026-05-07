from openai_module import generate_response
from prompts import system_prompt
from tools import get_homepage_content_json
from helpers import json_extract
import json

prompt = "is the heading optimized for the keyword 'AI Engineering' in this web page: https://momadhoun.com?"

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": prompt}
]

available_actions = {
    "get_homepage_content_json": get_homepage_content_json
}

turn_count = 0
max_turns = 5

while turn_count < max_turns:
    print(f"Turn {turn_count + 1}:")
    response = generate_response(messages)
    print(response)
    messages.append({"role": "assistant", "content": response})
    turn_count += 1
    ai_model_action = json_extract(response)
    if ai_model_action is not None:
        function_name = ai_model_action["function_name"]
        function_parms = ai_model_action["function_parms"]
        if function_name in available_actions:
            function_result = available_actions[function_name](**function_parms)
            messages.append({"role": "function", "name": function_name, "content": json.dumps(function_result)})
        else:
            print("Unknown function name")
    else:
        break