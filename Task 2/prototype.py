import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
# Fixed synthetic example: no student records or submissions are accepted.
topic = "Genetic algorithms"
objectives = "Distinguish selection, crossover and mutation."
errors = "Synthetic example: confusing crossover with mutation."
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": "Draft three programming labs (beginner, intermediate, advanced), with objectives, starter code, hints, tests and rubric. Address the synthetic misconception. Mark all content as requiring instructor review."},
        {"role": "user", "content": f"Topic: {topic}\nObjectives: {objectives}\nMisconception: {errors}"}
    ],
    max_completion_tokens=1800
)
print(response.choices[0].message.content)
