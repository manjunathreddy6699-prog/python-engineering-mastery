class CloudResource:
    provider = "Azure"
    organization = "Engineering"

    def __init__(self, name,resource_type,environment,region):
        self.name = name
        self.resource_type = resource_type
        self.environment = environment
        self.region = region


    def display_details(self):
        print(f"Resource Name: {self.name}")
        print(f"Resource Type: {self.resource_type}")
        print(f"Resource Environment: {self.environment}")
        print(f"Resource Provider: {self.provider}")
        print(f"Resource Region: {self.region}")
        print(f"Resource Organization: {self.organization}")

vm_obj = CloudResource('vm-dev-001', 'Virtual Machine', 'dev','south india')
sa_obj = CloudResource('storage-prod-001', 'Storage Account', 'prod', 'south india')
aks_obj = CloudResource('aks-test-001', 'Kubernetes Service', 'test', 'south india')

print()
vm_obj.display_details()
sa_obj.display_details()
aks_obj.display_details()
print()

CloudResource.organization = "Platform Engineering"
vm_obj.region= "West Europe"
vm_obj.display_details()
sa_obj.display_details()
aks_obj.display_details()


