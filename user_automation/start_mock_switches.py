#!/usr/bin/env python3
"""
Mock Cisco Switch Server for Testing
Run this BEFORE your user automation script
Creates 4 virtual switches on localhost ports 2211-2214
"""

import socket
import threading
import time
import sys

# Switch configurations
SWITCH_CONFIGS = {
    1: {
        "name": "Access-Switch-1",
        "prompt": "Access-SW1# ",
        "hostname": "Access-SW1",
        "existing_users": ["admin"]
    },
    2: {
        "name": "Access-Switch-2",
        "prompt": "Access-SW2# ",
        "hostname": "Access-SW2",
        "existing_users": ["admin"]
    },
    3: {
        "name": "Access-Switch-3",
        "prompt": "Access-SW3# ",
        "hostname": "Access-SW3",
        "existing_users": ["admin"]
    },
    4: {
        "name": "Access-Switch-4",
        "prompt": "Access-SW4# ",
        "hostname": "Access-SW4",
        "existing_users": ["admin"]
    }
}

class MockSwitch:
    """Represents a mock Cisco switch"""
    
    def __init__(self, switch_num):
        self.num = switch_num
        self.config = SWITCH_CONFIGS[switch_num]
        self.users = self.config["existing_users"].copy()
        self.in_config_mode = False
        print(f"  ✅ Created {self.config['name']}")
    
    def process_command(self, cmd):
        """Process Cisco commands and return response"""
        
        # Clean the command
        cmd = cmd.strip().lower()
        
        # Handle empty commands
        if not cmd:
            return ""
        
        # Show running-config with username
        if "show running-config | include username" in cmd:
            response = ""
            for user in self.users:
                if user == "admin":
                    response += f"username {user} privilege 15 secret 5 $1$xxxx\n"
                else:
                    response += f"username {user} privilege 15 secret 5 $1$yyyy\n"
            return response
        
        # Show running-config general
        elif "show running-config" in cmd:
            response = f"hostname {self.config['hostname']}\n"
            response += "!\n"
            for user in self.users:
                response += f"username {user} privilege 15 secret 5 $1$xxxx\n"
            response += "!\n"
            return response
        
        # Configure terminal
        elif cmd == "configure terminal":
            self.in_config_mode = True
            return "Enter configuration commands, one per line.  End with CNTL/Z.\n"
        
        # End configuration mode
        elif cmd == "end":
            self.in_config_mode = False
            return ""
        
        # Exit
        elif cmd == "exit":
            if self.in_config_mode:
                self.in_config_mode = False
                return ""
            return ""
        
        # Write memory / copy running-config startup-config
        elif cmd == "write memory" or cmd == "write" or cmd == "copy running-config startup-config":
            return "Building configuration...\n[OK]\n"
        
        # Username command (adding users)
        elif cmd.startswith("username"):
            parts = cmd.split()
            if len(parts) >= 4 and parts[0] == "username":
                username = parts[1]
                if username not in self.users:
                    self.users.append(username)
                    print(f"  📝 Switch{self.num}: Added user '{username}'")
                    return ""
            return ""
        
        # Show users
        elif cmd == "show users" or cmd == "show users":
            response = "    Line       User       Host(s)              Idle       Location\n"
            response += "*  0 con 0                idle                 00:00:00\n"
            for user in self.users:
                response += f"    vty 0     {user}       idle                 00:00:00 127.0.0.1\n"
            return response
        
        # Show version
        elif cmd == "show version":
            return "Cisco IOS Software, Linux Software (I86BI_LINUX-ADVENTERPRISEK9-M), Version 15.5(2)T\n"
        
        # Help
        elif cmd == "?" or cmd == "help":
            return "Commands available:\n  username\n  show running-config\n  configure terminal\n  write memory\n  exit\n"
        
        # Default response for unknown commands
        else:
            return f"% Invalid command: '{cmd}'\n"

