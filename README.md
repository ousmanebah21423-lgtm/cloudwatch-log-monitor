# CloudWatch Log Monitor

This project monitors AWS CloudWatch logs for specific keywords (ERROR, WARNING) and sends alerts via SNS.

## Features
- Monitor logs from Lambda, EC2, or other services
- Detect ERROR and WARNING messages
- Send notifications via SNS

## Setup
1. Clone the repository
2. Create a Python virtual environment
3. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4. Configure `config.json` with your log group and SNS topic ARN
5. Run the monitor:
    ```bash
    python monitor.py
    ```

## Notes
- Make sure the Lambda or service generating logs has run at least once so the log group exists.
