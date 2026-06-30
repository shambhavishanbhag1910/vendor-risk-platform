import json
from src.config import CHUNKS_FILE, CHUNK_SIZE, CHUNK_OVERLAP
from src.ingestion.load_documents import load_documents

def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    text=' '.join(text.split()); chunks=[]; start=0
    while start < len(text):
        end=start+chunk_size; chunk=text[start:end].strip()
        if chunk: chunks.append(chunk)
        if end >= len(text): break
        start=end-overlap
    return chunks

def create_chunks():
    docs=load_documents(); all_chunks=[]; counter=1
    for doc in docs:
        for chunk in chunk_text(doc['text']):
            all_chunks.append({'chunk_id':f'chunk_{counter:05d}','vendor_id':doc['vendor_id'],'file_name':doc['file_name'],'file_path':doc['file_path'],'document_group':doc['document_group'],'text':chunk})
            counter += 1
    CHUNKS_FILE.parent.mkdir(parents=True, exist_ok=True)
    CHUNKS_FILE.write_text(json.dumps(all_chunks, indent=2), encoding='utf-8')
    return all_chunks
if __name__=='__main__':
    chunks=create_chunks(); print(f'Created chunks: {len(chunks)}')
