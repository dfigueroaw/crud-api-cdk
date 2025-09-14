import aws_cdk as core
import aws_cdk.assertions as assertions

from proyecto_01.proyecto_01_stack import Proyecto01Stack

# example tests. To run these tests, uncomment this file along with the example
# resource in proyecto_01/proyecto_01_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = Proyecto01Stack(app, "proyecto-01")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
