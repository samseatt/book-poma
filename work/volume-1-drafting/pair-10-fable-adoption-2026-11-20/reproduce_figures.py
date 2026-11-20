#!/usr/bin/env python3
"""Reproduce rung 10's two numerical illustrations, using only Python's stdlib.

Daisyworld: Watson & Lovelock (1983), equations 1-8; fertile fraction 1;
q=2.06e9 K^4. Euler dt=.1, checked against dt=.05. At each luminosity
step reseed any absent type at 1e-8 coverage (colonization convention),
then run 40,000 steps; retain the last state as the next initial state.

Serving: a hypothetical continuous-batch decode server, NOT a measurement.
Poisson arrivals; FCFS queue, 128 active slots; prefill is a separate,
uncongested .15-second delay after admission. All ready active requests
receive one token at the end of a decode iteration. A batch costs
.020 + .0006*N seconds. Admissions during an iteration join the next.
Every request produces 200 tokens. Goodput meets TTFT <=2s and mean
inter-token gap <=.065s (199 gaps). Count completions in [300,1800)s.
Rates beyond capacity have growing queues: these are finite-window
stress tests, not steady states to which Little's law can be applied.
Seed 20261120 + 100*arrival_rate for each point; no cherry-picked trials.
"""
from pathlib import Path
from collections import deque
import random, math, csv, json

OUT=Path(__file__).resolve().parent

def daisy(dt=.1):
    b=w=1e-8; rows=[]
    for j in range(111):
        luminosity=.6+j*.01
        b=max(b,1e-8); w=max(w,1e-8)
        for k in range(round(4000/dt)):
            ground=1-b-w
            a=.25*b+.75*w+.5*ground
            tk4=917*luminosity*(1-a)/5.67e-8
            tb=(tk4+2.06e9*(a-.25))**.25-273
            tw=(tk4+2.06e9*(a-.75))**.25-273
            gb=max(0,1-.003265*(22.5-tb)**2)
            gw=max(0,1-.003265*(22.5-tw)**2)
            b=max(0,b+dt*b*(ground*gb-.3))
            w=max(0,w+dt*w*(ground*gw-.3))
            assert b+w <= 1+1e-9
        a=.25*b+.75*w+.5*(1-b-w)
        rows.append(dict(luminosity=luminosity,
                         bare=(917*luminosity*.5/5.67e-8)**.25-273,
                         living=(917*luminosity*(1-a)/5.67e-8)**.25-273,
                         black=b,white=w))
    return rows

def serving(rate):
    rng=random.Random(20261120+round(100*rate))
    # Request record: arrival, ready-time, tokens-left, first-token-time.
    next_arrival=rng.expovariate(rate)
    q=deque(); active=[]; t=0.; completed=good=0; latency=0.
    area=0.; arrivals=0
    while t<1800:
        while next_arrival<=t:
            q.append(next_arrival); arrivals+=1
            next_arrival+=rng.expovariate(rate)
        while q and len(active)<128:
            active.append([q.popleft(),t+.15,200,None])
        ready=[r for r in active if r[1]<=t]
        if ready:
            end=t+.020+.0006*len(ready)
        else:
            end=min(next_arrival,min((r[1] for r in active),default=math.inf))
        # Integrate in-flight population, including arrivals within iteration.
        area+=max(0,min(end,1800)-max(t,300))*(len(q)+len(active))
        while next_arrival<end:
            q.append(next_arrival); arrivals+=1
            area+=max(0,min(end,1800)-max(next_arrival,300))
            next_arrival+=rng.expovariate(rate)
        if ready:
            done=[]
            for r in ready:
                r[2]-=1
                if r[3] is None: r[3]=end
                if r[2]==0:
                    done.append(r)
                    if 300<=end<1800:
                        completed+=1; latency+=end-r[0]
                        good+=(r[3]-r[0]<=2 and (end-r[3])/199<=.065)
            for r in done: active.remove(r)
        t=end
    return dict(arrival_rate=rate,throughput=completed/1500,goodput=good/1500,
                mean_completed_latency=latency/completed,
                mean_inflight=area/1500,queue_at_end=len(q),arrivals=arrivals)

def write(name,rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)

if __name__=='__main__':
    d=daisy(); check=daisy(.05)
    diff=max(abs(a['living']-b['living']) for a,b in zip(d,check))
    assert diff<.02, diff
    s=[serving(j/2) for j in range(1,21)]
    assert all(0<=r['goodput']<=r['throughput'] for r in s)
    peak=max(s,key=lambda r:r['goodput'])
    write('daisyworld.csv',d);write('serving-goodput.csv',s)
    result={'daisy_dt_halving_max_temperature_difference':diff,
            'daisy_living_range':[min(r['luminosity'] for r in d if r['black']+r['white']>.001), max(r['luminosity'] for r in d if r['black']+r['white']>.001)],
            'serving_peak':peak,'serving_max_throughput':max(r['throughput'] for r in s)}
    (OUT/'simulation-checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
