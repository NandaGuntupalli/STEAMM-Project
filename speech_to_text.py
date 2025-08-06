import json

def convert_to_text(example):
    if example["input"]:
        return {
            "text": f"### Instruction:\n{example['instruction']}\n\n### Input:\n{example['input']}\n\n### Response:\n{example['output']}"
        }
    else:
        return {
            "text": f"### Instruction:\n{example['instruction']}\n\n### Response:\n{example['output']}"
        }

with open("dataset.json") as f:
    data = json.load(f)

formatted_data = [convert_to_text(e) for e in data]

with open("formatted_dataset.jsonl", "w") as f:
    for item in formatted_data:
        f.write(json.dumps(item) + "\n")