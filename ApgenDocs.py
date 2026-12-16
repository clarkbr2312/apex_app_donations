#!/usr/bin/env python3 
"""Generate markdown docs for every table from DDL with FK relationships."""
import re, os

sql_src=open('schema_objects.txt').read()


all_tables=['DBTOOLS_MCP_LOG','DL_CHARITY_PORTFOLIO_STORIES','DL_CHARITY_PROFILES']+list(re.findall(r'ALTER TABLE "([^"]+)".*FK_\([\'\"a-zA-Z]+\) \) REFERENCES', sql_src, re.IGNORECASE))

