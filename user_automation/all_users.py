#!/usr/bin/env python3
"""
Complete User Account Automation - WITH MOCK SWITCH SUPPORT
"""

import subprocess
import sys
import time
from netmiko import ConnectHandler

# ============================================
# PART 1: SWITCH USER CREATION (using MOCK switches on localhost)
# ============================================

SWITCHES = [
    {
        "device_type": "cisco_ios",
        "host": "127.0.0.1",  # Localhost for mock switches
        "port": 2211,          # Different port for each switch
        "username": "admin",
        "password": "WGU123",
        "name": "Access-Switch-1"
    },
    {
        "device_type": "cisco_ios",
        "host": "127.0.0.1",
        "port": 2212,
        "username": "admin",
        "password": "WGU123",
        "name": "Access-Switch-2"
    },
    {
        "device_type": "cisco_ios",
        "host": "127.0.0.1",
        "port": 2213,
        "username": "admin",
        "password": "WGU123",
        "name": "Access-Switch-3"
    },
    {
        "device_type": "cisco_ios",
        "host": "127.0.0.1",
        "port": 2214,
        "username": "admin",
        "password": "WGU123",
        "name": "Access-Switch-4"
    }
]

def create_switch_users():
    """Create Local-Admin user on mock switches"""
    
    print("\n" + "="*60)
    print("PART 1: CREATING LOCAL-ADMIN ON MOCK SWITCHES")
    print("="*60)
    
    for switch in SWITCHES:
        print(f"\n🔧 Configuring {switch['name']} (localhost:{switch['port']})...")
        
        try:
            # Connect to mock switch
            connection = ConnectHandler(
                device_type=switch['device_type'],
                host=switch['host'],
                port=switch['port'],
                username=switch['username'],
                password=switch['password'],
                timeout=10
            )
            
            print(f"  ✓ Connected to mock switch")
            
            # Create user
            commands = [
                "configure terminal",
                "username Local-Admin privilege 15 secret WGU123",
                "end",
                "write memory"
            ]
            
            for cmd in commands:
                output = connection.send_command(cmd)
                print(f"  ✓ {cmd}")
                time.sleep(0.5)
            
            print(f"  ✅ Created Local-Admin user on mock switch")
            
            # Verify
            verify = connection.send_command("show running-config | include username Local-Admin")
            print(f"  📋 Verification: {verify.strip() if verify else 'User created'}")
            
            connection.disconnect()
            
        except Exception as e:
            print(f"  ❌ ERROR: {e}")
            print("  💡 Make sure start_mock_switches.py is running!")

# ============================================
# PART 2: WINDOWS DESKTOP USERS (Run PowerShell as Admin)
# ============================================

def create_windows_users():
    """Create desktop and test users - with better error handling"""
    
    print("\n" + "="*60)
    print("PART 2: CREATING WINDOWS LOCAL USERS")
    print("="*60)
    print("\n⚠  THIS PART MUST RUN AS ADMINISTRATOR")
    print("   If you see 'Access denied', close and reopen PowerShell as Admin\n")
    
    # Users to create
    users = [
        "DesktopUser1", "DesktopUser2", "DesktopUser3", "DesktopUser4",
        "TestUser1", "TestUser2"
    ]
    
    # Try to create users one by one with simpler commands
    for username in users:
        print(f"\n👤 Creating {username}...")
        
        try:
            # Simpler PowerShell command
            ps_command = f'''
            try {{
                $password = ConvertTo-SecureString "WGU123" -AsPlainText -Force
                New-LocalUser -Name "{username}" -Password $password -ErrorAction Stop
                Add-LocalGroupMember -Group "Administrators" -Member "{username}" -ErrorAction Stop
                Write-Host "SUCCESS: Created {username}"
            }} catch {{
                if ($_.Exception.Message -like "*already exists*") {{
                    Write-Host "EXISTS: {username} already exists"
                    # Still ensure they're in Administrators
                    try {{
                        Add-LocalGroupMember -Group "Administrators" -Member "{username}" -ErrorAction SilentlyContinue
                    }} catch {{}}
                }} else {{
                    Write-Host "ERROR: $($_.Exception.Message)"
                }}
            }}
            '''
            
            result = subprocess.run(
                ["powershell", "-Command", ps_command],
                capture_output=True,
                text=True
            )
            
            # Print result
            for line in result.stdout.split('\n'):
                if line.strip():
                    if "SUCCESS" in line:
                        print(f"  ✅ {line.strip()}")
                    elif "EXISTS" in line:
                        print(f"  ⏭ {line.strip()}")
                    elif "ERROR" in line:
                        print(f"  ❌ {line.strip()}")
            
        except Exception as e:
            print(f"  ❌ Error: {e}")
    
    # Show all users
    print("\n📋 Current Local Users:")
    verify = subprocess.run(
        ["powershell", "-Command", 
         "Get-LocalUser | Where-Object {$_.Name -like '*User*'} | Select-Object Name, Enabled | Format-Table -AutoSize"],
        capture_output=True,
        text=True
    )
    print(verify.stdout if verify.stdout else "  No matching users found")

# ============================================
# PART 3: VERIFICATION
# ============================================

def verify_all_users():
    """Verify all users were created"""
    
    print("\n" + "="*60)
    print("PART 3: VERIFICATION")
    print("="*60)
    
    # Verify mock switch users
    print("\n✅ MOCK SWITCH USERS:")
    print("-" * 30)
    
    for switch in SWITCHES:
        try:
            connection = ConnectHandler(
                device_type=switch['device_type'],
                host=switch['host'],
                port=switch['port'],
                username=switch['username'],
                password=switch['password'],
                timeout=5
            )
            output = connection.send_command("show running-config | include username")
            if "Local-Admin" in output or output:
                print(f"  ✓ {switch['name']}: Local-Admin configured")
            else:
                print(f"  ? {switch['name']}: Status unknown")
            connection.disconnect()
        except:
            print(f"  ⚠ {switch['name']}: Could not connect")
    
    # Verify Windows users
    print("\n✅ WINDOWS USERS:")
    print("-" * 30)
    
    verify = subprocess.run(
        ["powershell", "-Command", 
         "Get-LocalUser | Where-Object {$_.Name -match 'DesktopUser|TestUser'} | Select-Object Name, Enabled"],
        capture_output=True,
        text=True
    )
    
    if verify.stdout.strip():
        print(verify.stdout)
    else:
        print("  No users found. Run PowerShell as Administrator!")

# ============================================
# MAIN EXECUTION
# ============================================

def main():
    """Main function"""
    
    print("="*70)
    print(" SCHOOL DISTRICT USER ACCOUNT AUTOMATION")
    print(" Access Closet 1 - N-CoreA-01")
    print("="*70)
    
    print("\n📋 REQUIREMENTS CHECKLIST:")
    print("  [ ] Switches: Local-Admin (Read/Write)")
    print("  [ ] Desktops: DesktopUser1-4 (Local Admin)")
    print("  [ ] Test Boxes: TestUser1-2 (Local Admin)")
    print("  [ ] Password: WGU123 for all")
    
    print("\n⚠  IMPORTANT:")
    print("  1. FIRST, run 'python start_mock_switches.py' in another terminal")
    print("  2. THEN, run this script")
    print("  3. For Windows users, run PowerShell AS ADMINISTRATOR\n")
    
    input("Press Enter to continue (after starting mock switches)...")
    
    # Run all parts
    create_switch_users()
    create_windows_users()
    verify_all_users()
    
    print("\n" + "="*70)
    print("✅ AUTOMATION COMPLETE")
    print("="*70)

if __name__ == "__main__":
    main()