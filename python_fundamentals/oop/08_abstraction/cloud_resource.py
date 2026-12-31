from abc import ABC, abstractmethod

class CloudResource(ABC):

    def __init__(self,name,environment):
        self.name = name
        self.environment = environment

    @abstractmethod
    def deploy(self):
        print(f"{self.name} is deplying in {self.environment}")

    @abstractmethod
    def destroy(self):
        pass

    def display_details(self):
        print(f"Resource Name: {self.name}")
        print(f"Resource Environment: {self.environment}")


class AzureVM(CloudResource):

    def __init__(self, name, environment):
        super().__init__(name, environment)

    def deploy(self):
        print(f"{self.name} is deplying in {self.environment}")
    def destroy(self):
        print(f"{self.name} is destroying  in {self.environment}")

class AKSCluster(CloudResource):
    def __init__(self, name, environment):
        super().__init__(name, environment)

    def deploy(self):
            print(f"{self.name} is deplying in {self.environment}")
    def destroy(self):
        print(f"{self.name} is destroying  in {self.environment}")


vm = AzureVM('vm-dev-001','dev')
aks = AKSCluster('aks-prod-001','prod')

vm.display_details()
aks.display_details()
vm.deploy()
vm.destroy()
aks.deploy()
aks.destroy()

a = CloudResource('aks-prod-001','prod')
