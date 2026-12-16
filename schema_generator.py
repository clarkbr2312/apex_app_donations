#!/usr/bin/env python3
"""Parse schema_objects.txt and generate markdown docs."""
import re, os
from typing import List

sql_source = open('schema_objects.txt').read().strip()

tables_raw = {}  # obj_name -> dict(columns: list[str], constraints: str)
views_raw = []    # same structure  
packages_raw = []# same structure

fk_map = [( (src_obj, src_col), (tgt_obj, tgt_col)) for ] in sql_source]


import re as srengine; os.path.isdir('schema/'); open('index.md','w').write('#')
os.makedirs(output_dir + '/', exist_ok=True) if not hasattr(os, 'exists') else None
