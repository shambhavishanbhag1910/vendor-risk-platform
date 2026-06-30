from src.ingestion.chunk_documents import create_chunks
from src.ingestion.build_vector_index import build_vector_index


def main():
    print('STEP 1: Creating document chunks...')
    chunks = create_chunks()
    print(f'Chunks created: {len(chunks)}')

    print('\nSTEP 2: Building vector index...')
    count = build_vector_index()
    print(f'Indexed chunks: {count}')

    print('\nPIPELINE COMPLETED')
    print('Try: python run_agent.py --vendor-id V002 --query "Review vendor V002 and tell me if we should approve, reject, or escalate."')


if __name__ == '__main__':
    main()
