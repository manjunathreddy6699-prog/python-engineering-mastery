def validate_cloud_resources(resources):

        if not isinstance(resources, list):
            raise TypeError(' Invalid resources type')
        if len(resources) == 0:
             return True
        else:
            mandatory_keys = set(['id', 'name', 'environment', 'type', 'monthly_cost', 'status'])
            for resource in resources:
                
                if not isinstance(resource, dict):
                    raise TypeError('Invalid resource type')
                    
                res_keys = set(resource.keys())
                if not mandatory_keys.issubset(res_keys) :
                    raise KeyError('Invalid keys')
                

            
        return True 

resources = [
    {
        "id": "R001",
        "name": "aks-dev",
        "environment": "dev",
        "type": "AKS",
        "monthly_cost": 450,
        "status": "running",
        'len' : 10
    },
    {
        "id": "R002",
        "name": "storage-prod",
        "environment": "prod",
        "type": "Storage",
        "monthly_cost": 120,
        "status": "running"
    },
    {
        "id": "R003",
        "name": "app-test",
        "environment": "test",
        "type": "WebApp",
        "monthly_cost": 80,
        "status": "stopped"
    }
]

res = validate_cloud_resources(resources)

print(res)