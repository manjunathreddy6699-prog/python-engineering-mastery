class CloudResource:

    def __init__(self,name,subscription_id,resource_group,location,tags ):
        self.name= name
        self.subscription_id= subscription_id
        self.resource_group = resource_group
        self.location = location
        self.tags = tags
        self.resource_id = None
        self.status= 'pending'

    def display_details(self):
        print(f'Resource Name: {self.name} \n',
              f'Subscription Id: {self.subscription_id}\n',
              f'Resource Group: {self.resource_group}\n',
              f'Resource Location: {self.location}\n',
              f'Resource Tags: {self.tags}\n',
              f'Resource ID: {self.resource_id}\n',
              f'Resource Status: {self.status}'

              )