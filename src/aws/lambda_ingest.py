import json, os, urllib.parse, boto3
s3=boto3.client('s3'); PROCESSED_PREFIX=os.environ.get('PROCESSED_PREFIX','processed/')
def handler(event, context):
    processed=[]
    for record in event.get('Records',[]):
        body=record.get('body')
        s3_records=json.loads(body).get('Records',[]) if body else [record]
        for r in s3_records:
            bucket=r['s3']['bucket']['name']; key=urllib.parse.unquote_plus(r['s3']['object']['key'])
            metadata={'bucket':bucket,'key':key,'status':'RECEIVED','message':'Starter ingestion Lambda received the supplier document.'}
            out=f"{PROCESSED_PREFIX}metadata/{key.replace('/','_')}.json"
            s3.put_object(Bucket=bucket,Key=out,Body=json.dumps(metadata,indent=2).encode('utf-8'),ContentType='application/json')
            processed.append(metadata)
    return {'statusCode':200,'body':json.dumps({'processed':processed})}
