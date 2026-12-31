from models.cloud_resource import CloudResource

class AKSCluster(CloudResource):

    def __init__(self, name, subscription_id, resource_group, location, tags, kubernetes_version,node_count,node_pool_name,vm_size):
        super().__init__(name, subscription_id, resource_group, location, tags)
        self.kubernetes_version = kubernetes_version
        self.node_count = node_count
        self.node_pool_name = node_pool_name
        self.vm_size = vm_size
        

