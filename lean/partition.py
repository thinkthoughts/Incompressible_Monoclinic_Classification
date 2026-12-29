"""Query grouping from the Stage 056 partition tool, with process launch removed."""
import re
def basic_parts(source):
    lines=source.splitlines(keepends=True)
    head=next(i for i,l in enumerate(lines) if l.startswith('#check '))
    prefix=''.join(lines[:head])
    if '#' in prefix:
        raise ValueError('Expected a query-free common header')
    current=[]
    queries=0
    for line in lines[head:]:
        if line.strip() and not line.startswith('--') and not re.fullmatch(
            r'#(?:check|print(?: axioms)?) (?:Mono|Ericksen)\.[^\s]+\n?',line):
            raise ValueError('Only simple read-only queries can be split. Use the serial audit.')
        current.append(line)
        queries+=int(line.startswith('#print axioms '))
        if queries>=160:
            yield prefix+''.join(current)
            current=[]
            queries=0
    if current:
        yield prefix+''.join(current)

def parts(source):
    """Isolate each pressure pair. A local audit may contain only half a pair."""
    original=list(basic_parts(source))
    head=source[:source.index('#check ')]
    body=source[len(head):]
    if not all(x.startswith(head) for x in original) or ''.join(
        x[len(head):] for x in original)!=body:
        raise ValueError("loss of query text")
    if any(marker not in body for i in range(10) for marker in (
        '#check Mono.Contact.FrameCheck.pair'+str(i)+'\n',
        '#print axioms Mono.Contact.FrameCheck.pressure'+str(i)+'\n')):
        yield from original
        return
    pair=re.compile(r'^#check Mono\.Contact\.FrameCheck\.pair([0-9])$')
    last=re.compile(r'^#print axioms Mono\.Contact\.FrameCheck\.pressure([0-9])$')
    groups,current,count,active=[],[],0,None
    for line in body.splitlines(keepends=True):
        a,b=pair.match(line),last.match(line)
        if a:
            if active is not None:raise ValueError('overlap')
            if current:groups.append(head+''.join(current))
            current,count,active=[],0,a[1]
        current.append(line)
        count+=int(line.startswith('#print axioms '))
        if b:
            if active!=b[1]:raise ValueError('pair ordering')
            active=None
        if b or (count>=160 and active is None):
            groups.append(head+''.join(current))
            current,count=[],0
    if current:groups.append(head+''.join(current))
    if active is not None or ''.join(x[len(head):] for x in groups)!=body:
        raise ValueError('incomplete audit stream')
    yield from groups

