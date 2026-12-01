from pathlib import Path
import json,re,zipfile,html
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
folder=root/"slides/13-economic-model"
backup=root/"qa/backups/before-page16-formulas.zip"
assert not backup.exists(),"Backup already exists; inspect before repeating."
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
    for name in ["slide.html","styles.css","animation.json","content.md","script.md"]:
        z.write(folder/name,(folder/name).relative_to(root).as_posix())
    for name in ["index.html","script.md","serverless-computing.pdf"]:
        z.write(root/name,name)
def mathml(body,cls,label):
    return f'<math xmlns="http://www.w3.org/1998/Math/MathML" display="block" class="{cls}" aria-label="{html.escape(label)}"><mrow>{body}</mrow></math>'
def sub(base,index,normal=False):
    b=f'<mi mathvariant="normal">{base}</mi>' if normal else f'<mi>{base}</mi>'
    return f'<msub>{b}<mtext>{index}</mtext></msub>'
def func(name,args):
    inner="<mo>,</mo>".join(f"<mi>{v}</mi>" for v in args)
    return f'<mi>{name}</mi><mo stretchy="false">(</mo>{inner}<mo stretchy="false">)</mo>'
specs=[
 ("FaaS","Function invocation","perexec",func("T",["m"])+"<mo>⋅</mo>"+func("C",["p","m"])+"<mo>+</mo>"+func("F",["p"]),"Cost_perexec = T(m) * C(p,m) + F(p)"),
 ("IaaS","VM capacity","IaaS",'<mo fence="true" stretchy="true" symmetric="true">⌈</mo><mfrac><mi>N</mi>'+sub("VM","rmax",True)+'</mfrac><mo fence="true" stretchy="true" symmetric="true">⌉</mo><mo>⋅</mo>'+sub("C","VM")+'<mo stretchy="false">(</mo><mi>p</mi><mo stretchy="false">)</mo>',"Cost_IaaS = ceil(N / VM_rmax) * C_VM(p)"),
 ("PaaS","Application instance","PaaS","<mi>I</mi><mo>⋅</mo><mi>T</mi><mo>⋅</mo><mi>C</mi>","Cost_PaaS = I * T * C")
]
rows=[]
for step,(model,unit,index,rhs,canonical) in enumerate(specs):
    fragment=f' fragment" data-fragment-index="{step-1}' if step else ''
    lhs=mathml(sub("Cost",index,True),"formula-lhs","Cost "+index)
    eq=mathml("<mo>=</mo>","formula-equals","equals")
    rhs=mathml(rhs,"formula-rhs",canonical.split(" = ")[1])
    arrow=f'<svg class="model-arrow" viewBox="0 0 64 108" aria-hidden="true"><defs><marker id="economic-arrow-{step}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="#64748b" stroke-width="1.5"/></marker></defs><path d="M10 54H54" class="economic-arrow-line diagram-edge" marker-end="url(#economic-arrow-{step})" data-flow="f-13-{step}"/></svg>'
    rows.append(f'''<div class="economic-row diagram-unit{fragment}" data-step="{step}" data-equation="{html.escape(canonical)}" role="group" aria-label="{html.escape(model+': '+canonical)}">
  <div class="model-tag diagram-shape"><span class="model-name">{model}</span><span class="model-unit">{unit}</span></div>
  {arrow}
  <div class="formula-panel diagram-shape">{lhs}{eq}{rhs}</div>
</div>''')
visual='<div class="economic-model" aria-label="Economic models with mathematical subscripts and a ceiling fraction">\n'+"\n".join(rows)+"\n</div>"
file=folder/"slide.html";text=file.read_text(encoding="utf-8")
text,n=re.subn(r'<figure class="topic-visual">[\s\S]*?</figure>','<figure class="topic-visual">\n'+visual+'\n</figure>',text,count=1)
assert n==1
file.write_text(text,encoding="utf-8")
css='''/* Native MathML keeps equations editable and available offline. */
#topic-13 .topic-visual{display:block}
#topic-13 .economic-model{width:100%;height:360px;display:grid;grid-template-rows:repeat(3,108px);gap:18px;font-family:"Segoe UI",Arial,sans-serif}
#topic-13 .economic-row{display:grid;grid-template-columns:220px 64px minmax(0,1fr);align-items:stretch;min-width:0}
#topic-13 .model-tag,#topic-13 .formula-panel{border:1.6px solid #94a3b8;border-radius:9px;min-width:0}
#topic-13 .model-tag{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px;background:#eef3ff}
#topic-13 .model-name{font:600 25px/32px "Segoe UI",Arial,sans-serif;color:#111827}
#topic-13 .model-unit{font:400 19px/26px "Segoe UI",Arial,sans-serif;color:#475569}
#topic-13 .formula-panel{display:grid;grid-template-columns:190px 48px minmax(0,1fr);align-items:baseline;align-content:center;padding:0 28px;background:#fff}
#topic-13 math{font-family:"Cambria Math","STIX Two Math",serif;font-size:36px;margin:0;color:#111827}
#topic-13 .formula-lhs{justify-self:end}
#topic-13 .formula-equals{justify-self:center}
#topic-13 .formula-rhs{justify-self:start}
#topic-13 .model-arrow{display:block;width:64px;height:108px;overflow:visible}
#topic-13 .economic-arrow-line{fill:none;stroke:#64748b;stroke-width:1.8}
#topic-13 .economic-row.is-active>.diagram-shape{border-color:#647fa5}
#topic-13 .diagram-shape.hold-kind-outline{animation-name:economic-formula-focus}
@keyframes economic-formula-focus{0%,100%{border-color:#94a3b8}45%{border-color:#1d4ed8}}
'''
(folder/"styles.css").write_text(css,encoding="utf-8")
content=(folder/"content.md").read_text(encoding="utf-8")
content=content.rstrip()+"\n\n## Công thức được định dạng trên slide\n\n- [Công thức MathML](assets/economic-formulas.html)\n"
(folder/"content.md").write_text(content,encoding="utf-8")
standalone='<!doctype html><html lang="en"><meta charset="utf-8"><title>Serverless Economic Model</title><style>*{box-sizing:border-box}body{margin:0;background:#f7f9fc}#topic-13{width:1152px}figure{margin:0}'+css+'</style><article id="topic-13"><figure class="topic-visual">'+visual+'</figure></article></html>'
(folder/"assets/economic-formulas.html").write_text(standalone,encoding="utf-8")
print("Formatted three equations with native fractions, ceiling brackets and subscripts.")
