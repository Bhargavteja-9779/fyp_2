#!/usr/bin/env python3
"""Download ESAC-Net report PDFs (polite, with backoff). Writes into data/raw/esac_net_reports/."""
import sys, os, time, hashlib
sys.path.insert(0, os.path.dirname(__file__))
from fetch import fetch
D="/home/user/fyp_2/data/raw/esac_net_reports/"
U="https://www.ecdc.europa.eu"
FILES={
 "ESAC-Net-AER-2025.pdf":"/sites/default/files/documents/ESAC-Net-AER-2025.pdf",
 "ESAC-Net_report-2023.pdf":"/sites/default/files/documents/ESAC-Net_report-2023.pdf",
 "AER-antimicrobial-consumption_2022.pdf":"/sites/default/files/documents/AER-antimicrobial-consumption.pdf",
 "ESAC-Net_AER_2021_final-rev.pdf":"/sites/default/files/documents/ESAC-Net_AER_2021_final-rev.pdf",
 "ESAC-Net_AER-2020.pdf":"/sites/default/files/documents/ESAC-Net%20AER-2020-Antimicrobial-consumption-in-the-EU-EEA.pdf",
 "AER-2019-Antimicrobial-consumption.pdf":"/sites/default/files/documents/Antimicrobial-consumption-in-the-EU-Annual-Epidemiological-Report-2019.pdf",
 "AER-2018-Antimicrobial-consumption-EU-EEA.pdf":"/sites/default/files/documents/Antimicrobial-consumption-EU-EEA.pdf",
 "antimicrobial-consumption-europe-esac-net-2012.pdf":"/sites/default/files/media/en/publications/Publications/antimicrobial-consumption-europe-esac-net-2012.pdf",
}
extra=sys.argv[1:]  # name=path pairs
for e in extra:
    n,p=e.split("=",1); FILES[n]=p
for n,p in FILES.items():
    out=D+n
    if os.path.exists(out) and os.path.getsize(out)>10000: continue
    c=fetch(U+p if p.startswith("/") else p,out); print(c,n,flush=True); time.sleep(20)
    if c!=200 and os.path.exists(out): os.rename(out,out+".failed")
