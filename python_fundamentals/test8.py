def generate_infrastructure_report(resources):

    infrastructure_report = {}
    
    for resource in resources:
        resource_name = resource['name']
        resource_environment = resource['environment']
        resource_type = resource['type']
        resource_cost = resource['monthly_cost']
        resource_status = resource['status']

        if resource_environment not in infrastructure_report:
            infrastructure_report[resource_environment] = {
                                                                'tot_res_per_env': 0,
                                                                'running': 0,
                                                                'stopped': 0,
                                                                'total_monthly_cost': 0,
                                                                'stopped_percentage': 0
                                                            }

     
        infrastructure_report[resource_environment]['tot_res_per_env'] = infrastructure_report[resource_environment]['tot_res_per_env'] + 1

        if resource_status == 'running':
            infrastructure_report[resource_environment]['running'] += 1

        if resource_status == 'stopped':
            infrastructure_report[resource_environment]['stopped'] += 1


        infrastructure_report[resource_environment]['total_monthly_cost'] += resource_cost

        

    for env, report in infrastructure_report.items():
          report['stopped_percentage'] = (
                report['stopped']/report['tot_res_per_env']
          ) * 100
    return infrastructure_report 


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