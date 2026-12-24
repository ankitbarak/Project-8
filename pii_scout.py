import re,sys
patterns={"email":r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b","token":r"\b(?:sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,})\b","phone":r"(?<!\w)(?:\+?\d[ .()-]?){8,15}(?!\w)"}
text=open(sys.argv[1],encoding="utf-8").read()
for kind,pattern in patterns.items():
 for m in re.finditer(pattern,text): print(kind,m.start(),m.group()[:2]+"…")