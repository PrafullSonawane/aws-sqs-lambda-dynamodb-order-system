import json
import boto3
import logging

# Setup logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# DynamoDB resource
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("OrderTable")  # Your DynamoDB table name

def lambda_handler(event, context):
    """
    Lambda function triggered by SQS.
    Reads messages from OrderQueue and inserts them into OrderTable.
    """

    for record in event.get("Records", []):
        try:
            # Parse the message body
            body = json.loads(record["body"])

            order_id = body.get("OrderId")
            customer_name = body.get("CustomerName")
            item = body.get("Item")
            quantity = body.get("Quantity")

            if not order_id:
                logger.error("OrderId missing in message: %s", body)
                continue

            # Insert into DynamoDB
            table.put_item(
                Item={
                    "OrderId": order_id,
                    "CustomerName": customer_name,
                    "Item": item,
                    "Quantity": quantity
                }
            )

            logger.info(f"✅ Inserted Order {order_id} into DynamoDB")

        except Exception as e:
            logger.error(f"❌ Failed to process record: {record}, Error: {str(e)}")

    return {"statusCode": 200, "body": "Success"}