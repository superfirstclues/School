#!/usr/bin/env python3
"""
Verification Script - Confirms VLAN deployment
"""

from netmiko import ConnectHandler
from netmiko.exceptions import NetMikoTimeoutException, NetMikoAuthenticationException
from datetime import datetime

SWITCHES = [
    {"device_type": "cisco_ios", "host": "10.10.1.11", "username": "Local-Admin", "password": "WGU123", "name": "Access-Switch-1", "vlan": 10, "vlan_name": "User_Network"},
    {"device_type": "cisco_ios", "host": "10.10.1.12", "username": "Local-Admin", "password": "WGU123", "name": "Access-Switch-2", "vlan": 20, "vlan_name": "ACCT_Network"},
    {"device_type": "cisco_ios", "host": "10.10.1.13", "username": "Local-Admin", "password": "WGU123", "name": "Access-Switch-3", "vlan": 30, "vlan_name": "MGMT_Network"},
    {"device_type": "cisco_ios", "host": "10.10.1.14", "username": "Local-Admin", "password": "WGU123", "name": "Access-Switch-4", "vlan": 40, "vlan_name": "IT_Network"}
]

def verify_switch(switch):
    """
    Verify VLAN exists on switch
    """
    print(f"\nVerifying {switch['name']}...")
    
    try:
        connection = ConnectHandler(
            device_type=switch['device_type'],
            host=switch['host'],
            username=switch['username'],
            password=switch['password'],
            timeout=30
        )
        
        # Check VLAN
        vlan_output = connection.send_command(f"show vlan id {switch['vlan']}")
        
        # Check trunk
        trunk_output = connection.send_command("show interfaces trunk")
        
        connection.disconnect()
        
        # Determine if successful
        success = str(switch['vlan']) in vlan_output and switch['vlan_name'] in vlan_output
        
        status = "✓ VERIFIED" if success else "✗ FAILED"
        print(f"[{status}] VLAN {switch['vlan']} ({switch['vlan_name']})")
        
        return {
            "switch": switch['name'],
            "expected_vlan": switch['vlan'],
            "expected_name": switch['vlan_name'],
            "status": "verified" if success else "failed",
            "vlan_output": vlan_output[:200]
        }
        
    except Exception as e:
        print(f"[✗ ERROR] {str(e)}")
        return {
            "switch": switch['name'],
            "status": "error",
            "error": str(e)
        }

def main():
    print("="*60)
    print("VLAN DEPLOYMENT VERIFICATION")
    print(f"Time: {datetime.now()}")
    print("="*60)
    
    results = [verify_switch(s) for s in SWITCHES]
    
    print(f"\n{'='*60}")
    print("FINAL RESULTS")
    print(f"{'='*60}")
    
    all_passed = all(r['status'] == 'verified' for r in results)
    
    for r in results:
        print(f"{r['switch']}: {r['status'].upper()}")
    
    print(f"\nOverall: {'ALL TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}")

if __name__ == "__main__":
    main()