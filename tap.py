def factorial(n):
    """Calculate the factorial of n."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


    # PromQL query to get free memory:
    # node_memory_MemFree_bytes{job="node"} / 1024 / 1024 / 1024
    # This returns free memory in GB for nodes with job label "node"