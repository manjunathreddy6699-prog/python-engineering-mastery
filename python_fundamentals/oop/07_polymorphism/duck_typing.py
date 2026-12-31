class AzureVM():
    def deploy(self):
        print('Deploying Azure Virtual Machine')
class AKSCluster():
    def deploy(self):
            print('Deploying AKS Cluster')
class StorageAccount():
    def deploy(self):
            print('Deploying Azure Storage Account')

def deploy_resource(resource):
     resource.deploy()


vm = AzureVM()
aks = AKSCluster()
sa = StorageAccount()
deploy_resource(vm)
deploy_resource(aks)
deploy_resource(sa)
