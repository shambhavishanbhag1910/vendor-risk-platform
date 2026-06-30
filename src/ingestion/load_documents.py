from src.config import RAW_DOCS_DIR

def load_documents():
    documents=[]
    for file_path in RAW_DOCS_DIR.rglob('*.txt'):
        text=file_path.read_text(encoding='utf-8',errors='ignore')
        vendor_id='UNKNOWN'
        for line in text.splitlines():
            if line.lower().startswith('vendor id:'):
                vendor_id=line.split(':',1)[1].strip(); break
        documents.append({'file_name':file_path.name,'file_path':str(file_path),'document_group':file_path.parent.name,'vendor_id':vendor_id,'text':text})
    return documents
if __name__=='__main__':
    docs=load_documents(); print(f'Loaded documents: {len(docs)}')
    [print(d['vendor_id'], '-', d['file_name']) for d in docs]
