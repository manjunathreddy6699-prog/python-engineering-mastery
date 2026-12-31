def validate_resource(resource):

    valid_environments = ['dev', 'test', 'stage', 'prod']
    valid_status = ['running', 'stopped']

    if not isinstance(resource,dict):
        raise TypeError(' invalid type for : resource')
    
    s1 = set(['id', 'name', 'environment', 'status'])
    s2 = set(resource.keys())
    if not s1.issubset(s2):
        raise KeyError('invalied keys')

    if resource['environment'] not in valid_environments:
        raise ValueError('invalid enviroment')
    if resource['status'] not in valid_status:
        raise ValueError('invalid status')

    return True


   
