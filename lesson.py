import json
from pydantic import BaseModel, Field, ValidationError


# 1. Pydantic Modelləri (Strukturun Təyini)
class Message(BaseModel):
    role: str = Field(..., pattern="^(system|user|assistant)$")
    content: str = Field(..., min_length=2)


class ChatMLFormat(BaseModel):
    messages: list[Message]


# 2. Xam Məlumat (Reallıqda generator ilə böyük fayldan oxunur)
raw_logs = [
    "USER: Şifrəmi unutmuşam. AGENT: Şifrənizi sıfırlamaq üçün profilinizə daxil olun.",
    "USER: Salam AGENT: ",  # Xətalı: Agentin cavabı yoxdur
]


# 3. ETL Pipeline Funksiyası

def process_and_build_dataset(logs, output_jsonl_path):
    system_prompt = "Sən rəsmi müştəri xidmətləri asistanısan."

    with open(output_jsonl_path, "a", encoding="utf-8") as jsonl_file:
        for log in logs:
            if "USER:" in log and "AGENT:" in log:
                parts = log.split("AGENT:")
                user_query = parts[0].replace("USER:", "").strip()
                agent_reply = parts[1].strip()

                # Transform Step 1: Məlumatı ChatML strukturuna salmaq
                raw_dict = {
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_query},
                        {"role": "assistant", "content": agent_reply}
                    ]
                }

                # Transform Step 2: Pydantic ilə Validasiya
                try:
                    valid_entry = ChatMLFormat(**raw_dict)

                    # Load: Obyekti JSON-a çevirib JSONL faylına sətir-sətir yazmaq
                    json_string = json.dumps(valid_entry.model_dump(), ensure_ascii=False)
                    jsonl_file.write(json_string + "\n")

                except ValidationError:
                    # Gündəlik işdə xətalar 'quarantine.jsonl' faylına yönləndirilir
                    pass


process_and_build_dataset(raw_logs, "finetuning_dataset.jsonl")