#!/bin/python3

import sys
import socket
import threading
from datetime import datetime

#Defining our target

records = [] #declaring a list to store outputs / save results

if len(sys.argv) == 2:
	target = socket.gethostbyname(sys.argv[1]) #translate hostname to ip
else :
	print("Invalid amount of arguments")
	print("Syntax - python3 scanner.py <ip>")
	sys.exit()
	
#Add a pretty banner
print('=' * 50)
print(f"Scanning target : {target}")
print(f"Time started : {str(datetime.now())}")
print('=' * 50)


start_time = datetime.now()
#Scanning Funciton
def scan(port) :
	s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	socket.setdefaulttimeout(1)
	result = s.connect_ex((target,port))
	if result == 0:
		try :
			service = socket.getservbyport(port)
		except :
			service = "Unknown"
		output = (f"Port {port} is open ({service})")
		print(output)
		records.append(output)
	s.close()
try :
	threads = []
	for port in range(7990, 8100):
		thread = threading.Thread(
			target = scan,
			args = (port,)
		)
		
		threads.append(thread)
		thread.start()
		
		for thread in threads:
			thread.join()
		
		
	#saving records
	with open("records.txt","w") as f:
		f.write("=" * 50 +"\n")
		f.write("PORT SCANNER REPORT\n")
		f.write("=" * 50 +"\n\n")
		
		f.write(f"Target : {target}\n")
		f.write(f"Scan Started : {start_time}\n")
		f.write(f"Scan Finished : {datetime.now()}\n")
		f.write(f"Duration : {datetime.now()} - {start_time}\n\n")
		
		f.write("OPEN PORTS\n")
		f.write("-" * 30 +"\n")
		if records:
			for line in records:
				f.write(line +"\n")
		else :
			f.write("No open ports found.\n")
	print("\nResults saved to records.txt") 
	print(f"\nScan completed in: {datetime.now() - start_time}")	
	
	

except KeyboardInterrupt :
	print("\nExiting Program")
	sys.exit()

except socket.gaierror :
	print("Host name not resolved")
	#python3 scanner.py dknsffnlsvk
	sys.exit()
	
except socket.error :
	print("Could not connect to a server")
	sys.exit()
