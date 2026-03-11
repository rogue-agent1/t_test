#!/usr/bin/env python3
"""Student's t-test — zero deps."""
import math
def t_test(a, b):
    na,nb=len(a),len(b); ma=sum(a)/na; mb=sum(b)/nb
    va=sum((x-ma)**2 for x in a)/(na-1); vb=sum((x-mb)**2 for x in b)/(nb-1)
    se=math.sqrt(va/na+vb/nb)
    t=(ma-mb)/se if se>0 else 0
    df=(va/na+vb/nb)**2/((va/na)**2/(na-1)+(vb/nb)**2/(nb-1)) if se>0 else 0
    return {"t":t,"df":df,"mean_diff":ma-mb,"se":se}

def paired_t(a, b):
    diffs=[x-y for x,y in zip(a,b)]; n=len(diffs)
    md=sum(diffs)/n; sd=math.sqrt(sum((d-md)**2 for d in diffs)/(n-1))
    t=md/(sd/math.sqrt(n)) if sd>0 else 0
    return {"t":t,"df":n-1,"mean_diff":md}

def test():
    a=[5.1,5.5,4.8,5.2,5.0]; b=[4.2,4.5,4.0,4.8,4.3]
    r=t_test(a,b)
    assert abs(r["t"])>2, f"Groups differ, t should be large: {r['t']}"
    r2=t_test([1,2,3],[1,2,3])
    assert abs(r2["t"])<0.01
    print(f"t={r['t']:.4f}, df={r['df']:.1f}, diff={r['mean_diff']:.2f}")
    print("All tests passed!")
if __name__=="__main__": test()
