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


top_two_exp_res_env = {}
infrastructure_report = {}

for resource in resources:
    resource_name = resource['name']
    resource_environment = resource['environment']
    resource_type = resource['type']
    resource_cost = resource['monthly_cost']
    resource_status = resource['status']
 

    if resource_environment not in top_two_exp_res_env:
        top_two_exp_res_env[resource_environment] = []


    if len(top_two_exp_res_env[resource_environment]) == 0:
        top_two_exp_res_env[resource_environment].append((resource_name,resource_cost))
    elif top_two_exp_res_env[resource_environment][0][1] < resource_cost:
        top_two_exp_res_env[resource_environment].insert(0,(resource_name,resource_cost))
    elif  len(top_two_exp_res_env[resource_environment]) > 1 and top_two_exp_res_env[resource_environment][0][1] >= resource_cost and  top_two_exp_res_env[resource_environment][1][1] <= resource_cost :
        top_two_exp_res_env[resource_environment].insert(1,(resource_name,resource_cost))
    else:
        if len(top_two_exp_res_env[resource_environment])< 2:
            top_two_exp_res_env[resource_environment].insert(1,(resource_name,resource_cost))

    while len(top_two_exp_res_env[resource_environment]) >2 :
        del top_two_exp_res_env[resource_environment][2]


    if resource_environment not in infrastructure_report:
        infrastructure_report[resource_environment] = {}


    if 'total_resources' not in infrastructure_report[resource_environment]:
        infrastructure_report[resource_environment]['total_resources'] = 0
                
    infrastructure_report[resource_environment]['total_resources'] = infrastructure_report[resource_environment]['total_resources'] + 1

    if 'running' not in infrastructure_report[resource_environment]:

        infrastructure_report[resource_environment]['running'] = 0

    if 'stopped' not in infrastructure_report[resource_environment]:
    
            infrastructure_report[resource_environment]['stopped'] = 0

    if 'total_monthly_cost' not in infrastructure_report[resource_environment]:
        
                infrastructure_report[resource_environment]['total_monthly_cost'] = 0

    if resource_status== 'running':
        infrastructure_report[resource_environment]['running'] += 1
    
    if resource_status== 'stopped':
            infrastructure_report[resource_environment]['stopped'] += 1

    infrastructure_report[resource_environment]['total_monthly_cost'] += resource_cost

    if 'stopped_percentage' not in infrastructure_report[resource_environment]:

            infrastructure_report[resource_environment]['stopped_percentage'] = 0
            
    infrastructure_report[resource_environment]['stopped_percentage']= round( (infrastructure_report[resource_environment]['stopped'] / infrastructure_report[resource_environment]['total_resources'])) * 100, 2
            

    

print(top_two_exp_res_env)
print(infrastructure_report)

   



      
