import json, pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors
from src.config import CHUNKS_FILE, VECTOR_INDEX_FILE

def build_vector_index():
    chunks=json.loads(CHUNKS_FILE.read_text(encoding='utf-8'))
    texts=[c['text'] for c in chunks]
    vectorizer=TfidfVectorizer(stop_words='english', ngram_range=(1,2), max_features=5000)
    vectors=vectorizer.fit_transform(texts)
    index=NearestNeighbors(n_neighbors=min(5,len(chunks)), metric='cosine')
    index.fit(vectors)
    VECTOR_INDEX_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(VECTOR_INDEX_FILE,'wb') as f: pickle.dump({'vectorizer':vectorizer,'vectors':vectors,'index':index,'chunks':chunks},f)
    return len(chunks)
if __name__=='__main__': print(f'Built vector index for {build_vector_index()} chunks')
