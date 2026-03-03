
# Network Automation for School District

Automated VLAN deployment and user account management for Autojor's School District network infrastructure upgrade.

## Overview

This project automates network configuration for Access Closet 1 in the N-CoreA-01 building. It includes Python-based VLAN deployment and Ansible-based user account creation across switches and Windows workstations.

## Features

- **VLAN Automation**: Deploy VLANs across 4 Cisco switches using Python and Netmiko
- **User Management**: Create accounts on 4 switches, 4 Windows desktops, and 2 test boxes using Ansible
- **Error Handling**: Connection timeouts, authentication failures, and rollback capabilities
- **Verification**: Automated validation of all configurations

## Quick Start

### VLAN_automation

```bash
# Install Python dependencies
pip install netmiko paramiko

# Discover existing VLANs
python vlan_discovery.py

# Deploy VLANs
python vlan_deployment.py

# Verify deployment
python vlan_verify.py
```

### User Account Automation


This guide covers ONLY installation and running Ansible in WSL.

----------------------------------------------------------------------
STEP 1: INSTALL WSL
----------------------------------------------------------------------

1. Open PowerShell as Administrator
   • Right-click Start → "Windows PowerShell (Admin)" or "Terminal (Admin)"

2. Run this command:
   --------------------------------------------------------------------
   wsl --install
   --------------------------------------------------------------------

3. Restart your computer when prompted

----------------------------------------------------------------------
STEP 2: SET UP UBUNTU
----------------------------------------------------------------------

1. After restart, Ubuntu will launch automatically
   • If not, find "Ubuntu" in Start Menu and click it

2. Create your Ubuntu account when prompted:
   --------------------------------------------------------------------
   Username: [type your name - e.g., clues]
   Password: [create a password]
   --------------------------------------------------------------------

----------------------------------------------------------------------
STEP 3: INSTALL ANSIBLE
----------------------------------------------------------------------

In the Ubuntu terminal, run these commands ONE BY ONE:

1. Update packages:
   --------------------------------------------------------------------
   sudo apt update
   --------------------------------------------------------------------

2. Install Ansible:
   --------------------------------------------------------------------
   sudo apt install ansible -y
   --------------------------------------------------------------------

3. Verify installation:
   --------------------------------------------------------------------
   ansible --version
   --------------------------------------------------------------------

----------------------------------------------------------------------
STEP 4: ACCESS YOUR PROJECT FILES
----------------------------------------------------------------------

1. Navigate to your Windows project folder:
   --------------------------------------------------------------------
   cd /mnt/c/Users/clues/Desktop/School/user_automation
   --------------------------------------------------------------------

2. List files to confirm they're there:
   --------------------------------------------------------------------
   ls -la
   --------------------------------------------------------------------
   You should see your .yml, .ini, .py files

----------------------------------------------------------------------
STEP 5: RUN ANSIBLE COMMANDS
----------------------------------------------------------------------

Test connection to your devices:

1. Ping all hosts:
   --------------------------------------------------------------------
   ansible all -i hosts.ini -m ping
   --------------------------------------------------------------------

2. Run your playbook:
   --------------------------------------------------------------------
   ansible-playbook -i hosts.ini your_playbook.yml
   --------------------------------------------------------------------

3. Run with more details (verbose mode):
   --------------------------------------------------------------------
   ansible-playbook -i hosts.ini your_playbook.yml -v
   --------------------------------------------------------------------

----------------------------------------------------------------------
STEP 6: EXIT WSL WHEN DONE
----------------------------------------------------------------------

Type:
-------------------------------------------------------------------
exit
-------------------------------------------------------------------
----------------------------------------------------------------------
QUICK COMMANDS REFERENCE
----------------------------------------------------------------------

┌───────────────────┬──────────────────────────────────────────────┐
│ To do this        │ Type this command                            │
├───────────────────┼──────────────────────────────────────────────┤
│ Start WSL         │ wsl                                           │
│ Exit WSL          │ exit                                          │
│ Go to your files  │ cd /mnt/c/Users/charles/Desktop/School/...   │
│ List files        │ ls -la                                        │
│ Test connection   │ ansible all -i hosts.ini -m ping             │
│ Run playbook      │ ansible-playbook -i hosts.ini playbook.yml   │
│ Run with details  │ ansible-playbook -i hosts.ini playbook.yml -v│
└───────────────────┴──────────────────────────────────────────────┘

## Configuration

### VLAN Mapping

| Switch IP | VLAN ID | Name |
|-----------|---------|------|
| 10.10.1.11 | 10 | User_Network |
| 10.10.1.12 | 20 | ACCT_Network |
| 10.10.1.13 | 30 | MGMT_Network |
| 10.10.1.14 | 40 | IT_Network |

### User Accounts

| Device Type | Count | Username | Password | Access Level |
|-------------|-------|----------|----------|--------------|
| Cisco Switches | 4 | Local-Admin | WGU123 | Privilege 15 |
| Windows Desktops | 4 | DesktopUser1-4 | WGU123 | Local Admin |
| ACCT Test Box | 1 | TestUser1 | WGU123 | Local Admin |
| MGMT Test Box | 1 | TestUser2 | WGU123 | Local Admin |

## Requirements

- Python 3.1.11
- Ansible 8.0
- Netmiko 3.4
- Paramiko 3.2
- pywinrm 0.4

## Scalability

- Extend `inventory.txt` and `hosts.ini` to add more devices
- Playbooks automatically target new inventory entries
- Modular design allows selective execution by device type

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Connection timeout | Restart lab session if active >2 hours |
| Authentication failed | Verify credentials: Local-Admin / WGU123 |
| WinRM errors | Enable WinRM on Windows hosts |

## Contributing

Add ` ` as repository member with Reporter access for assessment.

## License

Educational use only. WGU D417 Network Automation coursework.
