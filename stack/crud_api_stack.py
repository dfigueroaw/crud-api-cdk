from aws_cdk import (
    Stack,
    Fn,
    aws_ec2 as ec2,
    aws_ecs as ecs,
    aws_logs as logs,
    aws_iam as iam,
)
from constructs import Construct

class CrudApiStack(Stack):
    def __init__(
        self, scope: Construct, construct_id: str,
        *, docker_image: str,
        vpc_id: str,
        subnet_ids: list[str],
        labrole_arn: str,
        container_cpu: str = "256",
        container_memory: str = "512",
        **kwargs
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # 1) Importar VPC existente
        vpc = ec2.Vpc.from_vpc_attributes(
            self, "Vpc",
            vpc_id=vpc_id,
            availability_zones=Fn.get_azs(),
            public_subnet_ids=subnet_ids,
        )

        # 2) ECS Cluster
        cluster = ecs.Cluster(self, "ECSCluster", cluster_name="CrudApiCluster", vpc=vpc)

        # 3) Log Group
        log_group = logs.LogGroup(
            self, "CrudApiLogGroup",
            log_group_name="/ecs/crud-api",
            retention=logs.RetentionDays.ONE_DAY
        )

        # 4) Importar LabRole existente
        execution_role = ecs_role = None
        if labrole_arn:
            execution_role = iam.Role.from_role_arn(self, "LabRoleExec", labrole_arn, mutable=False)
            ecs_role = iam.Role.from_role_arn(self, "LabRoleTask", labrole_arn, mutable=False)

        # 5) Task Definition
        task_def = ecs.FargateTaskDefinition(
            self, "CrudApiTaskDef",
            cpu=int(container_cpu),
            memory_limit_mib=int(container_memory),
            execution_role=execution_role,
            task_role=ecs_role
        )

        # 6) Container
        container = task_def.add_container(
            "CrudApiContainer",
            image=ecs.ContainerImage.from_registry(docker_image),
            logging=ecs.LogDrivers.aws_logs(
                stream_prefix="crudapi",
                log_group=log_group
            ),
            environment={
                "HOST": "0.0.0.0"
            }
        )
        container.add_port_mappings(ecs.PortMapping(container_port=3000))

        # 7) Security Group
        sg = ec2.SecurityGroup(
            self, "CrudApiSG",
            vpc=vpc,
            description="Permitir trafico HTTP",
            allow_all_outbound=True
        )
        sg.add_ingress_rule(ec2.Peer.any_ipv4(), ec2.Port.tcp(3000), "HTTP desde internet")

        # 8) ECS Fargate Service
        service = ecs.FargateService(
            self, "CrudApiService",
            cluster=cluster,
            task_definition=task_def,
            desired_count=1,
            assign_public_ip=True,
            vpc_subnets=ec2.SubnetSelection(subnet_group_name=None, subnets=[ec2.Subnet.from_subnet_id(self, f"Subnet{i}", sid) for i, sid in enumerate(subnet_ids)]),
            security_groups=[sg]
        )

        # 9) Outputs
        from aws_cdk import CfnOutput
        CfnOutput(self, "ServiceName", value=service.service_name)
        CfnOutput(self, "ClusterName", value=cluster.cluster_name)

