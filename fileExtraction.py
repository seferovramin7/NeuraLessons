def read_large_file_in_chunks(file_path, chunk_size=1024):
    """
    Böyük faylı yaddaşı doldurmadan müəyyən edilmiş ölçüdə (bayt ilə) oxuyur.
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        while True:
            chunk = file.read(1024)
            if not chunk:
                break
            # Return əvəzinə yield istifadə edərək yaddaşı qoruyan generator yaradırıq
            yield chunk

# RAG sistemi üçün 50 GB-lıq mətnin hissə-hissə emalı:
# for text_chunk in read_large_file_in_chunks("massive_corpus.txt", chunk_size=2048):
#     cleaned_text = text_chunk.replace('\n', ' ').strip()
#     vector_db.insert(embedding_model.encode(cleaned_text))