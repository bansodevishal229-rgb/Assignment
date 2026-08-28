def min_containers(shipments, container_limits):
    total_units = sum(shipments)

    container_limits.sort(reverse=True)

    current_capacity = 0
    containers_used = 0

    for capacity in container_limits:
        current_capacity += capacity
        containers_used += 1

        if current_capacity >= total_units:
            return containers_used

    return -1


shipments = [10, 20, 30]
container_limits = [15, 15, 20, 10]

print(min_containers(shipments, container_limits))

