resources = [
    {"id": "R001", "name": "aks-dev", "environment": "dev", "status": "running"},
    {"id": "R002", "name": "storage-prod", "environment": "prod", "status": "running"},
    {"id": "R003", "name": "app-test", "environment": "test", "status": "stopped"},
    {"id": "R004", "name": "aks-prod", "environment": "prod", "status": "running"},
    {"id": "R001", "name": "aks-dev", "environment": "dev", "status": "running"},
    {"id": "R006", "name": "sql-prod", "environment": "prod", "status": "running"},
    {"id": "R007", "name": "app-dev", "environment": "dev", "status": "unknown"},
    {"id": "R008", "name": "storage-test", "environment": "test", "status": "stopped"},
    {"id": "R009", "name": "aks-stage", "environment": "stage", "status": "running"},
    {"id": "R010", "name": "app-prod", "environment": "prod", "status": "maintenance"}
]

resource_id_cnt = {}
invalid_resouce_status = []
env_cnt = set()
resource_name_env = {}
total_proccessed_resource = 0



for resource in resources:
    resouce_id = resource['id']
    resource_name = resource['name']
    resource_environment = resource['environment']
    resource_status = resource['status']
    total_proccessed_resource += 1


    resource_id_cnt[resouce_id] = resource_id_cnt.get(resouce_id, 0) + 1
    if resource_status not in ['running', 'maintenance', 'stopped'] :
        invalid_resouce_status.append(resource_name)

    env_cnt.add(resource_environment)

    if resource_environment not in resource_name_env:
        resource_name_env[resource_environment] = set()
    resource_name_env[resource_environment].add(resource_name)






duplicate_resouce = []
for k,v in resource_id_cnt.items():
    if v > 1:
        duplicate_resouce.append(k)
duplicate_resouce_cnt = len(duplicate_resouce)


validation_summary = dict(
    total_proccessed_resource=total_proccessed_resource,
    unique_id_count=total_proccessed_resource - duplicate_resouce_cnt,
    duplicate_id= duplicate_resouce_cnt,
    no_invalid_status_resouce=len(invalid_resouce_status),
)


print(duplicate_resouce)
print(invalid_resouce_status)
print(env_cnt)
print(resource_name_env)
print(validation_summary)


