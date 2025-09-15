# CrudApiStack - ECS Fargate API

Este proyecto despliega una API CRUD en **AWS ECS Fargate** usando **AWS CDK (Python)**. La API corre en un contenedor Docker que puede provenir de **DockerHub**. La infraestructura incluye:

- **ECS Cluster**
- **Fargate Task y Service**
- **Log Group en CloudWatch**
- **Security Group** para exponer el puerto 3000
- **VPC y subnets** existentes

---

## Requisitos

- Python 3.10+  
- AWS CDK 2.x
- AWS CLI configurado con perfil de acceso  
- Cuenta de DockerHub con imagen de la API

---

## Instalación

1. Clona el repositorio:

```bash
git clone https://github.com/dfigueroaw/crud-api-cdk.git
cd crud-api-cdk
```

2. Crea un entorno virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. Configurar las variables:

Crea un archivo `config.json` y completa las variables siguiendo el esquema del `config.example.json`.

---

## Bootstrap de CDK

Antes de desplegar, bootstrap tu entorno AWS con tu rol:

```bash
cdk bootstrap -r "arn:aws:iam::<your-aws-account-id>:role/<your-existing-role>" --profile "<your-profile-name>" -- template <your-template>
```

En caso de estar utilizando AWS Academy, en [este enlace](https://gist.github.com/zrierc/541fea845980b7d4887c349d4f0efe71) se puede encontrar más información.

---

## Despliegue

Para desplegar la stack:

```bash
cdk deploy --require-approval never --role-arn arn:aws:iam::<account-id>:role/<LabRole>
```

Esto creará el ECS Cluster, Task Definition, Service y Security Group.

---

## Prueba

La API está expuesta en el puerto 3000 de las subnets públicas asignadas.
   Si asignaste **IP pública**, podrás acceder desde tu navegador o `curl`:

```bash
curl http://<public-ip>:3000
```

---

## Limpieza

Para eliminar la stack y todos los recursos creados:

```bash
cdk destroy --role-arn arn:aws:iam::<account-id>:role/<LabRole>
```

