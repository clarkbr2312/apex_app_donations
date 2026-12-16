#!/usr/bin/env python3 
import re, os 

os.makedirs('/c/Users/bruce/apex_app_donations_repo/schemas', exist_ok=True)

sql=open('schema_objects.txt').read()


tables = []


# Extract CREATE TABLE objects  
mt=re.match(r'CREATE TABLE "([^"]+)" ', sql,'I'); print(t[0]) if (t:=re.search(r'ALTER TABLE "([^"]+)".*REFERENCES\s+"",',sql)) else None