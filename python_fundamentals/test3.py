resources = [
    {"name": "aks-dev", "type": "AKS", "environment": "dev", "status": "running"},
    {"name": "storage-prod", "type": "Storage", "environment": "prod", "status": "running"},
    {"name": "app-test", "type": "WebApp", "environment": "test", "status": "stopped"},
    {"name": "aks-prod", "type": "AKS", "environment": "prod", "status": "running"},
    {"name": "aks-dev", "type": "AKS", "environment": "dev", "status": "stopped"},
    {"name": "sql-prod", "type": "SQL", "environment": "prod", "status": "running"},
    {"name": "app-dev", "type": "WebApp", "environment": "dev", "status": "running"},
    {"name": "storage-test", "type": "Storage", "environment": "test", "status": "stopped"}
]

resource_count = {}
stopped_resources = []
env_count = {}
resouce_gp_statut = {}
resouce_cnt_environment = {}
running_res_percentage = {}
for resource in resources:
  resource_name = resource['name']
  resource_type = resource['type']
  resource_environment = resource['environment']
  resource_status = resource ['status']


  resource_count[resource_status] = resource_count.get(resource_status, 0) + 1
  env_count[resource_environment] = env_count.get(resource_environment, 0) + 1
  if  resource_status == 'stopped': 
    stopped_resources.append(resource_name )

  if resource_status not in resouce_gp_statut:
      resouce_gp_statut[resource_status] = []
  resouce_gp_statut[resource_status].append(resource_name)
  if resource_status == 'running' :
     resouce_cnt_environment[resource_environment] = resouce_cnt_environment.get(resource_environment, 0) + 1
  elif resource_environment not in resouce_cnt_environment:
     resouce_cnt_environment[resource_environment] = 0
  

print(env_count)

for environment, total in env_count.items():
   
   running = resouce_cnt_environment[environment]
   running_res_percentage[environment] = round( (running/total) * 100 ,2)

max_run_env = max( resouce_cnt_environment, key=resouce_cnt_environment.get)
print(resource_count)
print(stopped_resources)
print(resouce_gp_statut)
print(resouce_cnt_environment)
print(running_res_percentage)
print(max_run_env)









  