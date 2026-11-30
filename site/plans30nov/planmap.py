# Plan rename (Abdul, 30 Nov 2026): Premium -> Basic, Enterprise -> Pro, Custom -> Enterprise.
# Limits: Basic 1 branch / 3 users, Pro 1 branch / 6 users, Enterprise 2 branches / 9 users.
import re, sys, glob, os
SPECIFIC = [
 # branch / user facts that changed
 ('Up to 2 branches and 6 users.', 'One branch and up to 6 users.'),
 ('Up to 3 branches and 9 users', 'Up to 2 branches and 9 users'),
 ('Up to 3 branches and 9 staff logins', 'Up to 2 branches and 9 staff logins'),
 ('Up to 3 branches', 'Up to 2 branches'),
 ('For busy shops, FBR billing and up to 2 branches', 'For busy shops that need FBR billing'),
 ('Premium has 1 branch, Enterprise has 2 and Custom has 3.', 'Basic and Pro have 1 branch each, and Enterprise has 2.'),
 ('Premium has 1 branch and 3 users, Enterprise has 2 branches and 6 users, and Custom has 3 branches and 9 users.',
  'Basic has 1 branch and 3 users, Pro has 1 branch and 6 users, and Enterprise has 2 branches and 9 users.'),
 ('Enterprise suits a mart with up to 2 branches and 6 users. Custom suits up to 3 branches and 9 users.',
  'Pro suits a busy mart with one branch and up to 6 users. Enterprise suits up to 2 branches and 9 users.'),
 ('and Custom suits two or three branches', 'and Enterprise suits a mart with two branches'),
 ('suits a small chain', 'suits a shop with two branches'),
 ('Custom suits a chain', 'Enterprise suits a shop with two branches'),
 ('Custom suits a business with branches', 'Enterprise suits a business with two branches'),
 ('Custom suits a dealer with branches', 'Enterprise suits a dealer with two branches'),
 ('installments, staff commission or a second branch, with up to 6 staff logins', 'installments or staff commission, with up to 6 staff logins'),
]
KEEP = ['Custom features made only for your shop', 'Custom work, data entry']


def names(t):
    keep = {}
    for i, k in enumerate(KEEP):
        if k in t:
            keep['\x00K%d\x00' % i] = k
            t = t.replace(k, '\x00K%d\x00' % i)
    t = re.sub(r'\bEnterprise\b', '\x00PRO\x00', t)
    t = re.sub(r'\bCustom\b', 'Enterprise', t)
    t = re.sub(r'\bPremium\b', 'Basic', t)
    t = t.replace('\x00PRO\x00', 'Pro')
    for k, v in keep.items():
        t = t.replace(k, v)
    return t


def en(t):
    t = names(t)
    for a, b in SPECIFIC:
        t = t.replace(names(a), b)
    t = t.replace('Basic billing app', 'Simple billing app')
    return t


UR_SPECIFIC = [
]


def ur(t):
    t = en(t)  # Latin plan names inside Urdu text
    t = re.sub(r'انٹرپرائز', '\x00PRO\x00', t)
    t = re.sub(r'کسٹم(?![؀-ۿ])', 'انٹرپرائز', t)   # not کسٹمر
    t = t.replace('پریمیم', 'بیسک').replace('\x00PRO\x00', 'پرو')
    for a, b in UR_SPECIFIC:
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    for f in sorted(glob.glob(src + '/pages/*.html') + glob.glob(src + '/pages/ur/*.html')):
        rel = os.path.relpath(f, src + '/pages')
        t = open(f, encoding='utf-8').read()
        n = ur(t) if (rel.startswith('ur') ) else en(t)
        if n != t:
            p = os.path.join(out, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, 'w', encoding='utf-8').write(n)
            print('changed', rel)
