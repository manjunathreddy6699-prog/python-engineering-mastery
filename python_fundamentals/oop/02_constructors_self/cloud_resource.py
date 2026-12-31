class CloudResource():
    def __init__(self,name, resource_type):
        self.name = name
        self.resource_type = resource_type


vm_obj = CloudResource('vm-dev-001','Virtual Machine')
sa_obj = CloudResource('storage-prod-001', 'Storage Account')
aks_obj = CloudResource('aks-dev-001', 'Kubernetes Service')

print(vm_obj.name,vm_obj.resource_type)
print(sa_obj.name,sa_obj.resource_type)
print(aks_obj.name,aks_obj.resource_type)
