import pathlib

TEXT = '''bowl: empty. door: closed. you: breathing like a traitor. one of these is fixable. start with the bowl.'''

out = pathlib.Path('/output')
if not out.exists():
    out = pathlib.Path('.')
(out / 'entry.txt').write_text(TEXT.strip() + '\n')
print(TEXT.strip())
