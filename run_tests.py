#!/usr/bin/env python3
import subprocess
import time
import sys

NODE_COUNT = 1
DEPLOYMENTS = ["k8s/controller-deployment.yaml", "k8s/node-deployment.yaml"]
SERVICE = "k8s/service.yaml"
TESTS_PATH = "tests/"
MAX_RETRIES = 5
WAIT_INTERVAL = 10  # seconds

def run_cmd(cmd):
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(result.stdout)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {e.cmd}\n{e.stderr}")
        return None

def deploy_k8s_resources():
    print("Deleting old Chrome Node pods if any...")
    run_cmd(["kubectl", "delete", "pod", "-l", "app=chrome-node", "--ignore-not-found"])

    for deploy in DEPLOYMENTS:
        print(f"Applying {deploy}")
        run_cmd(["kubectl", "apply", "-f", deploy])

    print(f"Applying {SERVICE}")
    run_cmd(["kubectl", "apply", "-f", SERVICE])

def wait_for_pod(label_selector):
    print(f"Waiting for pod with label {label_selector} to be Running...")
    for _ in range(MAX_RETRIES * 6):  # retry for ~1 min
        output = run_cmd(["kubectl", "get", "pods", "-l", label_selector, "-o", "jsonpath={.items[0].status.phase}"])
        if output and output.strip() == "Running":
            print(f"Pod {label_selector} is ready!")
            return True
        time.sleep(WAIT_INTERVAL)
    print(f"Timeout waiting for pod {label_selector}")
    return False

def get_pod_name(label_selector):
    output = run_cmd(["kubectl", "get", "pods", "-l", label_selector, "-o", "jsonpath={.items[0].metadata.name}"])
    if output:
        return output.strip()
    return None

def execute_tests(controller_pod, chrome_pod):
    for attempt in range(1, MAX_RETRIES + 1):
        print(f"Running tests (attempt {attempt})...")
        cmd = ["kubectl", "exec", controller_pod, "--", "pytest", "-v", "-s", TESTS_PATH]
        output = run_cmd(cmd)
        if output:
            print("Tests executed successfully!")
            return True
        print(f"Retrying in {WAIT_INTERVAL} seconds...")
        time.sleep(WAIT_INTERVAL)
    print("Tests failed after max retries.")
    return False

def main():
    deploy_k8s_resources()

    if not wait_for_pod("app=chrome-node"):
        sys.exit(1)

    if not wait_for_pod("app=test-controller"):
        sys.exit(1)

    chrome_pod = get_pod_name("app=chrome-node")
    controller_pod = get_pod_name("app=test-controller")

    if not chrome_pod or not controller_pod:
        print("Error: Could not find pods")
        sys.exit(1)

    execute_tests(controller_pod, chrome_pod)

if __name__ == "__main__":
    main()
