"""Build report/report.pdf from report/report.md.

Steps:
1. Replace every line of the form `<!-- include: tables/name.md -->` in report.md
   with the contents of that file. The tables are written by the notebook
   (Section 14), so the numbers in them come straight from the analysis.
2. Convert the expanded Markdown to a self-contained HTML file with pandoc.
3. Print the HTML to PDF with headless Google Chrome.

Run from anywhere: `python report/build_report.py`. Set the environment variables
PANDOC and CHROME if the programs are not found automatically.
"""

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPORT_DIR = Path(__file__).resolve().parent
INCLUDE = re.compile(r'^\s*<!--\s*include:\s*(\S+)\s*-->\s*$')
CHROME_CANDIDATES = [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    'google-chrome', 'chromium', 'chrome',
]


def find_program(env_name, candidates):
    if os.environ.get(env_name):
        return os.environ[env_name]
    for candidate in candidates:
        found = shutil.which(candidate) or (candidate if Path(candidate).exists() else None)
        if found:
            return found
    sys.exit(f'{candidates[0]} not found: set the {env_name} environment variable.')


def expand_includes(text):
    lines = []
    for line in text.splitlines():
        match = INCLUDE.match(line)
        if match:
            included = (REPORT_DIR / match.group(1)).read_text(encoding='utf-8').strip()
            lines.extend(['', included, ''])
        else:
            lines.append(line)
    return '\n'.join(lines) + '\n'


def main():
    pandoc = find_program('PANDOC', ['pandoc'])
    chrome = find_program('CHROME', CHROME_CANDIDATES)

    expanded = REPORT_DIR / 'report.expanded.md'
    html = REPORT_DIR / 'report.html'
    pdf = REPORT_DIR / 'report.pdf'

    expanded.write_text(expand_includes((REPORT_DIR / 'report.md').read_text(encoding='utf-8')), encoding='utf-8')
    subprocess.run([pandoc, expanded.name, '-s', '--embed-resources', '--css', 'report.css',
                    '--metadata', 'lang=en', '--columns=10000', '-o', html.name], cwd=REPORT_DIR, check=True)
    subprocess.run([chrome, '--headless=new', '--no-pdf-header-footer', '--disable-gpu',
                    f'--print-to-pdf={pdf}', html.as_uri()], cwd=REPORT_DIR, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    expanded.unlink()
    print(f'Wrote {pdf}')


if __name__ == '__main__':
    main()
