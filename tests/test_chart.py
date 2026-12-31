import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date, datetime, time, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT=Path(__file__).resolve().parents[1]
S=ROOT/"skill"/"jyotishcore"/"scripts";sys.path.insert(0,str(S))
import chart
spec=importlib.util.spec_from_file_location("local_installer",ROOT/"install.py")
installer=importlib.util.module_from_spec(spec);spec.loader.exec_module(installer)
# Synthetic J2000 epoch at zero coordinates; not a real-person fixture.
FIXTURE={"date":"2000-01-01","time":"12:00","timezone":"UTC","latitude":0,"longitude":0,
         "as_of":"2027-01-01T00:00:00Z","luck_direction":"forward","uncertainty_minutes":5}
class MathTests(unittest.TestCase):
    def test_jd(self):
        self.assertEqual(chart.jd(datetime(2000,1,1,12,tzinfo=timezone.utc)),2451545.0)
    def test_sign_wrap(self):
        self.assertEqual(chart.sign(360),"Aries")
        self.assertEqual(chart.house(1,359),2)
    def test_naks(self):
        self.assertEqual(chart.nakshatra(0)["lord"],"Ketu")
        self.assertEqual(chart.nakshatra(359.999)["pada"],4)
        self.assertEqual(chart.nakshatra(30)["name"],"Krittika")
    def test_vargas(self):
        for x in [0,3.3334,29.999,30,59.999,60,89.999,150,210,359.999]:
            self.assertEqual(chart.varga(x,9),int((x*9%360)//30))
            for n in chart.VARGAS:self.assertIn(chart.varga(x,n),range(12))
        self.assertEqual(chart.varga(12,2),4);self.assertEqual(chart.varga(18,2),3)
        self.assertEqual(chart.varga(42,2),3);self.assertEqual(chart.varga(48,2),4)
        self.assertEqual(chart.varga(4.99,30),0);self.assertEqual(chart.varga(5,30),10)
        self.assertEqual(chart.varga(37,30),5);self.assertEqual(chart.varga(49,30),11)
        self.assertEqual(chart.varga(33,10),10)
    def test_panchanga(self):
        self.assertEqual(chart.panchanga(0,0)["karana"],"Kimstughna")
        self.assertEqual(chart.panchanga(0,6)["karana"],"Bava")
        self.assertEqual(chart.panchanga(0,342)["karana"],"Shakuni")
        self.assertEqual(chart.panchanga(355,1)["tithi"],1)
    def test_ashtaka_invariants(self):
        x={p:i*30+1 for i,p in enumerate(chart.CLASSICAL+["ASC"])}
        a=chart.ashtaka(x);self.assertEqual(a["total"],337)
        self.assertEqual([sum(v) for v in a["BAV"].values()],[48,49,39,54,56,52,39])
        self.assertTrue(all(0<=v<=8 for row in a["BAV"].values() for v in row))
    def test_ashtaka_rotation(self):
        x={p:i*30+1 for i,p in enumerate(chart.CLASSICAL+["ASC"])}
        a=chart.ashtaka(x)["SAV"];b=chart.ashtaka({p:(v+30)%360 for p,v in x.items()})["SAV"]
        self.assertEqual(b,a[-1:]+a[:-1])
    def test_jaimini_rashi(self):
        l={p:i*30+i for i,p in enumerate(chart.CLASSICAL+["ASC"])}
        j=chart.jaimini(l);self.assertEqual(j["karakas"]["AK"],"Saturn")
        self.assertNotIn("Taurus",j["rashi_drishti"]["Aries"])
        self.assertIn("Leo",j["rashi_drishti"]["Aries"])
    def test_dasha(self):
        b=datetime(2000,1,1,tzinfo=timezone.utc)
        x=chart.dashas(0,b,b)
        self.assertEqual(x["active_at_as_of"],{"MD":"Ketu","AD":"Ketu","PD":"Ketu"})
        self.assertAlmostEqual(x["birth_balance_years"],7)
        self.assertEqual(len(x["periods"]),9)
        for md in x["periods"]:
            self.assertEqual(len(md["antardashas"]),9)
            self.assertLess(abs((chart.utc_stamp(md["end"])-chart.utc_stamp(md["antardashas"][-1]["end"])).total_seconds()),2)
    def test_dst_gap_and_fold(self):
        tz=ZoneInfo("America/New_York")
        with self.assertRaises(ValueError):chart.resolve_local(date(2024,3,10),time(2,30),tz)
        with self.assertRaises(ValueError):chart.resolve_local(date(2024,11,3),time(1,30),tz)
        a=chart.resolve_local(date(2024,11,3),time(1,30),tz,0)
        b=chart.resolve_local(date(2024,11,3),time(1,30),tz,1)
        self.assertEqual((b.astimezone(timezone.utc)-a.astimezone(timezone.utc)).total_seconds(),3600)

class IntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d=chart.calculate(FIXTURE,"approx")
    def test_fixture_astronomy(self):
        # J2000 Sun near 280.4°, Moon near 223.3°; rough sanity checks, not precision certification.
        x=self.d["western"]["positions"]
        self.assertAlmostEqual(x["Sun"]["longitude_deg"],280.38,delta=.3)
        self.assertAlmostEqual(x["Moon"]["longitude_deg"],223.3,delta=.5)
        self.assertAlmostEqual((x["Rahu"]["longitude_deg"]-x["Ketu"]["longitude_deg"])%360,180,places=5)
        self.assertNotIn("Pluto",x)
        self.assertEqual(len(self.d["vedic"]["vargas"]),16)
        self.assertEqual(self.d["vedic"]["ashtakavarga"]["total"],337)
        self.assertIn("time_sensitivity_endpoints",self.d["vedic"])
    def test_bazi_fixture(self):
        p=self.d["bazi"]["pillars"]
        self.assertEqual([p[k]["stem"]+" "+p[k]["branch"] for k in ("year","month","day","hour")],["Ji Mao","Bing Zi","Wu Wu","Wu Wu"])
        self.assertTrue(0<=self.d["bazi"]["luck"]["approx_start_age_years"]<=12)
        self.assertEqual(len(self.d["bazi"]["luck"]["decades"]),8)
    def test_unknown_time(self):
        x=chart.calculate({"date":"2000-01-01","time":None,"timezone":"UTC"},"approx")
        self.assertFalse(x["time_known"]);self.assertNotIn("vedic",x)
        self.assertNotIn("hour",x["bazi_date_range"]["start_pillars"])
    def test_asof_required_for_current(self):
        x=chart.calculate({k:v for k,v in FIXTURE.items() if k!="as_of"},"approx")
        self.assertNotIn("vimshottari",x["vedic"])
    def test_modes(self):
        x=chart.calculate({"date":"2000-01-01","time":"12:00","timezone":"UTC","mode":"bazi"},"approx")
        self.assertNotIn("western",x);self.assertNotIn("vedic",x);self.assertNotIn("luck",x["bazi"])
    def test_solar_return(self):
        x=chart.calculate(dict(FIXTURE,return_year=2027,return_location={"latitude":0,"longitude":0}),"approx")
        for m in ["western","vedic"]:
            self.assertAlmostEqual(x[m]["positions"]["Sun"]["longitude_deg"],x[m]["solar_return"]["positions"]["Sun"]["longitude_deg"],places=4)
    def test_scan(self):
        x=chart.calculate(dict(FIXTURE,mode="western",scan={"start":"2026-12-20T00:00:00Z","end":"2027-01-10T00:00:00Z","bodies":["Sun"],"targets":["Sun"],"angles":[0]}),"approx")
        self.assertEqual(len(x["western"]["transit_contacts"]),1)
    def test_privacy_input(self):
        with self.assertRaises(ValueError):chart.calculate(dict(FIXTURE,name="fictional"),"approx")
    def test_coords(self):
        with self.assertRaises(ValueError):chart.calculate(dict(FIXTURE,latitude=91),"approx")
    def test_cli(self):
        a=subprocess.run([sys.executable,str(S/"chart.py"),"--backend","approx"],input=json.dumps(FIXTURE),text=True,capture_output=True)
        self.assertEqual(a.returncode,0,a.stderr);self.assertEqual(json.loads(a.stdout)["vedic"]["ashtakavarga"]["total"],337)
    def test_install(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)
            installer.install("all",p,True)
            self.assertFalse((p/".agents").exists())
            paths=installer.install("all",p)
            for d in paths:self.assertTrue((d/"SKILL.md").is_file())
            with self.assertRaises(FileExistsError):installer.install("all",p)
if __name__=="__main__":unittest.main()
