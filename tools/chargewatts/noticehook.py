"""Pass the charging notification's text through S23Wifi7.cwText (smali, in place).
- One UI 9.0: ChargingNotification$show$1.run() calls ChargingNotificationTextFormatter.getContentText(model).
- One UI 8.5: ChargingNotification.getContentText() returns the String directly; hook every return-object.
usage: noticehook.py <ChargingNotification$show$1.smali | ChargingNotification.smali>"""
import re, sys

p = sys.argv[1]
L = open(p).read().split('\n')

def hook_call_reg(reg):
    # v0..v15 or p0..pN when total locals+params < 16: use invoke-static/range safely if needed
    num = int(reg[1:]) if reg[0] == 'v' else None
    if num is not None and num < 16:
        return 'invoke-static', '{%s}' % reg
    if reg == 'p0':
        return 'invoke-static/range', '{%s .. %s}' % (reg, reg)
    return 'invoke-static/range', '{%s .. %s}' % (reg, reg)

# Try One UI 9.0 ChargingNotification$show$1.run() first
run_starts = [i for i, l in enumerate(L) if l.startswith('.method') and ' run()V' in l]
if run_starts:
    start = run_starts[0]
    end = next(i for i in range(start, len(L)) if L[i].startswith('.end method'))
    assert not any('S23W' in l for l in L[start:end]), 'already hooked'
    get = re.compile(r'\s*invoke-virtual(/range)? \{.*\}, Lcom/android/systemui/power/feature/charginginfo/ChargingNotificationTextFormatter;'
                     r'->getContentText\(Lcom/android/systemui/power/feature/charginginfo/ChargingInfoRenderModel;\)Ljava/lang/String;')
    hits = [i for i in range(start, end) if get.match(L[i])]
    assert len(hits) == 1, 'expected one getContentText call in run(), found %d' % len(hits)
    i = hits[0]
    mr = next(k for k in range(i + 1, end) if L[k].strip())
    m = re.match(r'\s*move-result-object ([vp]\d+)$', L[mr]); assert m, 'getContentText result not moved'
    reg = m.group(1)
    assert any('->access$buildNotification(' in L[k] and (', %s}' % reg) in L[k] for k in range(mr, end)), 'text not passed to buildNotification'
    inv, args = hook_call_reg(reg)
    L[mr + 1:mr + 1] = ['', '    %s %s, Lcom/android/systemui/statusbar/S23Wifi7;->cwText(Ljava/lang/String;)Ljava/lang/String;' % (inv, args),
                        '', '    move-result-object %s' % reg]
    open(p, 'w').write('\n'.join(L))
    print('hooked notification text at line', mr + 1, 'register', reg)
else:
    # One UI 8.5: ChargingNotification.getContentText()Ljava/lang/String;
    start = next((i for i, l in enumerate(L) if l.startswith('.method') and ' getContentText()Ljava/lang/String;' in l), None)
    assert start is not None, 'neither run()V nor getContentText()Ljava/lang/String; found'
    end = next(i for i in range(start, len(L)) if L[i].startswith('.end method'))
    assert not any('S23W' in l for l in L[start:end]), 'already hooked'
    ret_re = re.compile(r'^\s*return-object ([vp]\d+)\s*$')
    rets = [i for i in range(start, end) if ret_re.match(L[i])]
    assert rets, 'no return-object in getContentText()'
    for i in reversed(rets):
        reg = ret_re.match(L[i]).group(1)
        inv, args = hook_call_reg(reg)
        L[i:i] = ['    %s %s, Lcom/android/systemui/statusbar/S23Wifi7;->cwText(Ljava/lang/String;)Ljava/lang/String;' % (inv, args),
                  '', '    move-result-object %s' % reg, '']
    open(p, 'w').write('\n'.join(L))
    print('hooked %d returns in ChargingNotification.getContentText()' % len(rets))
