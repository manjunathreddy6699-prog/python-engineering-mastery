
class CloudResource():
    def __init__(self, name, environment, vm_size):
        super().__init__(name, environment)
        self.vm_size = vm_size

    def deploy(self):
        print(" It is from CloudResource class")

class AzureResource(CloudResource):
    def __init__(self, name, region):
        self.name = name
        self.region = region

    def deploy(self):
        print(" It is from AzureResource class")
        super().deploy()
    def display_details(self):
        print(f"Resource Name: {self.name}")
        print(f"Resource Region: {self.region}")


class MonitoringResource(CloudResource):

    def deploy(self):
        print(" It is from Monitoring class")
        super().deploy()
    def enable_monitoring(self):
        print('Azure monitoring enabled')


class ProductionAKSCluster(AzureResource,MonitoringResource):
    def __init__(self, name, region,node_count ):
        super().__init__(name, region)
        self.node_count = node_count

    def deploy(self):
        print(" It is from ProductionAKSCluster class")
        super().deploy()

    def deploy_cluster(self):
        print(f"{self.name} cluster is deploying ...")

    def scale_cluster(self):
        print(f"Scaling AKS cluster: {self.name}")
        print(f"Current node count: {self.node_count}")
    


class Employee:
    pass

def validate_resource_instance(resource):
        return isinstance(resource,CloudResource)

def validate_resource_class(resource):
        return issubclass(resource,CloudResource)


f1 = validate_resource_instance(ProductionAKSCluster())
print(f1)
f2 = validate_resource_class(ProductionAKSCluster())
print(f2)
