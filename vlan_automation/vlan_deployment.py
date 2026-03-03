#!/usr/bin/env python3
"""
VLAN Deployment Script for Access Closet 1
Creates User_Network, ACCT_Network, MGMT_Network, IT_Network
"""

from netmiko import ConnectHandler
from netmiko.exceptions import NetMikoTimeoutException, NetMikoAuthenticationException
from datetime import datetime

# VLAN configuration - one VLAN per switch
VLAN_CONFIG = {
    "Access-Switch-1": {
        "vlan_id": 10,
        "vlan_name": "User_Network",
        "access_ports": ["GigabitEthernet0/2", "GigabitEthernet0/3", "GigabitEthernet0/4"],
        "uplink": "GigabitEthernet0/1"
    },
    "Access-Switch-2": {
        "vlan_id": 20,
        "vlan_name": "ACCT_Network",
        "access_ports": ["GigabitEthernet0/2", "GigabitEthernet0/3"],
        "uplink": "GigabitEthernet0/1"
    },
    "Access-Switch-3": {
        "vlan_id": 30,
        "vlan_name": "MGMT_Network",
        "access_ports": ["GigabitEthernet0/2", "GigabitEthernet0/3"],
        "uplink": "GigabitEthernet0/1"
    },
    "Access-Switch-4": {
        "vlan_id": 40,
        "vlan_name": "IT_Network",
        "access_ports": ["GigabitEthernet0/2", "GigabitEthernet0/3", "GigabitEthernet0/4"],
        "uplink": "GigabitEthernet0/1"
    }
}

# Device inventory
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

def configure_switch(switch):
    """
    Configure VLAN on a single switch
    """
    switch_name = switch['name']
    config = VLAN_CONFIG[switch_name]
    vlan_id = config['vlan_id']
    vlan_name = config['vlan_name']
    
    print(f"\n{'='*60}")
    print(f"Configuring {switch_name}")
    print(f"VLAN {vlan_id}: {vlan_name}")
    print(f"{'='*60}")
    
    try:
        # Connect to switch
        connection = ConnectHandler(
            device_type=switch['device_type'],
            host=switch['host'],
            username=switch['username'],
            password=switch['password'],
            timeout=30
        )
        
        print("[SUCCESS] Connected")
        
        # Enter enable mode
        connection.enable()
        print("[INFO] Entered enable mode")
        
        # Build configuration commands
        commands = []
        
        # Create VLAN
        print(f"[STEP 1] Creating VLAN {vlan_id} ({vlan_name})...")
        commands.extend([
            f"vlan {vlan_id}",
            f"name {vlan_name}",
            "exit"
        ])
        
        # Configure access ports
        print(f"[STEP 2] Configuring access ports...")
        for port in config['access_ports']:
            commands.extend([
                f"interface {port}",
                "switchport mode access",
                f"switchport access vlan {vlan_id}",
                "spanning-tree portfast",
                "no shutdown",
                "exit"
            ])
            print(f"  - Port {port} set to VLAN {vlan_id}")
        
        # Configure trunk uplink
        print(f"[STEP 3] Configuring trunk uplink {config['uplink']}...")
        commands.extend([
            f"interface {config['uplink']}",
            "switchport trunk encapsulation dot1q",
            "switchport mode trunk",
            f"switchport trunk allowed vlan add {vlan_id}",
            "switchport trunk native vlan 99",
            "no shutdown",
            "exit"
        ])
        
        # Send configuration
        print("[STEP 4] Sending configuration...")
        output = connection.send_config_set(commands)
        
        # Save configuration
        print("[STEP 5] Saving configuration...")
        connection.save_config()
        
        # Verify
        print("[STEP 6] Verifying configuration...")
        verify = connection.send_command(f"show vlan id {vlan_id}")
        
        # Disconnect
        connection.disconnect()
        print(f"[SUCCESS] Configuration complete for {switch_name}")
        
        return {
            "switch": switch_name,
            "vlan_id": vlan_id,
            "vlan_name": vlan_name,
            "status": "success",
            "verification": verify
        }
        
    except NetMikoTimeoutException:
        error = f"Connection timeout to {switch_name}"
        print(f"[ERROR] {error}")
        return {"switch": switch_name, "status": "failed", "error": error}
        
    except NetMikoAuthenticationException:
        error = f"Authentication failed for {switch_name}"
        print(f"[ERROR] {error}")
        return {"switch": switch_name, "status": "failed", "error": error}
        
    except Exception as e:
        error = f"Error: {str(e)}"
        print(f"[ERROR] {error}")
        return {"switch": switch_name, "status": "failed", "error": error}

def main():
    """
    Deploy VLANs to all switches
    """
    print("="*60)
    print("VLAN DEPLOYMENT AUTOMATION")
    print("Access Closet 1 - N-CoreA-01")
    print(f"Time: {datetime.now()}")
    print("="*60)
    
    print("\nTarget VLANs:")
    for name, config in VLAN_CONFIG.items():
        print(f"  {name}: VLAN {config['vlan_id']} - {config['vlan_name']}")
    
    results = []
    
    # Configure each switch
    for switch in SWITCHES:
        result = configure_switch(switch)
        results.append(result)
    
    # Summary
    print(f"\n{'='*60}")
    print("DEPLOYMENT SUMMARY")
    print(f"{'='*60}")
    
    for r in results:
        status = "✓ SUCCESS" if r['status'] == 'success' else "✗ FAILED"
        print(f"{status}: {r['switch']}")
        if r['status'] == 'success':
            print(f"         VLAN {r['vlan_id']} ({r['vlan_name']})")
        else:
            print(f"         Error: {r.get('error', 'Unknown')}")
    
    # Save report
    success_count = sum(1 for r in results if r['status'] == 'success')
    print(f"\nTotal: {len(results)} | Success: {success_count} | Failed: {len(results) - success_count}")

if __name__ == "__main__":
    main()