class CloudResource:
    def __init__(self, name, resource_type):
        self.name = name
        self.resource_type = resource_type
        self.status = 'stopped'

    def start_resource(self):
        self.status = 'running'

    def display_details(self):
        print(f"Resource Name: {self.name}")
        print(f"Resource Type: {self.resource_type}")
        print(f"Resource status: {self.status}")


vm_obj = CloudResource('vm-dev-001', 'Virtual Machine',)
sa_obj= CloudResource('storage-prod-001', 'Storage Account', )
aks_obj = CloudResource('aks-dev-001', 'Kubernetes Service',)
vm_obj.start_resource()
aks_obj.start_resource()
vm_obj.display_details()
sa_obj.display_details()
aks_obj.display_details()