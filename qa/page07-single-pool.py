from pathlib import Path
import json,re,zipfile
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
d=root/"slides/05-isolation-autoscaling"
backup=root/"qa/backups/before-page07-single-pool.zip"
assert not backup.exists()
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
 for f in d.rglob("*"):
  if f.is_file():z.write(f,f.relative_to(root).as_posix())
 for n in ["index.html","script.md","serverless-computing.pdf","storyboard.md","qa/verify-animations.cjs"]:z.write(root/n,n)
visual='''<div class="autoscale-stage">
<span class="fragment scale-up-cue" data-fragment-index="0" aria-hidden="true"></span>
<span class="fragment scale-down-cue" data-fragment-index="1" aria-hidden="true"></span>
<div class="provider-pool" role="group" aria-label="Provider-managed compute: scale out and scale in">
<div class="pool-heading">Provider-managed compute</div>
<div class="pool-status"><span class="status-base">Nhu cầu thấp</span><span class="status-up">Tạo thêm</span><span class="status-down">Thu hồi</span></div>
<div class="sandbox-grid">
'''
for name in "ABCD":
 extra=" capacity-extra" if name in "CD" else ""
 visual+=f'<div class="sandbox diagram-unit sandbox-{name.lower()}{extra}" data-sandbox="{name}"><div class="sandbox-tile diagram-shape"><strong>Sandbox {name}</strong><span>isolated</span></div></div>\n'
