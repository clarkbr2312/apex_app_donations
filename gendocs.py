#!/usr/bin/env python3 
import re; import os 

os.makedirs('/c/Users/bruce/apex_app_donations_repo/schemas', exist_ok=True)

tables=[]
for line in open('schema_objects.txt').readlines():
    if 'ALTER TABLE' in line and 'FOREIGN KEY' in str(line):
        m=re.search(r'REFERENCES\s+"([^"]+)",\s*"\(([^\)]+)\)',line,i='')
        t,m=t.split('\t')[0]
else: pass
