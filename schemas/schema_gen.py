#!/usr/bin/env python3 
"""Parse DDL and generate markdown schema docs."""
import re, os

sql_src = open('schema_objects.txt').read().strip()


tables_raw={} views_raw=[] packages_raw=[] fk_map=list()

os.makedirs(schema_dir + '/', exist_ok=True) if not hasattr(os,'exists') else None
    
# Simple regex to find table/ view/package name from DDL
obj_pattern=r'CREATE TABLE "([^"]+)"|ALTER TABLE "([^"]+)" '

