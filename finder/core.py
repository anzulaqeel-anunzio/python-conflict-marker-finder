# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import os

class ConflictFinder:
    # Standard git conflict markers
    MARKERS = [
        '<<<<<<< HEAD',
        '<<<<<<< ',
        '=======',
        '>>>>>>> '
    ]

    @staticmethod
    def scan_file(filepath):
        issues = []
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                for line_num, line in enumerate(f, 1):
                    # Check start of line strictly
                    stripped = line.rstrip() # keep leading whitespace? conflict markers usually at start of line
                    
                    if line.startswith('<<<<<<< '):
                         issues.append({'line': line_num, 'file': filepath, 'content': stripped, 'msg': 'Conflict Start Marker'})
                    elif line.startswith('======='):
                         # Equal signs alone might be markdown or code.
                         if stripped == '=======':
                             issues.append({'line': line_num, 'file': filepath, 'content': stripped, 'msg': 'Conflict Separation Marker'})
                    elif line.startswith('>>>>>>> '):
                         issues.append({'line': line_num, 'file': filepath, 'content': stripped, 'msg': 'Conflict End Marker'})
                         
        except Exception:
            pass
        return issues

    @staticmethod
    def scan_directory(directory):
        all_issues = []
        for root, dirs, files in os.walk(directory):
            if 'node_modules' in dirs: dirs.remove('node_modules')
            if '.git' in dirs: dirs.remove('.git')
            
            for file in files:
                # Scan all text files basically
                if not file.endswith(('.png', '.jpg', '.jpeg', '.gif', '.ico', '.pdf', '.zip')):
                    path = os.path.join(root, file)
                    issues = ConflictFinder.scan_file(path)
                    all_issues.extend(issues)
        return all_issues

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
