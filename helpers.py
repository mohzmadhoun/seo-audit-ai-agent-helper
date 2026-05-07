# Extract the JSON from the response
def json_extract(response_text):
    import json
    import re

    try:
        # First try direct JSON parsing
        return json.loads(response_text)
    except json.JSONDecodeError:
        pass

    try:
        # Extract JSON block between the first { and the last }
        match = re.search(r"\{.*\}", response_text, re.DOTALL)

        if not match:
            return None

        json_string = match.group(0)

        data = json.loads(json_string)
        return data

    except json.JSONDecodeError:
        return None