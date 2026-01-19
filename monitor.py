import boto3
import json
from datetime import datetime, timedelta

# Load config
with open("config.json") as f:
    config = json.load(f)

log_group_name = config["log_group_name"]
keywords = config["keywords"]
sns_topic_arn = config["sns_topic_arn"]

# AWS clients
logs_client = boto3.client("logs", region_name="us-east-2")
sns_client = boto3.client("sns", region_name="us-east-2")

# Get logs from the last 5 minutes
end_time = int(datetime.utcnow().timestamp() * 1000)
start_time = int((datetime.utcnow() - timedelta(minutes=5)).timestamp() * 1000)

response = logs_client.filter_log_events(
    logGroupName=log_group_name,
    startTime=start_time,
    endTime=end_time
)

alerts = []

for event in response.get("events", []):
    message = event["message"]
    if any(keyword in message for keyword in keywords):
        alerts.append(message)

# Send alerts via SNS if any
if alerts:
    message_text = "\n\n".join(alerts)
    sns_client.publish(
        TopicArn=sns_topic_arn,
        Subject=f"CloudWatch Log Alerts - {log_group_name}",
        Message=message_text
    )
    print(f"Sent {len(alerts)} alerts via SNS")
else:
    print("No alerts found")
