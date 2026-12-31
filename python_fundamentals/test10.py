def filter_resources(resources, environment='prod', status=None, min_cost=None):
    res_list = []

    for resource in resources:
        resource_name = resource['name']
        resource_env = resource['environment']
        resource_status = resource['status']
        resource_cost = resource['monthly_cost']

        if (
            (environment is None or resource_env == environment)
            and (status is None or resource_status == status)
            and (min_cost is None or resource_cost >= min_cost)
        ):
            res_list.append(resource_name)

    return res_list

resources = [
    {"id": "R001", "name": "aks-dev", "environment": "dev", "type": "AKS", "monthly_cost": 450, "status": "running"},
    {"id": "R002", "name": "storage-prod", "environment": "prod", "type": "Storage", "monthly_cost": 120, "status": "running"},
    {"id": "R003", "name": "app-test", "environment": "test", "type": "WebApp", "monthly_cost": 80, "status": "stopped"},
    {"id": "R004", "name": "aks-prod", "environment": "prod", "type": "AKS", "monthly_cost": 650, "status": "running"},
    {"id": "R005", "name": "sql-prod", "environment": "prod", "type": "SQL", "monthly_cost": 300, "status": "running"},
    {"id": "R006", "name": "app-dev", "environment": "dev", "type": "WebApp", "monthly_cost": 100, "status": "running"},
    {"id": "R007", "name": "storage-test", "environment": "test", "type": "Storage", "monthly_cost": 50, "status": "stopped"},
    {"id": "R008", "name": "aks-stage", "environment": "stage", "type": "AKS", "monthly_cost": 400, "status": "running"},
    {"id": "R009", "name": "sql-dev", "environment": "dev", "type": "SQL", "monthly_cost": 250, "status": "stopped"},
    {"id": "R010", "name": "app-prod", "environment": "prod", "type": "WebApp", "monthly_cost": 150, "status": "running"},
    {"id": "R011", "name": "aks-dev-2", "environment": "dev", "type": "AKS", "monthly_cost": 550, "status": "running"},
    {"id": "R012", "name": "sql-prod-2", "environment": "prod", "type": "SQL", "monthly_cost": 500, "status": "stopped"}
]

# 1. All production resources
res = filter_resources(resources)
print(res)

# 2. Production resources costing at least 300
res1 =filter_resources(resources, min_cost=300)
print(res1)
# 3. Running development resources costing at least 400
res3= filter_resources(resources, environment='dev',
                 status='running', min_cost=400)
print(res3)
# 4. Stopped resources costing at least 200 in all environments
res4= filter_resources(resources, environment=None,
                 status='stopped', min_cost=200)
print(res4)