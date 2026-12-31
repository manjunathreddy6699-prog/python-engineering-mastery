def filter_resources_advanced(resources, **filters):

    res_list = []

    for resource in resources:
            resource_env = resource['environment']
            resource_name = resource['name']
            resource_cost = resource['monthly_cost']
            resource_status = resource['status']
            resource_type = resource['type']

            all_conditions_matched = True
            for k,v in filters.items():
                if k == 'environment':
                     if resource_env != v :
                        all_conditions_matched = False
                        break
                elif k == 'status':
                     if resource_status !=v :
                        all_conditions_matched = False
                        break
                elif k == 'type':
                     if resource_type != v :
                        all_conditions_matched = False
                        break
                elif k == 'min_cost' :
                     if resource_cost < v:
                        all_conditions_matched = False
                        break

            if all_conditions_matched:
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

# Test 1
res1 = filter_resources_advanced(resources, environment='prod')
print(res1)

# Test 2
res2= filter_resources_advanced(resources, status='running')
print(res2)
# Test 3
res3 = filter_resources_advanced(resources, environment='dev', status='running')
print(res3)
# Test 4
res4 = filter_resources_advanced(resources, type='AKS', min_cost=500)
print(res4)

res5 = filter_resources_advanced(resources, environment='prod',
                           status='running', min_cost=200)
print(res5)

res6 = filter_resources_advanced(resources, min_cost=300)
print(res6)