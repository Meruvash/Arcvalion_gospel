import re,subprocess,concurrent.futures as cf
s=open("lista.py").read(); g={}; exec(s[:s.index("C={")],g); A=g["A"]
W="Single character, the lawyer from the attached sheet: same face, beard, glasses, hair and suit exactly. "
U="Perfectly natural, proud but friendly. "
X={"p_fala":"Front view, waist-up, straight and symmetrical, one open hand raised at chest height explaining, other arm down, mouth slightly open. "+U,
"p_aponta":"Front view, waist-up, pointing his index finger straight at the camera in dramatic foreshortening, big hand in front, serious look, mouth closed. "+U,
"p_papel":"Three-quarter front view turned 45 degrees toward the right, waist-up, holding up one blank sheet of paper with one hand and tapping it with the other hand. The paper is completely blank. "+U,
"p_bracos":"Front view, waist-up, arms crossed, confident half smile, straight and symmetrical. "+U,
"p_calma":"Front view, waist-up, both open palms facing the camera at chest height, calming gesture, warm look, mouth slightly open. "+U,
"p_anda":"Full body, side profile walking toward the right with a long determined stride, jacket flapping slightly. "+U,
"p_tq_fala":"Three-quarter front view turned 45 degrees toward the right, chest-up close shot, talking with mouth open. "+U,
"p_close":"Extreme close-up of the face, strict front view, symmetrical, intense look straight at the camera, mouth closed; head and shoulders only."}
J=[("dr_"+a,W+t,["f_dr"]) for a,t in A.items()]+[("dr_"+a,W+t,["f_dr"]) for a,t in X.items()]
def f(j): return subprocess.run(["./genk.sh",j[0],j[1],*[f"img/{r}.png" for r in j[2]]],capture_output=True,text=True).stdout.strip()
with cf.ThreadPoolExecutor(5) as ex:
    for r in ex.map(f,J): print(r,flush=True)
