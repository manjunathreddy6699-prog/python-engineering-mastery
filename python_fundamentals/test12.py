def filter_cloud_resources( resources, *resource_types, **filters):

    res_list = []
    valid_filters = ['environment', 'status', 'type', 'min_cost']
    filter_schema = {
        'environment' : str,
        'status' : str,
        'type' : str,
        'min_cost' : (int,float)
    }

    for k, v in filters.items():

        if k not in valid_filters:
            raise ValueError(f"Unsupported filter: {k}")
        if not isinstance(v, filter_schema[k]):
            raise TypeError(f" Invalid type for {k}")
        if k == 'min_cost' and isinstance(v, bool):
            raise TypeError("min_cost cannot be Boolean")
        
    for resource in resources:
        resource_name = resource['name']
        resource_environment = resource['environment']
        resource_type = resource['type']
        resource_cost = resource['monthly_cost']
        resource_status = resource['status']
           
        
        if len(resource_types) == 0 or resource_type in resource_types:
                    
            all_conditions_matched = True
            for k,v in filters.items():

                if k == 'environment':  
                    if resource_environment != v:
                        all_conditions_matched = False
                        break
                elif k == 'type':
                    if resource_type !=v:
                        all_conditions_matched = False
                        break
                elif k == 'status':
                    if resource_status != v:
                        all_conditions_matched = False
                        break
                elif k == 'min_cost':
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


r= filter_cloud_resources(resources, environment='dev')
print(r)
r= filter_cloud_resources(resources, environment=123)
print(r)
r= filter_cloud_resources(resources, min_cost=300)
print(r)
r=filter_cloud_resources(resources, min_cost='high')
print(r)
r=filter_cloud_resources(resources, min_cost=True)
print(r)
