# subnet_calc.py
import ipaddress

def network_info(network_cidr):
    """
    Given '192.168.1.0/24' returns dict with network, netmask, broadcast, hosts, total_hosts
    """
    net = ipaddress.ip_network(network_cidr, strict=False)
    info = {
        'network': str(net.network_address),
        'netmask': str(net.netmask),
        'broadcast': str(net.broadcast_address),
        'prefixlen': net.prefixlen,
        'total_hosts': net.num_addresses - 2 if net.num_addresses >= 2 else net.num_addresses,
        'hosts_example': [str(next(iter(net.hosts())))] if net.num_addresses > 2 else []
    }
    # list first 5 hosts (if IPv4)
    try:
        hosts = list(net.hosts())
        info['hosts_sample'] = [str(h) for h in hosts[:5]]
    except Exception:
        info['hosts_sample'] = []
    return info

def split_subnets(network_cidr, new_prefix):
    """
    Split a given network into subnets with new_prefix (e.g., /24 -> /26)
    Returns list of subnet cidrs.
    """
    net = ipaddress.ip_network(network_cidr, strict=False)
    if new_prefix < net.prefixlen:
        raise ValueError("new_prefix must be larger than existing prefix")
    subs = list(net.subnets(new_prefix=new_prefix))
    return [str(s) for s in subs]