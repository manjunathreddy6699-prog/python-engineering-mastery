
import math


def filter_cloud_resources(
    resources,
    environment=None,
    status=None,
    resource_type=None,
    min_cost=None,
    max_cost=None
):
    resource_list = []

    valid_environments = ['dev', 'test', 'stage', 'prod']
    valid_resource_types = ['AKS', 'Storage', 'WebApp', 'SQL']
    valid_resource_statuses = ['stopped', 'running', 'maintenance']

    # 1. Validate environment
    if environment is not None:
        if not isinstance(environment, str):
            raise TypeError("Invalid type for: environment")

        if environment not in valid_environments:
            raise ValueError(f"Unsupported environment: {environment}")

    # 2. Validate status
    if status is not None:
        if not isinstance(status, str):
            raise TypeError("Invalid type for: status")

        if status not in valid_resource_statuses:
            raise ValueError(f"Unsupported status: {status}")

    # 3. Validate resource type
    if resource_type is not None:
        if not isinstance(resource_type, str):
            raise TypeError("Invalid type for: resource_type")

        if resource_type not in valid_resource_types:
            raise ValueError(f"Unsupported resource type: {resource_type}")

    # 4. Validate minimum cost
    if min_cost is not None:
        if isinstance(min_cost, bool) or not isinstance(min_cost, (int, float)):
            raise TypeError("min_cost must be an integer or float")

        if not math.isfinite(min_cost):
            raise ValueError("min_cost must be finite")

        if min_cost < 0:
            raise ValueError("min_cost cannot be negative")

    # 5. Validate maximum cost
    if max_cost is not None:
        if isinstance(max_cost, bool) or not isinstance(max_cost, (int, float)):
            raise TypeError("max_cost must be an integer or float")

        if not math.isfinite(max_cost):
            raise ValueError("max_cost must be finite")

        if max_cost < 0:
            raise ValueError("max_cost cannot be negative")

    # 6. Validate cost range
    if min_cost is not None and max_cost is not None:
        if min_cost > max_cost:
            raise ValueError("min_cost cannot be greater than max_cost")

    # 7. Filter resources
    for resource in resources:
        resource_name = resource['name']
        resource_env = resource['environment']
        resource_status = resource['status']
        resource_cost = resource['monthly_cost']
        resource_type_value = resource['type']

        if (
            (environment is None or resource_env == environment)
            and (status is None or resource_status == status)
            and (resource_type is None or resource_type_value == resource_type)
            and (min_cost is None or resource_cost >= min_cost)
            and (max_cost is None or resource_cost <= max_cost)
        ):
            resource_list.append(resource_name)

    return resource_list
