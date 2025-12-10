def _query_cpu() -> int | None:
    """Try to determine number of CPUs allotted in a docker container.

    This is based on discussion and copied from suggestions in
    https://bugs.python.org/issue36054.
    """
    cpu_quota, avail_cpu = None, None
    if Path('/sys/fs/cgroup/cpu/cpu.cfs_quota_us').is_file():
        with open('/sys/fs/cgroup/cpu/cpu.cfs_quota_us', encoding='utf-8') as file:
            cpu_quota = int(file.read().rstrip())
    if cpu_quota is not None and cpu_quota != -1 and Path('/sys/fs/cgroup/cpu/cpu.cfs_period_us').is_file():
        with open('/sys/fs/cgroup/cpu/cpu.cfs_period_us', encoding='utf-8') as file:
            cpu_period = int(file.read().rstrip())
        avail_cpu = max(int(cpu_quota / cpu_period), 1)  # Ensure avail_cpu is at least 1
    elif Path('/sys/fs/cgroup/cpu/cpu.shares').is_file():
        with open('/sys/fs/cgroup/cpu/cpu.shares', encoding='utf-8') as file:
            cpu_shares = int(file.read().rstrip())
        avail_cpu = max(int(cpu_shares / 1024), 1)  # Ensure avail_cpu is at least 1
    return avail_cpu
