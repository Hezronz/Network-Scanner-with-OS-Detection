import nmap
import json

nm = nmap.PortScanner()

# Must run as root/sudo for OS detection
nm.scan('10.193.95.200', arguments='-O -T4 -Pn -sV ')

for host in nm.all_hosts():

    if 'osmatch' in nm[host]:
        os_matches = nm[host]['osmatch']

        if os_matches:
            for match in os_matches:
                print(f"Host: {host}")
                print(f"OS Name: {match.get('name')}")
                print(f"Accuracy: {match.get('accuracy')}%")

                # osclass is inside each osmatch entry
                for osclass in match.get('osclass', []):
                    print(f"  Vendor: {osclass.get('vendor')}")
                    print(f"  OS Family: {osclass.get('osfamily')}")
                    print(f"  OS Generation: {osclass.get('osgen')}")
                    print(f"  Type: {osclass.get('type')}")
                print("-" * 20)
        else:
            print(f"No OS matches found for {host}")

    else:
        print(f"OS detection failed for {host}")
        print(f"Available keys: {list(nm[host].keys())}")

    
    for proto in nm[host].all_protocols():
        print(f'Protocol: {proto}')

    AllPorts = nm[host] [proto].keys()
    print("Open Ports: ", AllPorts)

    for port in AllPorts:
        service_info = nm[host][proto][port]
        service_name = service_info.get('name', 'unknown')
        service_version = service_info.get('name', 'unknown')

        print(f'Port: {port}\tService: {service_name}\tVersion: {service_version}')
    
    with open('Scan_results.txt', 'w') as file:
        json.dump(nm['10.193.95.200'], file, indent=2)
    
    print('Results saved')



