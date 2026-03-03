#!/usr/bin/env python3
"""
VLAN Discovery Script for Access Closet 1
Identifies existing VLANs on all 4 switches
"""

from netmiko import ConnectHandler
from netmiko.exceptions import NetMikoTimeoutException, NetMikoAuthenticationException
import json
from datetime import datetime

# Device inventory - Access Closet 1
SWITCHES = [
    {
        "device_type": "cisco_ios",
        "host": "10.10.1.11",
        "username": "Local-Admin",
        "password": "WGU123",
        "name": "Access-Switch-1"
    },
    {
        "device_type": "cisco_ios",
        "host": "10.10.1.12",
        "username": "Local-Admin",
        "password": "WGU123",
        "name": "Access-Switch-2"
    },
    {
        "device_type": "cisco_ios",
        "host": "10.10.1.13",
        "username": "Local-Admin",
        "password": "WGU123",
        "name": "Access-Switch-3"
    },
    {
        "device_type": "cisco_ios",
        "host": "10.10.1.14",
        "username": "Local-Admin",
        "password": "WGU123",
        "name": "Access-Switch-4"
    }
]

def discover_vlans(switch):
    """
    Connect to switch and retrieve existing VLANs
    """
    print(f"\n{'='*60}")
    print(f"Connecting to {switch['name']} ({switch['host']})...")
    
    try:
        # Connect to device
        connection = ConnectHandler(
            device_type=switch['device_type'],
            host=switch['host'],
            username=switch['username'],
            password=switch['password'],
            timeout=30
        )
        
        print(f"[SUCCESS] Connected to {switch['name']}")
        
        # Get VLAN information
        print("[*] Retrieving VLAN database...")
        vlan_output = connection.send_command("show vlan brief")
        
        # Get trunk information
        print("[*] Retrieving trunk configuration...")
        trunk_output = connection.send_command("show interfaces trunk")
        
        # Disconnect
        connection.disconnect()
        print(f"[INFO] Disconnected from {switch['name']}")
        
        return {
            "switch_name": switch['name'],
            "switch_ip": switch['host'],
            "timestamp": datetime.now().isoformat(),
            "vlans": vlan_output,
            "trunks": trunk_output,
            "status": "success"
        }
        
    except NetMikoTimeoutException:
        error_msg = f"Connection timeout to {switch['name']}"
        print(f"[ERROR] {error_msg}")
        return {
            "switch_name": switch['name'],
            "error": error_msg,
            "status": "failed"
        }
        
    except NetMikoAuthenticationException:
        error_msg = f"Authentication failed for {switch['name']}"
        print(f"[ERROR] {error_msg}")
        return {
            "switch_name": switch['name'],
            "error": error_msg,
            "status": "failed"
        }
        
    except Exception as e:
        error_msg = f"Unexpected error: {str(e)}"
        print(f"[ERROR] {error_msg}")
        return {
            "switch_name": switch['name'],
            "error": error_msg,
            "status": "failed"
        }

def main():
    """
    Main function - discover VLANs on all switches
    """
    print("="*60)
    print("VLAN DISCOVERY TOOL")
    print("Access Closet 1 - N-CoreA-01")
    print(f"Time: {datetime.now()}")
    print("="*60)
    
    results = []
    
    # Discover each switch
    for switch in SWITCHES:
        result = discover_vlans(switch)
        results.append(result)
    
    # Save results to file
    output_file = f"vlan_discovery_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    # Print summary
    print(f"\n{'='*60}")
    print("DISCOVERY SUMMARY")
    print(f"{'='*60}")
    
    success_count = sum(1 for r in results if r['status'] == 'success')
    print(f"Total switches: {len(results)}")
    print(f"Successful: {success_count}")
    print(f"Failed: {len(results) - success_count}")
    print(f"\nReport saved: {output_file}")

if __name__ == "__main__":
    main()