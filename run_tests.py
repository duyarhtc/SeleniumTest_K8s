        print(f"Retrying in {WAIT_INTERVAL} seconds...")
        time.sleep(WAIT_INTERVAL)
    print("Tests failed after max retries.")
    return False

def main():
    # 1. Deploy
    deploy_k8s_resources()

    # 2. Wait for Chrome Node
    if not wait_for_pod("app=chrome-node"):
        sys.exit(1)

    # 3. Wait for Test Controller
    if not wait_for_pod("app=test-controller"):
        sys.exit(1)

    # 4. Get pod names
    chrome_pod = get_pod_name("app=chrome-node")
    controller_pod = get_pod_name("app=test-controller")

    if not chrome_pod or not controller_pod:
        print("Error: Could not find pods")
        sys.exit(1)

    # 5. Execute tests
    execute_tests(controller_pod, chrome_pod)

if __name__ == "__main__":
    main()

"run_tests.py" 88L, 2760B                                                                                                                   88,0-1        Bot










