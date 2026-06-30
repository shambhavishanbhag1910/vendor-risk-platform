import json

def handler(event, context):
    body=event.get('body') or '{}'
    try: payload=json.loads(body)
    except Exception: payload={}
    vendor_id=payload.get('vendor_id','V002'); query=payload.get('query','Review vendor V002 and tell me if we should approve, reject, or escalate.')
    return {'statusCode':200,'headers':{'Content-Type':'application/json'},'body':json.dumps({'vendor_id':vendor_id,'query':query,'message':'Starter AWS query Lambda. Connect to vector store, risk DB, and LLM in production.'})}
