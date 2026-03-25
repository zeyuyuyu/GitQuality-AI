import os
import subprocess
import json
import numpy as np
import openai

openai.api_key = os.environ['OPENAI_API_KEY']

def analyze_code_quality(code_dir):
    """Analyze the code quality of a directory of Python files using OpenAI's GPT-3 model."""
    quality_scores = []
    for root, dirs, files in os.walk(code_dir):
        for file in files:
            if file.endswith('.py'):
                file_path = os.path.join(root, file)
                with open(file_path, 'r') as f:
                    code = f.read()
                quality_score = get_code_quality_score(code)
                quality_scores.append((file_path, quality_score))
    return quality_scores

def get_code_quality_score(code):
    """Use OpenAI's GPT-3 model to generate a code quality score."""
    prompt = f"Please provide a code quality score from 1 to 10 for the following Python code:\
\
{code}\
\
Code Quality Score:"
    response = openai.Completion.create(
        engine="text-davinci-002\