visual+='</div></div></div>'
f=d/"slide.html";t=f.read_text(encoding="utf-8")
t,n=re.subn(r'<figure class="topic-visual">[\s\S]*?</figure>','<figure class="topic-visual">\n'+visual+'\n</figure>',t,count=1);assert n==1
t=t.replace('class="point-1 fragment" data-step="3" data-fragment-index="2"','class="point-1"')
f.write_text(t,encoding="utf-8")
css='''/* One capacity pool: low demand -> expand and create -> shrink and dim. */
#topic-05 .topic-visual{display:block}
#topic-05 .autoscale-stage{position:relative;width:100%;height:360px}
#topic-05 .scale-up-cue,#topic-05 .scale-down-cue{position:absolute;width:0;height:0;pointer-events:none}
#topic-05 .provider-pool{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:560px;height:160px;border:2px dashed #64748b;border-radius:14px;background:#fff;padding:48px 24px 20px;box-sizing:border-box;transition:width 850ms ease,height 850ms ease,padding 850ms ease}
#topic-05 .pool-heading{position:absolute;left:24px;top:15px;color:#475569;font:400 18px/24px "Segoe UI",Arial,sans-serif}
#topic-05 .pool-status{position:absolute;right:24px;top:15px;font:600 19px/24px "Segoe UI",Arial,sans-serif}
#topic-05 .status-base{color:#475569}
#topic-05 .status-up,#topic-05 .status-down{display:none}
#topic-05 .status-up{color:#1d4ed8}
#topic-05 .status-down{color:#9a5b00}
#topic-05 .sandbox-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;transition:gap 850ms ease}
#topic-05 .sandbox-tile{height:78px;border:1.8px solid #6481aa;border-radius:8px;background:#eef3ff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;opacity:1;transform:none;transition:height 850ms ease,opacity 750ms ease,transform 750ms ease}
#topic-05 .sandbox-tile strong{font:500 24px/30px "Segoe UI",Arial,sans-serif;color:#111827}
#topic-05 .sandbox-tile span{font:400 19px/25px "Segoe UI",Arial,sans-serif;color:#475569}
#topic-05 .capacity-extra .sandbox-tile{opacity:0;transform:scale(.88)}
#topic-05 .scale-up-cue.visible ~ .provider-pool{width:760px;height:300px;padding:48px 28px 24px}
#topic-05 .scale-up-cue.visible ~ .provider-pool .sandbox-grid{gap:24px}
#topic-05 .scale-up-cue.visible ~ .provider-pool .sandbox-tile{height:88px}
#topic-05 .scale-up-cue.visible ~ .provider-pool .capacity-extra .sandbox-tile{opacity:1;transform:none}
#topic-05 .scale-up-cue.visible ~ .provider-pool .status-base{display:none}
#topic-05 .scale-up-cue.visible ~ .provider-pool .status-up{display:inline}
#topic-05 .scale-down-cue.visible ~ .provider-pool{width:560px;height:264px;padding:48px 24px 20px}
#topic-05 .scale-down-cue.visible ~ .provider-pool .sandbox-grid{gap:16px}
#topic-05 .scale-down-cue.visible ~ .provider-pool .sandbox-tile{height:78px}
#topic-05 .scale-down-cue.visible ~ .provider-pool .capacity-extra .sandbox-tile{opacity:.4;transform:none}
#topic-05 .scale-down-cue.visible ~ .provider-pool .status-up{display:none}
#topic-05 .scale-down-cue.visible ~ .provider-pool .status-down{display:inline}
#topic-05 .hold-kind-outline,#topic-05 .hold-kind-frame{animation-name:pool-border-cue}
@keyframes pool-border-cue{0%,100%{border-color:#94a3b8}45%{border-color:#1d4ed8}}
@media(prefers-reduced-motion:reduce){#topic-05 .provider-pool,#topic-05 .sandbox-grid,#topic-05 .sandbox-tile{transition:none!important}}
@media print{#topic-05 .provider-pool{width:760px!important;height:300px!important}#topic-05 .capacity-extra .sandbox-tile{opacity:.4!important;transform:none!important}#topic-05 .provider-pool,#topic-05 .sandbox-grid,#topic-05 .sandbox-tile{transition:none!important}}
html.print-pdf #topic-05 .provider-pool{width:760px!important;height:300px!important}
html.print-pdf #topic-05 .sandbox-tile{height:88px!important;transition:none!important}
html.print-pdf #topic-05 .sandbox-grid{gap:24px!important}
html.print-pdf #topic-05 .capacity-extra .sandbox-tile{opacity:.4!important;transform:none!important}
html.print-pdf #topic-05 .status-base,html.print-pdf #topic-05 .status-up{display:none!important}
html.print-pdf #topic-05 .status-down{display:inline!important}
'''
(d/"styles.css").write_text(css,encoding="utf-8")
def idle(selector):return [dict(selector=selector,kind="outline",duration=6500,stagger=180,offset=0)]
plans=[
 dict(cue="Một pool ở giữa có A và B; giải thích isolation và việc provider quản lý môi trường.",paragraphs=[1,2],focus=".sandbox-a,.sandbox-b",idle=idle(".sandbox-a>.diagram-shape,.sandbox-b>.diagram-shape")),
 dict(cue="Bấm 1: khung nở ra, C/D hiện và trạng thái Tạo thêm.",paragraphs=[3],focus=".sandbox",idle=idle(".sandbox>.diagram-shape")),
 dict(cue="Bấm 2: khung thu gọn, C/D mờ đi và trạng thái Thu hồi.",paragraphs=[4],focus=".sandbox",idle=idle(".sandbox-a>.diagram-shape,.sandbox-b>.diagram-shape"))
]
(d/"animation.json").write_text(json.dumps(plans,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def section(s,h,b):
 s,n=re.subn(r"(^"+re.escape(h)+r"\s*\n)[\s\S]*?(?=^#{2,3} |\Z)",lambda m:m.group(1)+"\n"+b+"\n\n",s,count=1,flags=re.M);assert n==1;return s
for name,h in [("script.md","### Speaker Script"),("content.md","## Nội dung nói")]:
 f=d/name;s=f.read_text(encoding="utf-8")
 pars=re.split(r"\n\s*\n",s.split(h)[1].split("\n##")[0].strip());assert len(pars)==4
 pars[2]="Khi nhu cầu tăng, autoscaling cấp phát thêm execution environment. Trong cùng một pool ở giữa, khung nở ra, C và D xuất hiện bên cạnh A và B, còn nhãn Tạo thêm xác định bước cấp phát. Số sandbox, kích thước khung và thời gian chuyển động chỉ minh họa cơ chế; phản ứng scaling thực tế phụ thuộc vào platform, workload và cấu hình."
 pars[3]="Khi nhu cầu giảm, provider có thể thu hồi các môi trường không còn cần thiết. Khung thu gọn, nhãn đổi thành Thu hồi và C/D mờ đi nhưng vẫn giữ hình để người nghe theo dõi phần năng lực vừa được thu hồi. A/B tiếp tục được giữ. Provider cũng có thể giữ một phần môi trường trong warm pool để hỗ trợ reuse và giảm chi phí khởi tạo. Tiếp theo, ta sẽ xét số request cùng chia sẻ một sandbox."
 s=section(s,h,"\n\n".join(pars))
 if name=="script.md":
  s=section(s,"### Điều khiển diagram và figure","Khi vào slide — Một pool ở giữa có A/B. Đọc đoạn 1–2.\n\nBấm 1 — Khung nở ra, thêm C/D và nhãn Tạo thêm. Đọc đoạn 3.\n\nBấm 2 — Khung thu gọn, C/D mờ đi và nhãn Thu hồi. Đọc đoạn 4.")
  s=section(s,"### Chuyển động khi giữ slide","Một khung duy nhất chuyển giữa ba trạng thái. Viền sandbox tiếp tục được nhấn nhẹ khi giữ slide. Lùi nhịp khôi phục trạng thái trước. Reduced motion chuyển trạng thái ngay; PDF giữ trạng thái tổng hợp có C/D mờ. Chuyển động không mã hóa tốc độ scaling đo được.")
 f.write_text(s,encoding="utf-8")
# Standalone reference uses the expanded/dim state.
static=visual.replace('class="fragment scale-up-cue"','class="fragment scale-up-cue visible"').replace('class="fragment scale-down-cue"','class="fragment scale-down-cue visible"')
(d/"assets/autoscaling-pool.html").write_text('<!doctype html><meta charset="utf-8"><title>Autoscaling</title><style>body{margin:0;background:#f7f9fc}'+css+'</style><div id="topic-05" style="width:1152px">'+static+'</div>',encoding="utf-8")
f=root/"qa/verify-animations.cjs";s=f.read_text(encoding="utf-8")
s=s.replace("const stages=i===0||expected[i].divider?1:4;","const stages=i===0||expected[i].divider?1:order[i]==='05-isolation-autoscaling'?3:4;")
s=s.replace("[i,expected[i].divider?-1:2]","[i,expected[i].divider?-1:order[i]==='05-isolation-autoscaling'?1:2]")
f.write_text(s,encoding="utf-8")
print("One central pool with exactly two click transitions.")
