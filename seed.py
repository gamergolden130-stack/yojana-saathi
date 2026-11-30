import json, sys, boto3
from decimal import Decimal
table = boto3.resource("dynamodb").Table(sys.argv[1])
for s in json.load(open("schemes.json"), parse_float=Decimal, parse_int=Decimal):
    table.put_item(Item=s)
print("Seeded")
