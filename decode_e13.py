#!/usr/bin/env python3
"""Recover the two unordered labels in an E13 WAV. Standard library only."""
import argparse, wave, struct, zlib, json, csv, sys

def decode(path):
    out=[]
    with wave.open(path,'rb') as w:
        if (w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes())!=(2,2,48000,455*48000):
            raise ValueError('Expected original E13 48 kHz, stereo, 16-bit PCM WAV (455 s).')
        def get_bytes(frame,n):
            w.setpos(frame); raw=w.readframes(n*8); bits=[raw[i*4]&1 for i in range(n*8)]; return bytes(sum(bits[j+k]<<(7-k) for k in range(8)) for j in range(0,len(bits),8))
        for i in range(13):
            copies=[]
            for offset in (1,8,15):
                try:
                    frame=(i*35+offset)*48000; h=get_bytes(frame,7)
                    if h[:5]!=b'E13v1': continue
                    n=struct.unpack('>H',h[5:])[0]
                    if not 1<=n<=1024: continue
                    data=get_bytes(frame,7+n+4); payload=data[7:7+n]
                    if zlib.crc32(payload)!=struct.unpack('>I',data[-4:])[0]:continue
                    obj=json.loads(payload)
                    if obj['n']!=i+1 or obj['a']==obj['b']:continue
                    copies.append((obj['a'],obj['b']))
                except (ValueError,KeyError,IndexError,struct.error):continue
            if not copies or len(set(copies))!=1:raise ValueError(f'Interval {i+1}: missing or inconsistent payload.')
            a,b=copies[0];out.append({'interval':i+1,'A':a,'B':b,'valid_copies':len(copies)})
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('wav');p.add_argument('--csv',help='Write decoded pairs to this CSV file instead of stdout.');args=p.parse_args()
    try: rows=decode(args.wav)
    except (OSError,wave.Error,ValueError) as e:sys.exit(str(e))
    f=open(args.csv,'w',newline='',encoding='utf-8') if args.csv else sys.stdout
    writer=csv.DictWriter(f,fieldnames=['interval','A','B','valid_copies']);writer.writeheader();writer.writerows(rows)
    if args.csv:f.close()
