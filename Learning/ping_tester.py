#!/usr/bin/env python3
"""
Network Ping Tester
A tool to test IP addresses, IP ranges, or comma-delimited lists to check if hosts are up.
"""

import ipaddress
import subprocess
import sys
import platform
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
from typing import List, Set, Tuple


class NetworkPingTester:
    def __init__(self, timeout: int = 1, max_workers: int = 10):
        """
        Initialize the ping tester.

        Args:
            timeout: Timeout in seconds for each ping
            max_workers: Maximum number of concurrent ping operations
        """
        self.timeout = timeout
        self.max_workers = max_workers
        self.is_windows = platform.system().lower() == "windows"

    def ping_host(self, ip: str) -> Tuple[str, bool]:
        """
        Ping a single host and return whether it's up.

        Args:
            ip: IP address to ping

        Returns:
            Tuple of (ip, is_up)
        """
        try:
            # Determine ping command based on OS
            if self.is_windows:
                cmd = ["ping", "-n", "1", "-w", str(self.timeout * 1000), ip]
            else:
                cmd = ["ping", "-c", "1", "-W", str(self.timeout), ip]

            # Execute ping command
            result = subprocess.run(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=self.timeout + 1
            )

            return (ip, result.returncode == 0)

        except (subprocess.TimeoutExpired, subprocess.CalledProcessError, FileNotFoundError):
            return (ip, False)
        except Exception as e:
            print(f"Error pinging {ip}: {e}")
            return (ip, False)

    def parse_ip_input(self, input_str: str) -> Set[str]:
        """
        Parse input string to extract IP addresses.

        Args:
            input_str: Input string containing IP addresses, ranges, or comma-delimited lists

        Returns:
            Set of unique IP addresses
        """
        ips = set()

        # Split by comma and clean up
        parts = [part.strip() for part in input_str.split(',')]

        for part in parts:
            if not part:
                continue

            # Check if it's an IP range (contains '-')
            if '-' in part:
                try:
                    range_ips = self._parse_ip_range(part)
                    ips.update(range_ips)
                except ValueError as e:
                    print(f"Invalid IP range '{part}': {e}")
                    continue
            else:
                # Single IP address
                try:
                    ip = ipaddress.ip_address(part)
                    ips.add(str(ip))
                except ValueError as e:
                    print(f"Invalid IP address '{part}': {e}")
                    continue

        return ips

    def _parse_ip_range(self, range_str: str) -> Set[str]:
        """
        Parse IP range in format like '192.168.1.1-192.168.1.254' or '192.168.1.1-254'.

        Args:
            range_str: IP range string

        Returns:
            Set of IP addresses in the range
        """
        if '-' not in range_str:
            raise ValueError("Range must contain '-'")

        parts = range_str.split('-')
        if len(parts) != 2:
            raise ValueError("Invalid range format")

        start_ip = parts[0].strip()
        end_part = parts[1].strip()

        # Try to parse as full IP range
        try:
            end_ip = end_part
            start = ipaddress.ip_address(start_ip)
            end = ipaddress.ip_address(end_ip)

            if start > end:
                start, end = end, start

            ips = set()
            current = start
            while current <= end:
                ips.add(str(current))
                current += 1

            return ips

        except ValueError:
            # Try to parse as partial IP range (e.g., 192.168.1.1-254)
            try:
                # Split the start IP to get the network part
                start_parts = start_ip.split('.')
                if len(start_parts) != 4:
                    raise ValueError("Invalid IP format")

                # Replace the last octet with the range
                start_parts[-1] = '0'  # Start from 0
                network_base = '.'.join(start_parts[:-1])

                start = ipaddress.ip_address(f"{network_base}.{start_parts[-1]}")
                end = ipaddress.ip_address(f"{network_base}.{end_part}")

                if start > end:
                    start, end = end, start

                ips = set()
                current = start
                while current <= end:
                    ips.add(str(current))
                    current += 1

                return ips

            except ValueError as e:
                raise ValueError(f"Invalid range format: {e}")

    def test_network(self, input_str: str) -> List[str]:
        """
        Test all IP addresses in the input and return those that are up.

        Args:
            input_str: Input string containing IP addresses, ranges, or comma-delimited lists

        Returns:
            List of IP addresses that are up
        """
        print(f"Parsing input: {input_str}")
        ips = self.parse_ip_input(input_str)

        if not ips:
            print("No valid IP addresses found in input.")
            return []

        print(f"Testing {len(ips)} IP addresses...")
        print("=" * 50)

        up_hosts = []

        # Use ThreadPoolExecutor for concurrent pinging
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit all ping tasks
            future_to_ip = {executor.submit(self.ping_host, ip): ip for ip in ips}

            # Process results as they complete
            for future in as_completed(future_to_ip):
                ip, is_up = future.result()
                status = "UP" if is_up else "DOWN"
                print(f"{ip:<15} - {status}")

                if is_up:
                    up_hosts.append(ip)

        return up_hosts

    def print_summary(self, up_hosts: List[str], total_tested: int):
        """
        Print a summary of the ping test results.

        Args:
            up_hosts: List of IP addresses that are up
            total_tested: Total number of IP addresses tested
        """
        print("\n" + "=" * 50)
        print("SUMMARY")
        print("=" * 50)
        print(f"Total IPs tested: {total_tested}")
        print(f"Hosts UP: {len(up_hosts)}")
        print(f"Hosts DOWN: {total_tested - len(up_hosts)}")

        if up_hosts:
            print(f"\nUP hosts:")
            for ip in sorted(up_hosts, key=lambda x: ipaddress.ip_address(x)):
                print(f"  {ip}")
        else:
            print("\nNo hosts are currently UP.")


def main():
    """Main function to run the network ping tester."""
    parser = argparse.ArgumentParser(
        description="Test IP addresses, ranges, or comma-delimited lists to check if hosts are up.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python network_ping_tester.py 192.168.1.1
  python network_ping_tester.py "192.168.1.1-192.168.1.254"
  python network_ping_tester.py "192.168.1.1-254"
  python network_ping_tester.py "192.168.1.1,192.168.1.100,192.168.1.200"
  python network_ping_tester.py "10.0.0.1-10.0.0.10,192.168.1.1-192.168.1.5"
        """
    )

    parser.add_argument(
        "input",
        help="IP address, range, or comma-delimited list (use quotes for ranges)"
    )

    parser.add_argument(
        "-t", "--timeout",
        type=int,
        default=1,
        help="Timeout in seconds for each ping (default: 1)"
    )

    parser.add_argument(
        "-w", "--workers",
        type=int,
        default=10,
        help="Maximum number of concurrent ping operations (default: 10)"
    )

    args = parser.parse_args()

    # Create tester instance
    tester = NetworkPingTester(timeout=args.timeout, max_workers=args.workers)

    # Test the network
    up_hosts = tester.test_network(args.input)

    # Print summary
    total_tested = len(tester.parse_ip_input(args.input))
    tester.print_summary(up_hosts, total_tested)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nPing test interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)