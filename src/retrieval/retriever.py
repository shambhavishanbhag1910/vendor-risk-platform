import pickle
from src.config import VECTOR_INDEX_FILE

def retrieve(query, vendor_id=None, top_k=5):
    with open(VECTOR_INDEX_FILE,'rb') as f: data=pickle.load(f)
    qv=data['vectorizer'].transform([query]); chunks=data['chunks']; index=data['index']
    n=min(top_k*3,len(chunks)); distances,indices=index.kneighbors(qv,n_neighbors=n)
    results=[]
    for rank,idx in enumerate(indices[0], start=1):
        chunk=chunks[idx]
        if vendor_id and chunk['vendor_id']!=vendor_id: continue
        results.append({'rank':len(results)+1,'score':round(float(1-distances[0][rank-1]),4),'chunk_id':chunk['chunk_id'],'vendor_id':chunk['vendor_id'],'file_name':chunk['file_name'],'document_group':chunk['document_group'],'text':chunk['text']})
        if len(results)>=top_k: break
    return results
