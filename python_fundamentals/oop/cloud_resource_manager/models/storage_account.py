from models.cloud_resource import CloudResource

class StorageAccount(CloudResource):

    def __init__(self, name, subscription_id, resource_group, location, tags,storage_account_type,access_tier,replication_type,account_kind):
        super().__init__(name, subscription_id, resource_group, location, tags)
        self.storage_account_type = storage_account_type
        self.access_tier = access_tier
        self.replication_type = replication_type
        self.account_kind= account_kind