import os 

os.environ["TRANSFORMERS_NO_TF"] = "1"
from transformers import pipeline
generator = pipeline("text-generation", model="distilgpt2", framework="pt")

def generate_post(prompt):
    result = generator(prompt, max_length = 100,  do_sample=True,  top_k=50, top_p=0.95 )
    return result[0]['generated_text']
