import os
import docker

def rollback_service(service_name: str, previous_tag: str):
    """
    Rollback a Docker container/service to a previous image tag.
    """
    client = docker.from_env()
    try:
        container = client.containers.get(service_name)
        print(f"Stopping container {service_name}...")
        container.stop()
        print(f"Removing container {service_name}...")
        container.remove()
    except docker.errors.NotFound:
        print(f"Container {service_name} not found. Proceeding to start new one.")
    image_name = f"{service_name}:{previous_tag}"
    print(f"Starting container {service_name} with image {image_name}...")
    client.containers.run(image_name, name=service_name, detach=True)
    print(f"Rollback complete.")
