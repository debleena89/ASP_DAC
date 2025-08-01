import re
import argparse
import os
from dotenv import load_dotenv
from openai import OpenAI
import base64
import datetime
import json
import openai

# Load environment variables from .env file
load_dotenv()
SECRET_KEY = os.getenv('OPENAI_API_KEY')
client = OpenAI(api_key=SECRET_KEY)

def extract_state_blocks(file_path):
    state_blocks = {}
    current_state = None
    collecting = False
    block_lines = []

    with open(file_path, 'r') as file:
        for line in file:
            stripped = line.strip()

            # Detect start of a state block
            match = re.match(r'^(\w+):\s*begin', stripped)
            if match:
                if collecting and current_state:
                    # Save previous block before starting new one
                    state_blocks[current_state] = block_lines
                    block_lines = []
                   # print(match.group())

                current_state = match.group(1)
                collecting = True
                block_lines.append(line)
                continue

            # Detect end of a state block
            if collecting:
                block_lines.append(line)
                if stripped == ':begin':
                    state_blocks[current_state] = block_lines
                    collecting = False
                    current_state = None
                    block_lines = []

    return state_blocks



def getResponse(prompt_template, rtl_code, language_model, max_tokens, temp) -> str:
    print("Generating Checks from design specification...")
    
    # Read the prompt template and design specification
    with open(prompt_template, "r") as f:
        prompt = f.read()
    with open(rtl_code, "r") as f:
        spec = f.read()
    
    # Create the API request
    message = client.chat.completions.create(
        model="gpt-40",
        temperature="0.5",
        max_tokens=4096,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": f"Specification : {spec}"}
        ]
    )
    
    return message.choices[0].message.content, f"{prompt}\n\n{spec}"
    
    

# Example usage
if __name__ == "__main__":
    file_path = "sample.txt"
    blocks = extract_state_blocks(file_path)
    
    # Print blocks
    for state, lines in blocks.items():
        print(f"\n=== State: {state} ===")
        
    response, m = getResponse("assertionPrompt.txt", block.items()), args.language_model, int(args.max_tokens), float(args.temperature))  
    print("it returns: ",response) 

