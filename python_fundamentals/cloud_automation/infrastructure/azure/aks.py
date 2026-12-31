
from utils.validators import validate_resource

def create_cluster(resource):

    
    if  validate_resource(resource):
        resource_name = resource['name']
        resource_environment = resource['environment']
        
        print('Resource validation successful')
        print(f'Creating AKS cluster: {resource_name}')
        print(f'Environment: {resource_environment}')
        print('Cluster creation completed')