def handle_connection(client_socket, addr, #!/usr/bin/env python3
"""
Mock Cisco Switch Server for Testing
Run this BEFORE your user automation script
Creates 4 virtual switches on localhost ports 2211-2214
"""

import socket
import threading
import time
import sys

# Switch configurations
SWITCH_CONFIGS = {
    1: {
        "name": "Access-Switch-1",
        "prompt": "Access-SW1# ",
        "hostname": "Access-SW1",
        "existing_users": ["admin"]
    },
    2: {
        "name": "Access-Switch-2",
        "prompt": "Access-SW2# ",
        "hostname": "Access-SW2",
        "existing_users": ["admin"]
    },
    3: {
        "name": "Access-Switch-3",
        "prompt": "Access-SW3# ",
        "hostname": "Access-SW3",
        "existing_users": ["admin"]
    },
    4: {
        "name": "Access-Switch-4",
        "prompt": "Access-SW4# ",
        "hostname": "Access-SW4",
        "existing_users": ["admin"]
    }
}

class MockSwitch:
    """Represents a mock Cisco switch"""
    
    def __init__(self, switch_num):
        self.num = switch_num
        self.config = SWITCH_CONFIGS[switch_num]
        self.users = self.config["existing_users"].copy()
        self.in_config_mode = False
        print(f"  ✅ Created {self.config['name']}")
    
    def process_command(self, cmd):
        """Process Cisco commands and return response"""
        
        # Clean the command
        cmd = cmd.strip().lower()
        
        # Handle empty commands
        if not cmd:
            return ""
        
        # Show running-config with username
        if "show running-config | include username" in cmd:
            response = ""
            for user in self.users:
                if user == "admin":
                    response += f"username {user} privilege 15 secret 5 $1$xxxx\n"
                else:
                    response += f"username {user} privilege 15 secret 5 $1$yyyy\n"
            return response
        
        # Show running-config general
        elif "show running-config" in cmd:
            response = f"hostname {self.config['hostname']}\n"
            response += "!\n"
            for user in self.users:
                response += f"username {user} privilege 15 secret 5 $1$xxxx\n"
            response += "!\n"
            return response
        
        # Configure terminal
        elif cmd == "configure terminal":
            self.in_config_mode = True
            return "Enter configuration commands, one per line.  End with CNTL/Z.\n"
        
        # End configuration mode
        elif cmd == "end":
            self.in_config_mode = False
            return ""
        
        # Exit
        elif cmd == "exit":
            if self.in_config_mode:
                self.in_config_mode = False
                return ""
            return ""
        
        # Write memory / copy running-config startup-config
        elif cmd == "write memory" or cmd == "write" or cmd == "copy running-config startup-config":
            return "Building configuration...\n[OK]\n"
        
        # Username command (adding users)
        elif cmd.startswith("username"):
            parts = cmd.split()
            if len(parts) >= 4 and parts[0] == "username":
                username = parts[1]
                if username not in self.users:
                    self.users.append(username)
                    print(f"  📝 Switch{self.num}: Added user '{username}'")
                    return ""
            return ""
        
        # Show users
        elif cmd == "show users" or cmd == "show users":
            response = "    Line       User       Host(s)              Idle       Location\n"
            response += "*  0 con 0                idle                 00:00:00\n"
            for user in self.users:
                response += f"    vty 0     {user}       idle                 00:00:00 127.0.0.1\n"
            return response
        
        # Show version
        elif cmd == "show version":
            return "Cisco IOS Software, Linux Software (I86BI_LINUX-ADVENTERPRISEK9-M), Version 15.5(2)T\n"
        
        # Help
        elif cmd == "?" or cmd == "help":
            return "Commands available:\n  username\n  show running-config\n  configure terminal\n  write memory\n  exit\n"
        
        # Default response for unknown commands
        else:
            return f"% Invalid command: '{cmd}'\n"

def handle_connection(client_socket, addr, switch_num):
    """Handle individual switch connection"""
    
    switch = MockSwitch(switch_num)
    print(f"\n🔌 Connection to {switch.config['name']} from {addr}")
    
    # Send initial prompt
    prompt = f"\r\n{switch.config['prompt']}"
    client_socket.send(prompt.encode())
    
    command_buffer = ""
    
    try:
        while True:
            # Receive data
            data = client_socket.recv(1024)
            if not data:
                break
            
            # Decode and process each character
            for char in data.decode('utf-8', errors='ignore'):
                if char == '\r' or char == '\n':
                    # Process command
                    if command_buffer.strip():
                        print(f"  Switch{switch_num} received: '{command_buffer.strip()}'")
                        
                        # Process the command
                        response = switch.process_command(command_buffer.strip())
                        
                        # Send response
                        if response:
                            client_socket.send(response.encode())
                    
                    # Send new prompt
                    command_buffer = ""
                    client_socket.send(f"\r\n{switch.config['prompt']}".encode())
                    
                elif char == '\x7f' or char == '\x08':  # Backspace
                    if command_buffer:
                        command_buffer = command_buffer[:-1]
                        client_socket.send(b'\x08 \x08')
                else:
                    command_buffer += char
                    client_socket.send(char.encode())
                    
    except Exception as e:
        print(f"  Error on Switch{switch_num}: {e}")
    finally:
        client_socket.close()
        print(f"🔌 Disconnected from {switch.config['name']}")

def start_switch(port, switch_num):
    """Start a mock switch on given port"""
    
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server.bind(('127.0.0.1', port))
        server.listen(5)
        print(f"  📡 Listening on port {port}")
        
        while True:
            client, addr = server.accept()
            thread = threading.Thread(target=handle_connection, args=(client, addr, switch_num))
            thread.daemon = True
            thread.start()
            
    except Exception as e:
        print(f"  ❌ Error on port {port}: {e}")
    finally:
        server.close()

def check_port_available(port):
    """Check if a port is available"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        return result != 0
    except Exception as e:
        print(f"Error checking port {port}: {e}")
        return False

def main():
    """Main function to start all mock switches"""
    
    print("\n" + "="*70)
    print(" MOCK CISCO SWITCHES FOR SCHOOL DISTRICT PROJECT")
    print("="*70)
    print("\nThis tool creates 4 virtual Cisco switches for testing:")
    print("  • Access-Switch-1 (port 2211)")
    print("  • Access-Switch-2 (port 2212)")
    print("  • Access-Switch-3 (port 2213)")
    print("  • Access-Switch-4 (port 2214)")
    print("\nCredentials:")
    print("  • Username: admin")
    print("  • Password: WGU123")
    print("\n" + "-"*70)
    
    # Ports for each switch
    switch_ports = {
        1: 2211,
        2: 2212,
        3: 2213,
        4: 2214
    }
    
    # Check if ports are available
    ports_available = True
    for num, port in switch_ports.items():
        if not check_port_available(port):
            print(f"❌ Port {port} is already in use!")
            ports_available = False
    
    if not ports_available:
        print("\n⚠  Some ports are in use. This might mean:")
        print("   1. Another instance is already running")
        print("   2. Another program is using these ports")
        print("\nTry closing other programs or restarting your terminal.")
        sys.exit(1)
    
    print("\n🚀 Starting mock switches...\n")
    
    # Start each switch in a separate thread
    threads = []
    for num, port in switch_ports.items():
        print(f"Starting Switch {num}...")
        thread = threading.Thread(target=start_switch, args=(port, num))
        thread.daemon = True
        thread.start()
        threads.append(thread)
        time.sleep(0.5)  # Small delay between starts
    
    print("\n" + "="*70)
    print("✅ ALL MOCK SWITCHES ARE RUNNING!")
    print("="*70)
    print("\n📡 Connection Details:")
    print("  Switch 1: 127.0.0.1:2211")
    print("  Switch 2: 127.0.0.1:2212")
    print("  Switch 3: 127.0.0.1:2213")
    print("  Switch 4: 127.0.0.1:2214")
    print("\n👤 Default credentials:")
    print("  Username: admin")
    print("  Password: WGU123")
    print("\n🔄 Test connection with:")
    print("  ssh admin@127.0.0.1 -p 2211")
    print("  (Password: WGU123)")
    print("\n📝 Commands you can test:")
    print("  • show running-config | include username")
    print("  • configure terminal")
    print("  • username test privilege 15 secret test123")
    print("  • write memory")
    print("  • exit")
    print("\n" + "="*70)
    print("Press Ctrl+C to stop all switches")
    print("="*70)
    
    try:
        # Keep the main thread alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down mock switches...")
        print("Goodbye!")
        sys.exit(0)

if __name__ == "__main__":
    main()switch_num):
    """Handle individual switch connection"""
    
    switch = MockSwitch(switch_num)
    print(f"\n🔌 Connection to {switch.config['name']} from {addr}")
    
    # Send initial prompt
    prompt = f"\r\n{switch.config['prompt']}"
    client_socket.send(prompt.encode())
    
    command_buffer = ""
    
    try:
        while True:
            # Receive data
            data = client_socket.recv(1024)
            if not data:
                break
            
            # Decode and process each character
            for char in data.decode('utf-8', errors='ignore'):
                if char == '\r' or char == '\n':
                    # Process command
                    if command_buffer.strip():
                        print(f"  Switch{switch_num} received: '{command_buffer.strip()}'")
                        
                        # Process the command
                        response = switch.process_command(command_buffer.strip())
                        
                        # Send response
                        if response:
                            client_socket.send(response.encode())
                    
                    # Send new prompt
                    command_buffer = ""
                    client_socket.send(f"\r\n{switch.config['prompt']}".encode())
                    
                elif char == '\x7f' or char == '\x08':  # Backspace
                    if command_buffer:
                        command_buffer = command_buffer[:-1]
                        client_socket.send(b'\x08 \x08')
                else:
                    command_buffer += char
                    client_socket.send(char.encode())
                    
    except Exception as e:
        print(f"  Error on Switch{switch_num}: {e}")
    finally:
        client_socket.close()
        print(f"🔌 Disconnected from {switch.config['name']}")

def start_switch(port, switch_num):
    """Start a mock switch on given port"""
    
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server.bind(('127.0.0.1', port))
        server.listen(5)
        print(f"  📡 Listening on port {port}")
        
        while True:
            client, addr = server.accept()
            thread = threading.Thread(target=handle_connection, args=(client, addr, switch_num))
            thread.daemon = True
            thread.start()
            
    except Exception as e:
        print(f"  ❌ Error on port {port}: {e}")
    finally:
        server.close()

def check_port_available(port):
    """Check if a port is available"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        return result != 0
    except Exception as e:
        print(f"Error checking port {port}: {e}")
        return False

def main():
    """Main function to start all mock switches"""
    
    print("\n" + "="*70)
    print(" MOCK CISCO SWITCHES FOR SCHOOL DISTRICT PROJECT")
    print("="*70)
    print("\nThis tool creates 4 virtual Cisco switches for testing:")
    print("  • Access-Switch-1 (port 2211)")
    print("  • Access-Switch-2 (port 2212)")
    print("  • Access-Switch-3 (port 2213)")
    print("  • Access-Switch-4 (port 2214)")
    print("\nCredentials:")
    print("  • Username: admin")
    print("  • Password: WGU123")
    print("\n" + "-"*70)
    
    # Ports for each switch
    switch_ports = {
        1: 2211,
        2: 2212,
        3: 2213,
        4: 2214
    }
    
    # Check if ports are available
    ports_available = True
    for num, port in switch_ports.items():
        if not check_port_available(port):
            print(f"❌ Port {port} is already in use!")
            ports_available = False
    
    if not ports_available:
        print("\n⚠  Some ports are in use. This might mean:")
        print("   1. Another instance is already running")
        print("   2. Another program is using these ports")
        print("\nTry closing other programs or restarting your terminal.")
        sys.exit(1)
    
    print("\n🚀 Starting mock switches...\n")
    
    # Start each switch in a separate thread
    threads = []
    for num, port in switch_ports.items():
        print(f"Starting Switch {num}...")
        thread = threading.Thread(target=start_switch, args=(port, num))
        thread.daemon = True
        thread.start()
        threads.append(thread)
        time.sleep(0.5)  # Small delay between starts
    
    print("\n" + "="*70)
    print("✅ ALL MOCK SWITCHES ARE RUNNING!")
    print("="*70)
    print("\n📡 Connection Details:")
    print("  Switch 1: 127.0.0.1:2211")
    print("  Switch 2: 127.0.0.1:2212")
    print("  Switch 3: 127.0.0.1:2213")
    print("  Switch 4: 127.0.0.1:2214")
    print("\n👤 Default credentials:")
    print("  Username: admin")
    print("  Password: WGU123")
    print("\n🔄 Test connection with:")
    print("  ssh admin@127.0.0.1 -p 2211")
    print("  (Password: WGU123)")
    print("\n📝 Commands you can test:")
    print("  • show running-config | include username")
    print("  • configure terminal")
    print("  • username test privilege 15 secret test123")
    print("  • write memory")
    print("  • exit")
    print("\n" + "="*70)
    print("Press Ctrl+C to stop all switches")
    print("="*70)
    
    try:
        # Keep the main thread alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down mock switches...")
        print("Goodbye!")
        sys.exit(0)

if __name__ == "__main__":
    main()