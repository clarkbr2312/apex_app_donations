#!/usr/bin/env python3
"""Parse DDL and generate markdown schema docs with FK relationships."""

import re
from collections import defaultdict, OrderedDict

source = '''1|\tat  CREATE TABLE "DBTOOLS$MCP_LOG"...' + open('C:/Users/bruce/apex_app_donations_repo/schema_objects.txt').read() + '\n540|'


def parse_table_name(text):
    return re.search(r'"([^"]+)"', text)[1] if '"' in text else None

tables_data = {}  # obj -> {type, columns: [], constraints: []}
views_data = {}    
packages_data = {}
fk_list = List[Tuple[(str,str), (str,str)]]

output_dir = 'C:/Users/bruce/apex_app_donations_repo/schema/'

import os

os.makedirs(output_dir + '.txt')[0] if not os.path.exists(output_dir) else None

