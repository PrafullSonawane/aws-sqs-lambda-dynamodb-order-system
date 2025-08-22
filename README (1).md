# AWS SQS → Lambda → DynamoDB Integration  

This project demonstrates how to integrate **Amazon SQS**, **AWS Lambda (Python)**, and **Amazon DynamoDB**.  
Whenever a JSON message is sent to the SQS queue (`OrderQueue`), the Lambda function is triggered, and the data is stored in the DynamoDB table (`OrderTable`).  

---

## Architecture  
1. **Amazon SQS (OrderQueue):** Message queue to receive JSON payloads.  
2. **AWS Lambda (Python):** Triggered by SQS, processes the message.  
3. **Amazon DynamoDB (OrderTable):** Stores the processed data from Lambda.  

---

## Project Files  
- `lambda_function.py` → Python Lambda code  
- `README.md` → Project documentation  

---

## How It Works  
1. Send a JSON message to **OrderQueue** (SQS).  
   Example:
   ```json
   {
     "OrderId": "101",
     "CustomerName": "John Doe",
     "Item": "Laptop",
     "Quantity": 2
   }
   ```  
2. Lambda is triggered automatically.  
3. Lambda parses JSON and inserts it into **OrderTable** in DynamoDB.  

---

## Setup Steps  
1. Create an **SQS Queue** named `OrderQueue`.  
2. Create a **DynamoDB Table** named `OrderTable` with `OrderId` as the Partition Key.  
3. Deploy the Lambda function:  
   - Runtime: Python 3.x  
   - Add SQS trigger (select `OrderQueue`)  
   - Attach IAM role with **AmazonSQSFullAccess** and **AmazonDynamoDBFullAccess**  
4. Test by sending a JSON message to SQS.  
5. Verify the data in DynamoDB (`OrderTable`).  

---

## Future Improvements  
- Add error handling for invalid JSON messages.  
- Add CloudWatch logs & monitoring.  
- Extend schema for multiple items/orders.  
