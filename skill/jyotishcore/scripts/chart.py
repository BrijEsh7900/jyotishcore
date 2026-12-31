#!/usr/bin/env python3
"""Privacy-preserving chart calculations. JSON stdin -> JSON stdout; no network or storage."""
from __future__ import annotations
import argparse
import calendar
import json
import math
import sys
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from itertools import combinations
from pathlib import Path
import approx_astronomy as approx

UTC = timezone.utc
YEAR = 365.2425
SIGNS = "Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces".split()
CLASSICAL = "Sun Moon Mars Mercury Jupiter Venus Saturn".split()
RULERS = "Mars Venus Mercury Moon Sun Mercury Venus Mars Jupiter Saturn Saturn Jupiter".split()
NAK = ("Ashwini|Bharani|Krittika|Rohini|Mrigashira|Ardra|Punarvasu|Pushya|Ashlesha|Magha|"
       "Purva Phalguni|Uttara Phalguni|Hasta|Chitra|Swati|Vishakha|Anuradha|Jyeshtha|Mula|"
       "Purva Ashadha|Uttara Ashadha|Shravana|Dhanishtha|Shatabhisha|Purva Bhadrapada|"
       "Uttara Bhadrapada|Revati").split("|")
DASHA = "Ketu Venus Sun Moon Mars Rahu Jupiter Saturn Mercury".split()
YEARS = dict(zip(DASHA, [7,20,6,10,7,18,16,19,17]))
VARGAS = [1,2,3,4,7,9,10,12,16,20,24,27,30,40,45,60]
STEMS = "Jia Yi Bing Ding Wu Ji Geng Xin Ren Gui".split()
BRANCHES = "Zi Chou Yin Mao Chen Si Wu Wei Shen You Xu Hai".split()
ANIMALS = "Rat Ox Tiger Rabbit Dragon Snake Horse Goat Monkey Rooster Dog Pig".split()
ELEMENTS = ["Wood","Fire","Earth","Metal","Water"]
HIDDEN = [[9],[5,9,7],[0,2,4],[1],[4,1,9],[2,4,6],[3,5],[5,3,1],[6,8,4],[7],[4,7,3],[8,0]]
YOGAS = ("Vishkambha Priti Ayushman Saubhagya Shobhana Atiganda Sukarma Dhriti Shula Ganda "
         "Vriddhi Dhruva Vyaghata Harshana Vajra Siddhi Vyatipata Variyana Parigha Shiva "
         "Siddha Sadhya Shubha Shukla Brahma Indra Vaidhriti").split()
