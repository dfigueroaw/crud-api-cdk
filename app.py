#!/usr/bin/env python3
import json
from aws_cdk import App
from stack.crud_api_stack import CrudApiStack

with open("config.json") as f:
    config = json.load(f)

app = App()

CrudApiStack(
    app, "CrudApiStack",
    docker_image=config["docker_image"],
    vpc_id=config["vpc_id"],
    subnet_ids=config["subnet_ids"],
    labrole_arn=config["labrole_arn"],
    container_cpu=config["container_cpu"],
    container_memory=config["container_memory"]
)

app.synth()

