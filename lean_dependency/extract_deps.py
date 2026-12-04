import os

def path_to_lib_name(path):
    return path.replace('.lean','').replace('.\\','').replace('\\','.')

def import_clause_to_lib_name(import_clause):
    return import_clause.strip().replace('import ', '')

def dfs(path):
    if os.path.isdir(path):
        for item in os.listdir(path):
            dfs(os.path.join(path,item))
    else:
        if not path.endswith('.lean'):
            return
        print(path_to_lib_name(path))
        with open(path, 'r', encoding='utf8') as f:
            d = f.readlines()
        for line in d:
            #print(line)
            if line.startswith('import '):
                print(f'- {import_clause_to_lib_name(line)}')
        print(' ')

dfs('.')
