#!/usr/bin/env python3
"""Polite fetch with backoff for www.ecdc.europa.eu. Usage: fetch.py URL OUTFILE"""
import sys, time, subprocess, os
CA="/root/.ccr/ca-bundle.crt"
def fetch(url, out, tries=6):
    delay=20
    for i in range(tries):
        r=subprocess.run(["curl","-sL","--cacert",CA,"-A","Mozilla/5.0 (research; esac extraction)","-o",out,"-w","%{http_code}",url],capture_output=True,text=True)
        code=r.stdout.strip()
        if code=="200": return 200
        if code in("404","403","410"): return int(code)
        time.sleep(min(delay,120)); delay*=2
    return int(code or 0)
if __name__=="__main__":
    c=fetch(sys.argv[1],sys.argv[2]); print(c, sys.argv[1]); 
    time.sleep(20)
