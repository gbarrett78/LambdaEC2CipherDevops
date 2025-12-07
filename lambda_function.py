import boto3
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

ec2 = boto3.client("ec2")

def lambda_handler(event, context):
    # 1. Find all running EC2 instances
    response = ec2.describe_instances(
        Filters=[{"Name": "instance-state-name", "Values": ["running"]}]
    )

    instance_ids = []
    for reservation in response.get("Reservations", []):
        for instance in reservation.get("Instances", []):
            instance_ids.append(instance["InstanceId"])

    # 2. If none found, return
    if not instance_ids:
        logger.info("No running instances found.")
        return {"message": "No running instances to stop."}

    # 3. Stop the instances
    logger.info(f"Stopping instances: {instance_ids}")
    ec2.stop_instances(InstanceIds=instance_ids)

    return {"stopped_instances": instance_ids}