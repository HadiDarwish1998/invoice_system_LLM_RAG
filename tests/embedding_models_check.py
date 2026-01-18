import google.generativeai as genai
genai.configure(api_key="AIzaSyB-Co5LDoXf87NQUwvwVHPjE0NJHEubgxA")

print("--- Embedding Models Available ---")
for m in genai.list_models():
    
    if 'embedContent' in m.supported_generation_methods:
        print(f"Model Name: {m.name}")