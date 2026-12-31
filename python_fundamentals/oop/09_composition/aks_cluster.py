class AzureNetwork:

    def __init__(self,vnet_name):
        self.vnet_name = vnet_name

    def configure_network(self):
        print(f'Vnet Name: {self.vnet_name}')
        print(' configuring the Azure network for this resource... ')

class CustomNetwork:

    def __init__(self,vnet_name):
        self.vnet_name = vnet_name

    def configure_network(self):
        print(f'Vnet Name: {self.vnet_name}')
        print(' configuring the Custom network for this resource... ')


class Monitoring:

    def __init__(self,workspace_name):
        self.workspace_name = workspace_name

    def enable_monitoring(self):
        print(f'Workspace Name: {self.workspace_name}')
        print(' configuring the monitoring workspace for this resource... ')

class AKSCluster:

    def __init__(self,cluster_name,network,monitoring):
        self.cluster_name = cluster_name
        self.network= network
        self.monitoring = monitoring

    def deploy_cluster(self):
        self.network.configure_network()
        self.monitoring.enable_monitoring()
        print(f'AKS {self.cluster_name} deployment is completed')


azure_newtwork = AzureNetwork('vnet-prod-india')
monitoring = Monitoring('law-prod-monitoring')
custom_network = CustomNetwork('vnet-prod-india')

obj = AKSCluster('aks-prod-001',azure_newtwork,monitoring)
obj2 = AKSCluster('aks-test-001',custom_network,monitoring)

obj.deploy_cluster()
obj2.deploy_cluster()
print(obj.monitoring is obj2.monitoring)