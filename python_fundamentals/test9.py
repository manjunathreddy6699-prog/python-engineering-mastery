def calculate_environment_cost(resources) :
    env = {}
    for resource in resources:
            
        resource_environment = resource['environment']
        resource_cost = resource['monthly_cost']

        if resource_environment not in env:
            env[resource_environment] = 0

        env[resource_environment] += resource_cost
    
    return env


def calculate_environment_status(resources):
    running= {}
    stopped = {}
    env = {}
    for resource in resources:
            
        resource_environment = resource['environment']
        resource_status = resource['status']


        if resource_environment not in env:
            env[resource_environment] ={    'running' : 0,
                                            'stopped' : 0
                                         }
        if resource_status == 'running':
             env[resource_environment]['running'] += 1

        if resource_status == 'stopped':
                     env[resource_environment]['stopped'] += 1
    return env


def generate_infrastructure_report(resources):
    
    out1 = calculate_environment_cost(resources)
    out2 = calculate_environment_status(resources)
    #print(out2)
    infra_summary = {}

    for environment in out1:
        infra_summary[environment] = {
            'total_monthly_cost': out1[environment],
            'running': out2[environment]['running'],
            'stopped': out2[environment]['stopped']
        }
    return infra_summary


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

result = generate_infrastructure_report(resources)

print(result)

