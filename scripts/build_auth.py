# Sestaví přihlašovací verzi: data se načítají ze Supabase až po přihlášení.
import sys
SB_URL = "https://umivminphfjouwzmzeyp.supabase.co"
SB_KEY = "sb_publishable_MbbneOwxXL5x6gGrGAltAw_BqSoBiD2"  # veřejný (publishable) klíč, bezpečný v prohlížeči díky RLS
t = open('template_auth.html', encoding='utf-8').read()
d3 = open(sys.argv[1] if len(sys.argv) > 1 else '/home/user/dl/npm/package/dist/d3.min.js', encoding='utf-8').read()
out = t.replace('__D3__', d3).replace('__SB_URL__', SB_URL).replace('__SB_KEY__', SB_KEY)
assert '__DATA__' not in out and '__GEO__' not in out
open('index_auth.html', 'w', encoding='utf-8').write(out)
print(len(out))
