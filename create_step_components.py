import json
import os

base_dir = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(base_dir, "LLM - Azure OpenAI RAG.step"), encoding="utf-8") as f:
    step = json.load(f)

# for key in step:
#     print(key)

with open(os.path.join(base_dir, "extras", "LLM - Azure Open AI RAG.sas"), "w", encoding="utf-8", newline="\n") as f:
    f.write(step["templates"]["SAS"])
print("\n")

print(step["ui"])



    

