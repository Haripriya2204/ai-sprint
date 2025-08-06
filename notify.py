import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

def send_slack_notification(message: str):
    token = os.getenv("SLACK_BOT_TOKEN")
    channel = os.getenv("SLACK_CHANNEL")
    if not token or not channel:
        print("Slack token or channel not set in environment variables.")
        return
    client = WebClient(token=token)
    try:
        response = client.chat_postMessage(channel=channel, text=message)
        print(f"Slack notification sent: {response['ts']}")
    except SlackApiError as e:
        print(f"Slack API error: {e.response['error']}")