BAV = {
"Sun": ["1 2 4 7 8 9 10 11","3 6 10 11","1 2 4 7 8 9 10 11","3 5 6 9 10 11 12","5 6 9 11","6 7 12","1 2 4 7 8 9 10 11","3 4 6 10 11 12"],
"Moon": ["3 6 7 8 10 11","1 3 6 7 9 10 11","2 3 5 6 10 11","1 3 4 5 7 8 10 11","1 2 4 7 8 10 11","3 4 5 7 9 10 11","3 5 6 11","3 6 10 11"],
"Mars": ["3 5 6 10 11","3 6 11","1 2 4 7 8 10 11","3 5 6 11","6 10 11 12","6 8 11 12","1 4 7 8 9 10 11","1 3 6 10 11"],
"Mercury": ["5 6 9 11 12","2 4 6 8 10 11","1 2 4 7 8 9 10 11","1 3 5 6 9 10 11 12","6 8 11 12","1 2 3 4 5 8 9 11","1 2 4 7 8 9 10 11","1 2 4 6 8 10 11"],
"Jupiter": ["1 2 3 4 7 8 9 10 11","2 5 7 9 11","1 2 4 7 8 10 11","1 2 4 5 6 9 10 11","1 2 3 4 7 8 10 11","2 5 6 9 10 11","3 5 6 12","1 2 4 5 6 7 9 10 11"],
"Venus": ["8 11 12","1 2 3 4 5 8 9 11 12","3 4 6 9 11 12","3 5 6 9 11","5 8 9 10 11","1 2 3 4 5 8 9 10 11","3 4 5 8 9 10 11","1 2 3 4 5 8 9 11"],
"Saturn": ["1 2 4 7 8 10 11","3 6 11","3 5 6 10 11 12","6 8 9 10 11 12","5 6 11 12","6 11 12","3 5 6 11","1 3 4 6 10 11"],
}
def norm(x): return x % 360
def delta(x): return (x+180)%360-180
def sgn(x): return int(norm(x)//30)
def sign(x): return SIGNS[sgn(x)]
def jd(t): return approx.julian_day(t.astimezone(UTC))
def fromjd(j): return datetime(2000,1,1,12,tzinfo=UTC)+timedelta(days=j-2451545)
def iso(t): return t.astimezone(UTC).isoformat(timespec="seconds")
def house(p,a): return (sgn(p)-sgn(a))%12+1
def rotate(seq,p): i=seq.index(p);return seq[i:]+seq[:i]
def utc_stamp(s):
    d=datetime.fromisoformat(s.replace("Z","+00:00"))
    if d.tzinfo is None: raise ValueError("as_of and scan datetimes require explicit UTC offset")
    return d.astimezone(UTC)
def resolve_local(d,t,tz,fold=None):
    """Reject nonexistent local times and require fold for repeated DST times."""
    naive=datetime.combine(d,t)
    if not isinstance(tz,ZoneInfo): raise ValueError("use an IANA timezone")
    valid=[]
    for f in (0,1):
        cand=naive.replace(tzinfo=tz,fold=f)
        if cand.astimezone(UTC).astimezone(tz).replace(tzinfo=None)==naive:
            valid.append(cand)
    if not valid: raise ValueError("nonexistent local time; verify DST transition")
    if len(valid)==2 and valid[0].utcoffset()!=valid[1].utcoffset():
        if fold not in (0,1): raise ValueError("ambiguous local time; specify fold 0 or 1")
        return valid[fold]
    return valid[0]

class Ephemeris:
    """Use optional Swiss/Moshier when explicitly available; otherwise bounded approximation."""
    def __init__(self, backend):
        self.swe=None
        if backend!="approx":
            try:
                import swisseph
                self.swe=swisseph
            except ImportError:
                if backend=="swiss": raise ValueError("Swiss Ephemeris is not installed")
        self.name="Swiss Ephemeris / Moshier" if self.swe else "approximate orbital elements; mean node only"
    def check(self,j):
        # restrict all backends to a conservative interoperable range
        if not 1900 <= fromjd(j).year <= 2050: raise ValueError("ephemeris dates must be 1900–2050")
    def planets(self,j,sidereal=False):
        self.check(j)
        if self.swe:
            s=self.swe
            ids={"Sun":s.SUN,"Moon":s.MOON,"Mercury":s.MERCURY,"Venus":s.VENUS,"Mars":s.MARS,
                 "Jupiter":s.JUPITER,"Saturn":s.SATURN,"Uranus":s.URANUS,"Neptune":s.NEPTUNE,
                 "Pluto":s.PLUTO,"Rahu":s.TRUE_NODE,"Rahu_mean":s.MEAN_NODE}
            s.set_sid_mode(s.SIDM_LAHIRI)
            flags=s.FLG_MOSEPH|s.FLG_SPEED|(s.FLG_SIDEREAL if sidereal else 0)
            out={};sp={}
            for k,p in ids.items():
                x,ret=s.calc_ut(j,p,flags)
                if not ret&s.FLG_MOSEPH: raise ValueError("unexpected Swiss backend; no silent fallback")
                out[k]=norm(x[0]);sp[k]=x[3]
            out["Ketu"]=norm(out["Rahu"]+180);out["Ketu_mean"]=norm(out["Rahu_mean"]+180)
            sp["Ketu"]=sp["Rahu"];sp["Ketu_mean"]=sp["Rahu_mean"]
            return out,sp
        l=approx.tropical_longitudes(j); l2=approx.tropical_longitudes(j+.05)
        l["Rahu"]=l.pop("North Node");l["Ketu"]=l.pop("South Node")
        l2["Rahu"]=l2.pop("North Node");l2["Ketu"]=l2.pop("South Node")
        ay=self.ayan(j) if sidereal else 0
        return {k:norm(v-ay) for k,v in l.items()},{k:delta(l2[k]-v)/.05 for k,v in l.items()}
    def ayan(self,j):
        if self.swe:
            self.swe.set_sid_mode(self.swe.SIDM_LAHIRI)
            return self.swe.get_ayanamsa_ut(j)
        return 23.85304+(j-2451545.0)/365.25*(50.2388/3600)
    def angles(self,j,lat,lon,sidereal):
        if abs(lat)>=66 and not self.swe: raise ValueError("fallback angles restricted to |latitude| < 66°")
        if self.swe:
            s=self.swe;s.set_sid_mode(s.SIDM_LAHIRI)
            _,a=s.houses_ex(j,lat,lon,b'W',s.FLG_SIDEREAL if sidereal else 0)
            return norm(a[0]),norm(a[1])
        return approx.ascendant_mc(j,lat,lon,self.ayan(j) if sidereal else 0)
    def sun(self,j,sidereal=False):
        self.check(j)
        if self.swe:
            s=self.swe;s.set_sid_mode(s.SIDM_LAHIRI)
            return norm(s.calc_ut(j,s.SUN,s.FLG_MOSEPH|(s.FLG_SIDEREAL if sidereal else 0))[0][0])
        return norm(approx._sun(j-2451543.5)["lon"]-(self.ayan(j) if sidereal else 0))

def varga(lon,n):
    s=sgn(lon);d=norm(lon)%30;p=min(n-1,int(d*n/30));odd=s%2==0;mode=s%3
    if n==1: return s
    if n==2: return (4 if p==0 else 3) if odd else (3 if p==0 else 4)
    if n==30:
        bounds,vals=([5,10,18,25,30],[0,10,8,2,6]) if odd else ([5,12,20,25,30],[1,5,11,9,7])
        return next(v for b,v in zip(bounds,vals) if d<b)
    starts={3:s+4*p,4:s+3*p,7:s+(0 if odd else 6)+p,9:s+[0,8,4][mode]+p,
            10:s+(0 if odd else 8)+p,12:s+p,16:[0,4,8][mode]+p,20:[0,8,4][mode]+p,
            24:(4 if odd else 3)+p,27:[0,3,6,9][s%4]+p,40:(0 if odd else 6)+p,
            45:[0,4,8][mode]+p,60:s+p}
    return starts[n]%12
def nakshatra(x):
    n=int(norm(x)/(40/3));p=min(4,int((norm(x)-n*(40/3))/(10/3))+1)
    return {"name":NAK[n],"index":n+1,"pada":p,"lord":DASHA[n%9]}
def panchanga(sun,moon):
    e=norm(moon-sun);i=int(e/12);k=int(e/6);y=int(norm(sun+moon)/(40/3))
    karana="Kimstughna" if k==0 else ["Shakuni","Chatushpada","Naga"][k-57] if k>=57 else ["Bava","Balava","Kaulava","Taitila","Garaja","Vanija","Vishti"][(k-1)%7]
    return {"elongation_deg":round(e,6),"tithi":i+1,"paksha":"Shukla" if i<15 else "Krishna",
            "tithi_in_paksha":i%15+1,"karana":karana,"yoga":YOGAS[y],"yoga_index":y+1}
def dashas(moon,birth,asof):
    n=int(norm(moon)/(40/3));lord=DASHA[n%9];f=(norm(moon)-n*40/3)/(40/3)
    start=birth-timedelta(days=f*YEARS[lord]*YEAR);out=[];active=None
    for p in rotate(DASHA,lord):
        end=start+timedelta(days=YEARS[p]*YEAR)
        md={"lord":p,"start":iso(start),"end":iso(end),"antardashas":[]}
        a=start
        for q in rotate(DASHA,p):
            b=a+timedelta(days=YEARS[p]*YEARS[q]*YEAR/120)
            ad={"lord":q,"start":iso(a),"end":iso(b)}
            if a<=asof<b:
                pd=[];c=a
                for z in rotate(DASHA,q):
                    d=c+timedelta(days=YEARS[p]*YEARS[q]*YEARS[z]*YEAR/14400)
                    pd.append({"lord":z,"start":iso(c),"end":iso(d),"active":c<=asof<d})
                    c=d
                ad["pratyantardashas"]=pd;active={"MD":p,"AD":q,"PD":next((x["lord"] for x in pd if x["active"]),None)}
            md["antardashas"].append(ad);a=b
        out.append(md);start=end
    return {"days_per_year":YEAR,"birth_balance_years":round((1-f)*YEARS[lord],6),"active_at_as_of":active,"periods":out}
def ashtaka(l):
    g=CLASSICAL+["ASC"];rows={}
    for p,ls in BAV.items():
        v=[0]*12
        for giver,offsets in zip(g,ls):
            for offset in map(int,offsets.split()):v[(sgn(l[giver])+offset-1)%12]+=1
        rows[p]=v
    sav=[sum(v[i] for v in rows.values()) for i in range(12)]
    assert [sum(v) for v in rows.values()]==[48,49,39,54,56,52,39] and sum(sav)==337
    return {"convention":"unreduced Rani Astro-style contributor table","sign_order":SIGNS,"BAV":rows,"SAV":sav,"total":sum(sav)}
def jaimini(l):
    rank=sorted(CLASSICAL,key=lambda p:l[p]%30,reverse=True);roles=["AK","AmK","BK","MK","PK","GK","DK"]
    pairs=dict(zip(roles,rank));asc=sgn(l["ASC"]);h12=(asc+11)%12;lord=RULERS[h12];ls=sgn(l[lord]);ul=(2*ls-h12)%12
    asp={}
    for i in range(12):
        if i%3==0: dest=[j for j in range(12) if j%3==1 and j!=(i+1)%12]
        elif i%3==1: dest=[j for j in range(12) if j%3==0 and j!=(i-1)%12]
        else: dest=[j for j in range(12) if j%3==2 and j!=i]
        asp[SIGNS[i]]=[SIGNS[j] for j in dest]
    return {"karakas":pairs,"ranked_intrasign_deg":[[p,round(l[p]%30,6)] for p in rank],
            "near_ties":[[a,b] for a,b in zip(rank,rank[1:]) if abs(l[a]%30-l[b]%30)<.25],
            "karakamsha":SIGNS[varga(l[rank[0]],9)],"upapada_raw_projection":SIGNS[ul],
            "upapada_exception_review":ul in (h12,(h12+6)%12),"rashi_drishti":asp}
def nadi_groups(l):
    directions=["east/fire","south/earth","west/air","north/water"]
    planets=[p for p in CLASSICAL+["Rahu","Ketu"] if p in l]
    return {direction:[{"planet":p,"sign":sign(l[p]),"degree":round(l[p]%30,6),"dispositor":RULERS[sgn(l[p])]}
                       for p in sorted(planets,key=lambda p:(sgn(l[p]),l[p]%30)) if sgn(l[p])%4==i]
            for i,direction in enumerate(directions)}
def firdaria(birth,asof,night):
    day=["Sun","Venus","Mercury","Moon","Saturn","Jupiter","Mars"]
    order=rotate(day,"Moon") if night else day
    durations=dict(zip(day,[10,8,13,9,11,12,7]))
    start=birth;out=[];active=None
    for p in order:
        end=start+timedelta(days=durations[p]*YEAR)
        row={"lord":p,"start":iso(start),"end":iso(end)}
        if start<=asof<end:
            qseq=rotate(order,p); elapsed=(asof-start).total_seconds()/(end-start).total_seconds()
            active={"major":p,"minor":qseq[min(6,int(elapsed*7))]}
        out.append(row);start=end
    return {"convention":"seven planetary periods, equal seven subdivisions; nodes omitted, not entire lifetime",
            "periods":out,"active":active}
def graha(l):
    out={}
    for p in CLASSICAL:
        offsets=[7]+{"Mars":[4,8],"Jupiter":[5,9],"Saturn":[3,10]}.get(p,[])
        out[p]=[SIGNS[(sgn(l[p])+o-1)%12] for o in offsets]
    return out
def yoga_flags(l):
    h={p:house(l[p],l["ASC"]) for p in CLASSICAL};kendra=lambda n:n in (1,4,7,10)
    own={"Mars":{0,7},"Mercury":{2,5},"Jupiter":{8,11},"Venus":{1,6},"Saturn":{9,10}}
    exalt={"Mars":9,"Mercury":5,"Jupiter":3,"Venus":11,"Saturn":6}
    out=[]
    for p,n in zip(own,["Ruchaka","Bhadra","Hamsa","Malavya","Sasa"]):
        if kendra(h[p]) and (sgn(l[p]) in own[p] or sgn(l[p])==exalt[p]):out.append(n+" (basic occupation condition)")
    if (sgn(l["Jupiter"])-sgn(l["Moon"]))%3==0:out.append("Gajakesari (broad Moon-kendra condition)")
    if sgn(l["Sun"])==sgn(l["Mercury"]):out.append("Budha-Aditya (same-sign condition)")
    if sgn(l["Moon"])==sgn(l["Mars"]):out.append("Chandra-Mangala (conjunction condition)")
    return out
def rows(l,sp,sidereal):
    a=l.get("ASC");ret={}
    for p,v in l.items():
        r={"longitude_deg":round(v,6),"sign":sign(v),"degree_in_sign":round(v%30,6)}
        if a is not None:r["whole_sign_house"]=house(v,a)
        if p in sp:r["speed_deg_day"]=round(sp[p],6);r["retrograde"]=sp[p]<0
        if sidereal:r["nakshatra"]=nakshatra(v)
        ret[p]=r
    return ret
def aspects(l,orb=6):
    out=[]
    for (p,a),(q,b) in combinations(l.items(),2):
        if p.endswith("_mean") or q.endswith("_mean"):continue
        sep=abs(delta(a-b));angle=min([0,60,90,120,180],key=lambda x:abs(x-sep));o=abs(sep-angle)
        if o<=orb:out.append({"points":[p,q],"angle":angle,"orb":round(o,5)})
    return sorted(out,key=lambda x:x["orb"])
def complete_age(b,d):
    return d.year-b.year-((d.month,d.day)<(b.month,b.day))
def year_reduction(n):
    return (n-1)%9+1
def pillar(si,bi):
    si%=10;bi%=12
    return {"stem":STEMS[si],"stem_element":ELEMENTS[si//2],"stem_polarity":"Yang" if si%2==0 else "Yin",
            "branch":BRANCHES[bi],"animal":ANIMALS[bi],"hidden_stems":[STEMS[i] for i in HIDDEN[bi]]}
def solar_root(eph,target,lo,hi,sidereal=False):
    """For Sun's monotone advancement in a short bracket; rejects unbracketed target."""
    f=lambda j:delta(eph.sun(j,sidereal)-target)
    if not f(lo)<=0<=f(hi):raise ValueError("solar longitude root not bracketed")
    for _ in range(44):
        mid=(lo+hi)/2
        if f(mid)<0:lo=mid
        else:hi=mid
    return (lo+hi)/2
def ten_god(dm,other):
    relation=(other//2-dm//2)%5;same=dm%2==other%2
    return [("Friend","Rob Wealth"),("Eating God","Hurting Officer"),("Indirect Wealth","Direct Wealth"),
            ("Seven Killings","Direct Officer"),("Indirect Resource","Direct Resource")][relation][not same]
def bazi(eph,local,direction=None,time_known=True):
    j=jd(local);sl=eph.sun(j);y=local.year
    sy=y-1 if local.month in (1,2) and sl<315 else y
    ys=(sy-4)%10;yb=(sy-4)%12;mo=int(norm(sl-315)//30);ms=(2*(ys%5)+2+mo)%10;mb=(2+mo)%12
    jdn=local.date().toordinal()+1721425;ds=(jdn+49)%10;db=(jdn+49)%12
    hb=((local.hour+1)//2)%12;hs=(2*ds+hb)%10
    pillars={"year":pillar(ys,yb),"month":pillar(ms,mb),"day":pillar(ds,db)}
    gods={"year":ten_god(ds,ys),"month":ten_god(ds,ms)}
    if time_known:pillars["hour"]=pillar(hs,hb);gods["hour"]=ten_god(ds,hs)
    result={"convention":"solar terms; local civil midnight day; same-date late Zi hour; no automatic gender inference",
            "solar_year":sy,"solar_longitude":round(sl,6),"pillars":pillars,"day_master":STEMS[ds],"ten_gods":gods}
    if direction and time_known:
        if direction not in ("forward","reverse"):raise ValueError("luck_direction must be forward or reverse")
        base=norm(315+30*mo);tar=norm(base+30) if direction=="forward" else base
        root=solar_root(eph,tar,j,j+35) if direction=="forward" else solar_root(eph,tar,j-35,j)
        age=abs(root-j)/3;first=local.astimezone(UTC)+timedelta(days=age*YEAR);step=1 if direction=="forward" else -1
        result["luck"]={"direction":direction,"solar_term_utc":iso(fromjd(root)),"approx_start_age_years":round(age,5),
                        "decades":[{"start":iso(first+timedelta(days=i*10*YEAR)),"end":iso(first+timedelta(days=(i+1)*10*YEAR)),
                                    **pillar(ms+step*(i+1),mb+step*(i+1))} for i in range(8)]}
    return result

def year_cycle(sy):
    star=year_reduction(11-year_reduction(sy))
    return {"nine_star_ki_annual":star,"nine_star_boundary":"Li Chun; annual only",
            "sexagenary_solar_year":pillar(sy-4,sy-4)}
def numerology(d,asof):
    raw=sum(map(int,d.strftime("%Y%m%d")))
    return {"method":"Pythagorean digit reduction; no master-number retention; date only",
            "life_path":year_reduction(raw),"birth_day":year_reduction(d.day),
            "personal_year":year_reduction(d.month+d.day+asof.year)}
def sect_lots(l,eph,j,lat,lon):
    # Ecliptic longitude approximation to Sun RA/declination; sufficiently robust except near horizon.
    sl=math.radians(l["Sun"]);eps=math.radians(approx.obliquity(j-2451543.5))
    ra=math.atan2(math.sin(sl)*math.cos(eps),math.cos(sl))
    dec=math.asin(math.sin(eps)*math.sin(sl));ha=math.radians(approx.gmst_deg(j)+lon)-ra
    phi=math.radians(lat);alt=math.degrees(math.asin(max(-1,min(1,math.sin(phi)*math.sin(dec)+math.cos(phi)*math.cos(dec)*math.cos(ha)))))
    night=alt<0;f=norm(l["ASC"]+(l["Sun"]-l["Moon"] if night else l["Moon"]-l["Sun"]))
    spirit=norm(2*l["ASC"]-f)
    return {"sect":"night" if night else "day","approx_solar_altitude_deg":round(alt,3),"near_horizon":abs(alt)<1,
            "Fortune":{"longitude_deg":round(f,6),"sign":sign(f)},"Spirit":{"longitude_deg":round(spirit,6),"sign":sign(spirit)}}
def return_chart(eph,natal_j,local,year,lat,lon,sid):
    if not isinstance(year,int) or not 1900<=year<=2050:raise ValueError("return_year must be 1900–2050")
    target=eph.sun(natal_j,sid);day=min(local.day,calendar.monthrange(year,local.month)[1])
    t=datetime(year,local.month,day,12,tzinfo=UTC);r=solar_root(eph,target,jd(t)-4,jd(t)+4,sid)
    l,sp=eph.planets(r,sid);a,m=eph.angles(r,lat,lon,sid);l.update(ASC=a,MC=m)
    return {"utc":iso(fromjd(r)),"location":{"latitude":lat,"longitude":lon},"positions":rows(l,sp,sid)}
def coords(v):
    lat=float(v["latitude"]);lon=float(v["longitude"])
    if not math.isfinite(lat) or not math.isfinite(lon) or not -90<lat<90 or not -180<=lon<=180:
        raise ValueError("coordinates invalid")
    return lat,lon
def scan_contacts(eph,l,scan,sid):
    start=utc_stamp(scan["start"]);end=utc_stamp(scan["end"]);span=(end-start).total_seconds()/86400
    if not 0<span<=366:raise ValueError("scan interval must be <=366 days")
    bodies=scan.get("bodies",["Jupiter","Saturn"])
    if not isinstance(bodies,list) or not bodies or any(p not in ["Jupiter","Saturn","Mars","Venus","Mercury","Sun","Moon","Uranus","Neptune","Pluto","Rahu","Ketu"] for p in bodies):
        raise ValueError("invalid scan bodies")
    targets=scan.get("targets",[p for p in CLASSICAL if p in l])
    if not isinstance(targets,list) or not targets or any(p not in l for p in targets):raise ValueError("invalid scan targets")
    angles=scan.get("angles",[0,60,90,120,180])
    if not isinstance(angles,list) or any(a not in (0,60,90,120,180) for a in angles):raise ValueError("invalid scan angles")
    # 6h grid; root signed angular difference to target +/- aspect; avoid wrap crossings.
    js=[jd(start)+i/4 for i in range(math.ceil(span*4))]+[jd(end)]
    cache=[eph.planets(x,sid)[0] for x in js];out=[]
    for p in set(bodies):
        if p not in cache[0]:continue
        for q in set(targets):
            for a in set(angles):
                for orient in ([a] if a in (0,180) else [a,-a]):
                    t=norm(l[q]+orient)
                    for i in range(len(js)-1):
                        v=delta(cache[i][p]-t);w=delta(cache[i+1][p]-t)
                        if v*w>0 or abs(v-w)>90:continue
                        lo,hi=js[i],js[i+1]
                        for _ in range(24):
                            m=(lo+hi)/2;z=delta(eph.planets(m,sid)[0][p]-t)
                            if v*z<=0:hi=m
                            else:lo=m;v=z
                        stamp=fromjd((lo+hi)/2)
                        if not start<=stamp<end:continue
                        if not any(o["transit"]==p and o["natal"]==q and o["angle"]==a and abs((utc_stamp(o["utc"])-stamp).total_seconds())<300 for o in out):
                            out.append({"transit":p,"natal":q,"angle":a,"utc":iso(stamp)})
    return sorted(out,key=lambda x:x["utc"])
def calculate(data,backend="auto"):
    allowed={"date","time","timezone","fold","latitude","longitude","as_of","uncertainty_minutes","luck_direction","return_year","return_location","scan","mode"}
    if not isinstance(data,dict) or set(data)-allowed:raise ValueError("unexpected fields; no names or identifying data accepted")
    if not 1900<=date.fromisoformat(data["date"]).year<=2050:raise ValueError("date outside 1900–2050")
    d=date.fromisoformat(data["date"]);tz=ZoneInfo(data["timezone"]);known=data.get("time") not in (None,"")
    local=resolve_local(d,time.fromisoformat(data["time"]) if known else time(12),tz,data.get("fold"))
    if local.timetz().tzinfo is None:raise ValueError("timezone resolution failed")
    if known and time.fromisoformat(data["time"]).tzinfo:raise ValueError("time must be local clock time without offset")
    if bool(data.get("return_year"))!=bool(data.get("return_location")):raise ValueError("return_year and return_location must be supplied together")
    eph=Ephemeris(backend);j=jd(local);asof=utc_stamp(data["as_of"]) if "as_of" in data else None
    if asof and asof<local.astimezone(UTC):raise ValueError("as_of precedes birth")
    mode=data.get("mode","integrated")
    if mode not in ("vedic","western","bazi","integrated"):raise ValueError("mode must be vedic, western, bazi or integrated")
    out={"schema_version":"1.0","backend":eph.name,"mode":mode,"time_known":known,
         "precision":"optional Swiss Moshier if selected; fallback approximate; not predictive validity",
         "utc":iso(local) if known else None,"julian_day_ut":round(j,9) if known else None,
         "as_of_utc":iso(asof) if asof else None,"warnings":[]}
    if not known:
        out["warnings"].append("Unknown time: no houses, angles, vargas, exact dasha, hour pillar, returns, progressions or scan. Day endpoints are not natal measurements.")
        l0=resolve_local(d,time(0),tz);l1=resolve_local(d+timedelta(days=1),time(0),tz)-timedelta(seconds=1)
        for sid,key in [(False,"western_date_range"),(True,"vedic_date_range")]:
            if mode not in ("integrated","vedic" if sid else "western"):continue
            a=eph.planets(jd(l0),sid)[0];b=eph.planets(jd(l1),sid)[0]
            out[key]={p:{"start_deg":round(a[p],5),"end_deg":round(b[p],5),"endpoint_signs":[sign(a[p]),sign(b[p])]} for p in a}
        if mode in ("integrated","bazi"):
            x=bazi(eph,l0,time_known=False);y=bazi(eph,l1,time_known=False)
            out["bazi_date_range"]={"start_pillars":x["pillars"],"end_pillars":y["pillars"],"hour_omitted":True}
        return out
    if mode!="bazi":lat,lon=coords(data)
    if not eph.swe:out["warnings"].append("Fallback positions are approximate; mean nodes only, Pluto omitted, no precision guarantees. Fine divisions/dasha dates require independent ephemeris verification.")
    uncertainty=float(data.get("uncertainty_minutes",0))
    if not math.isfinite(uncertainty) or not 0<=uncertainty<=720:raise ValueError("uncertainty_minutes must be 0–720")
    for sid,key in [(False,"western"),(True,"vedic")]:
        if mode not in ("integrated",key):continue
        l,sp=eph.planets(j,sid);a,mc=eph.angles(j,lat,lon,sid);l.update(ASC=a,MC=mc)
        chart={"zodiac":"Lahiri sidereal" if sid else "tropical","house_system":"whole sign","node":"true + mean" if eph.swe else "mean",
               "positions":rows(l,sp,sid),"house_rulers":{str(n):RULERS[(sgn(a)+n-1)%12] for n in range(1,13)}}
        if uncertainty:
            bounds=[]
            for shift in (-uncertainty,uncertainty):
                t=j+shift/1440;x=eph.planets(t,sid)[0];aa,_=eph.angles(t,lat,lon,sid);x["ASC"]=aa
                bounds.append({"offset_minutes":shift,"ascendant_sign":sign(aa),"moon_sign":sign(x["Moon"]),
                               **({"D9_ascendant":SIGNS[varga(aa,9)],"D10_ascendant":SIGNS[varga(aa,10)],"moon_nakshatra":nakshatra(x["Moon"])} if sid else {})})
            chart["time_sensitivity_endpoints"]=bounds
        if sid:
            chart["ayanamsa_mean_deg"]=round(eph.ayan(j),6)
            vp={p:v for p,v in l.items() if p in CLASSICAL+["ASC","Rahu","Ketu"]}
            chart["vargas"]={f"D{n}":{p:SIGNS[varga(v,n)] for p,v in vp.items()} for n in VARGAS}
            chart["varga_convention"]="declared classical mappings; high vargas especially sensitive; D60 natal-sign count"
            chart.update(panchanga=panchanga(l["Sun"],l["Moon"]),ashtakavarga=ashtaka(l),jaimini=jaimini(l),
                         graha_drishti=graha(l),nadi_directional_groups=nadi_groups(l),yoga_candidate_flags=yoga_flags(l),
                         vargottama=[p for p,v in vp.items() if varga(v,1)==varga(v,9)])
            if asof:chart["vimshottari"]=dashas(l["Moon"],local.astimezone(UTC),asof)
        else:
            chart["major_aspects_orb_6_deg"]=aspects(l);chart["sect_lots"]=sect_lots(l,eph,j,lat,lon)
            if asof:
                age=complete_age(d,asof.astimezone(tz).date());h=age%12+1
                chart["annual_profection"]={"completed_age":age,"house":h,"sign":SIGNS[(sgn(a)+h-1)%12],"lord":RULERS[(sgn(a)+h-1)%12]}
                adate=asof.astimezone(tz).date();months=(adate.year-d.year)*12+adate.month-d.month-(adate.day<min(d.day,calendar.monthrange(adate.year,adate.month)[1]))
                chart["monthly_profection"]={"house":(h-1+months%12)%12+1,"convention":"civil birthday month approximation"}
                chart["firdaria_subset"]=firdaria(local.astimezone(UTC),asof,chart["sect_lots"]["sect"]=="night")
                pr,_=eph.planets(j+(jd(asof)-j)/YEAR,False)
                chart["secondary_progressions"]={p:{"longitude_deg":round(v,6),"sign":sign(v)} for p,v in pr.items() if p in CLASSICAL}
        if asof:
            tr,ts=eph.planets(jd(asof),sid);chart["transits_as_of"]=rows(tr,ts,sid)
            chart["transit_to_natal_major_aspects"]=[{"transit":p,"natal":q,"angle":ang,"orb":round(abs(abs(delta(v-w))-ang),5)} for p,v in tr.items() if not p.endswith("_mean") for q,w in l.items() if not q.endswith("_mean") for ang in (0,60,90,120,180) if abs(abs(delta(v-w))-ang)<=3]
        if "return_year" in data:
            rlat,rlon=coords(data["return_location"]);res=return_chart(eph,j,local,data["return_year"],rlat,rlon,sid)
            if sid:
                mun=(sgn(a)+data["return_year"]-d.year)%12;res["muntha_sign"]=SIGNS[mun]
                res["muntha_house"]=(mun-SIGNS.index(res["positions"]["ASC"]["sign"]))%12+1
            chart["solar_return"]=res
        if "scan" in data:chart["transit_contacts"]=scan_contacts(eph,l,data["scan"],sid)
        out[key]=chart
    if mode in ("bazi","integrated"):
        out["bazi"]=bazi(eph,local,data.get("luck_direction"));out["calendar_cycles"]=year_cycle(out["bazi"]["solar_year"])
    weekday=d.weekday()
    burmese={0:"Tiger",1:"Lion",2:"Tusked Elephant" if local.hour<12 else "Tuskless Elephant",3:"Rat",4:"Guinea Pig",5:"Dragon",6:"Garuda"}
    out["burmese_weekday_symbol"]={"weekday":d.strftime("%A"),"animal":burmese[weekday],"convention":"civil weekday, Wednesday noon split; descriptive only"}
    if asof:out["numerology"]=numerology(d,asof.astimezone(tz).date())
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--backend",choices=["auto","approx","swiss"],default="auto",help="Swiss is optional and separately licensed; approximate fallback is labeled")
    a=p.parse_args()
    try:
        data=json.load(sys.stdin)
        print(json.dumps(calculate(data,a.backend),indent=2,ensure_ascii=False,allow_nan=False))
    except (ValueError,KeyError,TypeError,OverflowError,ZoneInfoNotFoundError,RuntimeError,AssertionError) as e:
        print(json.dumps({"error":str(e),"note":"No chart created. Correct the input or backend."}),file=sys.stderr);return 2
    return 0
if __name__=="__main__":raise SystemExit(main())
