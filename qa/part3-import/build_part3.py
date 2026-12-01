from pathlib import Path
import json,re,html,math,hashlib
R=Path('.');DATA=json.loads((R/'qa/part3-import/source-scenes.json').read_text(encoding='utf-8'));REF={}
existing=json.loads((R/'slides/references.json').read_text(encoding='utf-8'))
REF['vision']=next(x for x in existing if x['title'].startswith('Cloud Programming Simplified'))
REF['critique']=next(x for x in existing if x['title'].startswith('Serverless Computing: One Step'))
for key,v in DATA['refs'].items():REF[key]={'title':v[3],'url':v[1],'year':{'rt':2025,'dir':2024,'llm':2024,'tor':2025,'alloy':2025,'cid':2025,'df':'ASPLOS ’23 Vol. 4','fus':2024,'ada':2026}[key]}
REF['dir']['url']='https://www.research-collection.ethz.ch/entities/publication/1b954a8c-a89d-4208-99fd-9a17d0d8b25b';REF['fus']['url']='https://arxiv.org/abs/2311.04875'
ESC=lambda x:html.escape(str(x),quote=True)
PREFIX=''
def txt(x,y,s,cls='',anchor='start'):return f'<text x="{x}" y="{y}" text-anchor="{anchor}" dominant-baseline="central" class="p3-text {cls}">{ESC(s)}</text>'
def lines(x,y,ss,cls='',anchor='middle',gap=32):
 if isinstance(ss,str):ss=ss.split('|')
 return ''.join(txt(x,y+(i-(len(ss)-1)/2)*gap,t,cls,anchor) for i,t in enumerate(ss))
def rect(x,y,w,h,cls='p3-frame',rx=9,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}" {extra}/>'
def node(x,y,w,h,label,kind='compute',small=False,extra=''):return '<g class="diagram-unit '+extra+'">'+rect(x,y,w,h,'p3-node '+kind)+lines(x+w/2,y+h/2,label,'p3-small' if small else '')+'</g>'
def edge(d,name='',kind='neutral',dash=False):
 data=f' data-flow="{PREFIX}-{name}"' if name else ''
 return f'<path d="{d}" class="p3-edge {kind}{" dashed" if dash else ""}" marker-end="url(#{PREFIX}-arrow-{kind})"{data}/>'
def stage(k,body,extra=''):
 frag=f' fragment" data-fragment-index="{k-1}' if k else ''
 if 'p3-node' not in body:body+=rect(2,2,1148,450,'p3-reading',extra='aria-hidden="true"')
 return f'<g class="p3-stage{frag}" data-step="{k}" {extra}>{body}</g>'
def metric(x,y,w,h,value,label,kind='provider'):
 if h<70:return '<g class="diagram-unit">'+rect(x,y,w,h,'p3-node '+kind)+txt(x+18,y+h/2,value,'p3-metric')+txt(x+320,y+h/2,label,'p3-small')+'</g>'
 return '<g class="diagram-unit">'+rect(x,y,w,h,'p3-node '+kind)+txt(x+18,y+(26 if h>=80 else 22),value,'p3-metric')+txt(x+18,y+h-(18 if h>=80 else 12),label,'p3-small')+'</g>'
def image(key,x,y,w,h):return rect(x-1,y-1,w+2,h+2,'p3-paper-frame')+f'<image href="{ESC(DATA["images"][key])}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet"/>'
def svg(body,desc):
 defs=''.join(f'<marker id="{PREFIX}-arrow-{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="{c}" stroke-width="1.5"/></marker>' for k,c in [('neutral','#64748b'),('compute','#2563eb'),('provider','#0f766e'),('state','#b26700'),('danger','#c62828')])
 return f'<svg id="{PREFIX}-diagram" xmlns="http://www.w3.org/2000/svg" width="1152" height="456" viewBox="0 0 1152 456" role="img" aria-labelledby="{PREFIX}-title {PREFIX}-desc"><title id="{PREFIX}-title">{ESC(desc)}</title><desc id="{PREFIX}-desc">Editable schematic based on the supplied Part 3 file. Only explicitly labeled experiment results encode measured quantities; layout and packet motion do not.</desc><defs>{defs}</defs>'+body+'</svg>'
def footer(keys):
 refs=''.join(f'<span class="reference-entry"><a href="{ESC(REF[k]["url"])}" target="_blank" rel="noopener">{ESC(REF[k]["title"])}</a> ({ESC(REF[k]["year"])})</span>' for k in dict.fromkeys(keys))
 return '<footer class="slide-footer reference-footer"><p class="slide-references">'+refs+'</p><span class="page-number">{{slide_number}} / {{slide_count}}</span></footer>'
SPECS=[
 ('17-part-03-overview','part-03','Future Directions & Open Research Problems',list(range(0,2)),['vision','critique'],[[0],[1]],'divider'),
 ('25-vision-and-research','topic-25','From Vision to Research',list(range(2,8)),['vision','critique'],[[2],[3,4],[6],[7]],'vision'),
 ('26-stateful-data-locality','topic-26','From Stateless Functions to Data Locality',list(range(8,11)),['critique','rt'],[[8],[9],[10]],'state'),
 ('27-rtsfaas-leasing','topic-27','RTSFaaS: Affinity-aware Leasing',list(range(11,16)),['rt'],[[11],[12],[13],[14,15]],'rts'),
 ('28-specialized-orchestration','topic-28','Specialized FaaS Orchestration',list(range(16,22)),['dir'],[[16,17],[18],[19],[20,21]],'runtime'),
 ('29-serverless-ai-lifecycle','topic-29','Serverless AI and Scale to Zero',list(range(22,26)),['llm','tor'],[[22],[23],[24],[25]],'ai'),
 ('30-serverlessllm-startup','topic-30','ServerlessLLM: Fast Model Startup',list(range(26,29)),['llm'],[[26],[27],[27],[28]],'llm'),
 ('31-torpor-gpu-sharing','topic-31','Torpor: Share GPUs Across Models',list(range(29,34)),['tor'],[[29],[30],[31],[32,33]],'torpor'),
 ('32-alloystack-isolation','topic-32','Rethinking Function Isolation',list(range(34,39)),['alloy'],[[34],[35],[36,37],[38]],'alloy'),
 ('33-research-levels','topic-33','Three Levels of Research',[39],['cid','df','fus'],[[39]],'levels'),
 ('34-cidre-scheduling','topic-34','CIDRE: Wait or Cold Start?',list(range(40,47)),['cid'],[[40],[41],[42,43],[44,45,46]],'cidre'),
 ('35-dataflower-orchestration','topic-35','DataFlower: Trigger on Data Readiness',list(range(47,50)),['df'],[[47],[48],[49]],'dataflower'),
 ('36-locality-load-balancing','topic-36','Data Locality vs. Load Balancing',list(range(50,54)),['rt','df'],[[50],[51],[52],[53]],'locality'),
 ('37-selective-function-fusion','topic-37','Function Fusion: Selective Grouping',list(range(54,59)),['fus'],[[54],[55,56],[57],[58]],'fusion'),
 ('38-adafuse-adaptation','topic-38','AdaFuse: Adapt to Workload Changes',list(range(59,62)),['ada','fus'],[[59],[60],[60],[61]],'ada'),
 ('39-intelligent-execution','topic-39','From Autoscaling to Intelligent Execution',list(range(62,64)),['vision','critique','df','ada'],[[62],[63]],'outlook')]
assert [i for s in SPECS for i in s[3]]==list(range(64))
OVERRIDES={13:'Cơ chế thứ hai là affinity-aware leasing. Hệ thống ưu tiên worker có mức độ liên quan cao với dữ liệu cần dùng; trên hình, worker 1 đang giữ cache A nên có thể tận dụng lợi thế đó. Nếu worker 2 và worker 3 cũng cần dữ liệu A, RDMA hỗ trợ truy cập bộ nhớ từ xa, còn giao thức lease quản lý quyền truy cập và phối hợp các thao tác đồng thời. Hai cơ chế có vai trò khác nhau: một bên giảm chi phí truyền và điều phối ở tầng dữ liệu, bên còn lại kiểm soát ai được truy cập hoặc cập nhật dữ liệu.',34:'Hướng tiếp theo liên quan đến cách tổ chức các function trong một workflow. Khi dữ liệu giữa F1, F2 và F3 liên tục phải đi qua S3, workflow phát sinh thêm các lượt ghi và đọc ở những ranh giới giữa các thành phần. Sơ đồ chỉ diễn giải đường đi dữ liệu, không bổ sung một phép đo mới.',35:'Một cách giảm các lượt truyền đó là gộp các thành phần xử lý vào cùng một đơn vị thực thi. Từ đây đặt ra câu hỏi: có thể giảm chi phí giao tiếp mà vẫn giữ được những lợi ích của mô hình serverless hay không?',37:'AlloyStack cho phép các function trong cùng workflow chia sẻ không gian địa chỉ, nhờ đó truyền tham chiếu thay cho những lượt sao chép không cần thiết. Hệ thống kết hợp cơ chế bảo vệ bộ nhớ; MPK bảo vệ ranh giới giữa user function và LibOS. Đây không phải khẳng định rằng mọi function được cách ly với nhau bằng những address space độc lập.',44:'Trong phép so sánh với FaaSCache trên Azure workload, cấu hình cache 100 GB được file nguồn dẫn từ Figure 12, CIDRE giảm tỷ lệ cold start tới 75,1%. Hai thanh chuẩn hóa FaaSCache thành 100 và CIDRE còn 24,9 phần trăm của mức nền đó. Đây là tỷ lệ so với baseline, không phải xác suất cold start tuyệt đối 24,9%.',61:'Theo phần abstract gốc được cung cấp trong file nguồn, AdaFuse giảm lượng tài nguyên cấp phát tới 49,4% so với các baseline trong đánh giá mà vẫn duy trì mức đáp ứng SLO. Kết quả được giữ đúng phạm vi abstract và benchmark; không biến thành tỷ lệ giảm tổng hóa đơn hay một bảo đảm cho mọi workload.'}
def narration(kind,bindings):
 ps=[' '.join(' '.join(OVERRIDES.get(i,DATA['viNotes'][i]).strip().split()) for i in ids) for ids in bindings]
 if kind=='llm':
  ps[1]='Cơ chế đầu tiên là nạp checkpoint đa tầng. ServerlessLLM giữ checkpoint ở các tầng lưu trữ và bộ nhớ gần GPU, dùng định dạng checkpoint tối ưu cho việc nạp và khai thác băng thông của nhiều tầng để đưa model từ SSD, qua CPU memory rồi lên GPU. Việc này giảm phụ thuộc vào tải checkpoint từ xa; các khối trên sơ đồ thể hiện tầng lưu trữ, không biểu diễn dung lượng hoặc thời gian đo được.'
  ps[2]='Cơ chế thứ hai là live migration của phiên suy luận. Theo lời nói mới nhất trong file nguồn, hệ thống chuyển thông tin token thay vì di chuyển toàn bộ trạng thái bộ nhớ lớn để đưa phiên suy luận sang máy khác. Mục tiêu là khai thác checkpoint đã có cục bộ và hạn chế gián đoạn cho người dùng.'
 if kind=='ada':
  ps[1]='AdaFuse điều chỉnh cách nhóm các function theo thay đổi của các invocation và đồng thời tối ưu cấu hình của instance. Hai cách nhóm F1, F2 và F3 trên hình chỉ minh họa khả năng thay đổi grouping, không phải một trace hoặc hai cấu hình thực nghiệm được đo trong paper.'
  ps[2]='Đổi grouping cũng có chi phí. Phần abstract được cung cấp mô tả cơ chế fluid migration để chuyển dần deployment và điều hướng workload trong quá trình thay đổi. Vì vậy, file nguồn đã xem việc chuyển giữa các cấu hình là một phần của bài toán, thay vì giả định thay đổi cấu hình là miễn phí.'
 if kind=='levels':ps=['Sau các hướng phát triển vừa rồi, ta chuyển sang những câu hỏi dưới góc nhìn của kỹ sư nghiên cứu. File nguồn chia bài toán thành ba cấp độ; đây là cách tổ chức của bài trình bày, không phải một taxonomy riêng được gán cho một paper.','Cấp độ thứ nhất là resource scheduling: khi nào tái sử dụng environment hiện có, khi nào chờ và khi nào cấp thêm tài nguyên. Cấp độ thứ hai là data orchestration: đưa function đến gần dữ liệu như thế nào mà vẫn tránh dồn tải và giữ quá nhiều dữ liệu trung gian.','Cấp độ thứ ba là function composition: function nào nên dùng chung runtime, function nào nên tách để scale độc lập, và cách tổ chức đó cần thay đổi thế nào khi workload thay đổi. Các slide tiếp theo lần lượt đi qua ba cấp độ này.']
 return ps
def draw(kind):
 if kind=='vision':
  b=stage(0,txt(0,18,'Two Berkeley perspectives · 2019','p3-label')+rect(1,54,550,292)+rect(601,54,550,292)+txt(25,84,'The vision','p3-label compute-ink')+txt(625,84,'The critique','p3-label state-ink'))
  b+=stage(1,node(25,132,250,54,'Serverful','compute')+node(25,242,250,54,'Serverless','provider')+edge('M275 159H300V269H283','abstraction','provider')+txt(150,214,'Higher abstraction','p3-small','middle')+image('vision',340,112,184,212))
  b+=stage(2,node(625,132,250,54,'Autoscaling potential','compute',True)+node(625,242,250,54,'Data / coordination limits','state',True)+edge('M750 186V234','limits','state')+image('critique',940,112,184,212))
  return b+stage(3,node(160,382,832,58,'How must serverless evolve to realize its potential?','provider'))
 if kind=='state':
  b=stage(0,txt(0,20,'Across invocations, state is kept outside the function','p3-label')+node(16,86,280,84,'Function','compute')+node(832,86,304,84,'External state','state')+edge('M296 112H824','remote-write','state')+edge('M832 148H304','remote-read','state')+txt(564,88,'Write / read over the network','p3-small','middle'))
  b+=stage(1,node(330,210,492,58,'Repeated transfers can become a bottleneck','danger',True))
  return b+stage(2,node(16,328,366,88,['Worker','Function + cached data'],'compute')+node(832,328,304,88,'Persistent state','state')+edge('M382 372H824','cache-miss','state')+txt(604,342,'Miss / lease change','p3-small','middle')+txt(16,444,'Direction: bring state access closer to execution','p3-small provider-ink'))
 if kind=='rts':
  b=stage(0,txt(0,18,'Transactional stateful workflows · USENIX ATC 2025','p3-label')+node(16,82,322,154,['Worker 1','Function + cache A'],'compute')+node(416,82,322,154,['Worker 2','Request A'],'muted')+node(816,82,320,154,['Worker 3','Request A'],'muted'))
  b+=stage(1,edge('M338 132H408','rdma-a','compute')+edge('M177 82V56H976V74','rdma-b','compute')+txt(576,265,'One-sided RDMA: direct remote-memory access','p3-small','middle'))
  b+=stage(2,node(416,300,322,54,'Affinity-aware leasing','provider',True)+edge('M576 300V282H176V244','affinity','provider')+txt(16,324,'Prefer data affinity; coordinate access rights','p3-small'))
  return b+stage(3,metric(16,382,350,70,'Up to 5×','throughput vs. Boki')+metric(416,382,350,70,'Up to 20×','throughput vs. Beldi')+image('rt',830,280,300,160))
 if kind=='runtime':
  b=stage(0,txt(0,18,'Short-lived functions expose orchestration overhead','p3-label')+node(16,62,520,64,'General-purpose container orchestration','muted')+node(50,162,452,54,'Multiple control-plane layers','muted')+edge('M276 126V154','legacy','neutral')+txt(40,250,'Frequent starts and exits','p3-small'))
  for i in range(5):b+=stage(0,rect(40+i*86,280,65,30,'p3-node compute')+txt(72+i*86,295,chr(65+i),'p3-small','middle'))
  b+=stage(1,node(16,360,520,74,['Orchestration latency','Cold-start bursts'],'danger'))
  b+=stage(2,node(616,62,310,96,['Dirigent','FaaS-specific control plane'],'provider',True)+image('dir',956,48,176,166)+edge('M771 158V222','provision','provider')+node(616,230,230,70,'Data plane','provider')+node(906,230,230,70,'Sandboxes','compute')+edge('M846 265H898','dispatch','provider'))
  return b+stage(3,metric(616,352,250,86,'2,500 /s','sandbox startups')+metric(886,352,250,86,'1,250×','vs. Knative startup rate'))
 if kind=='ai':
  b=stage(0,txt(0,18,'AI changes the resource and startup requirements','p3-label')+node(16,72,280,64,'CPU workloads','muted')+node(832,72,304,64,'GPU / accelerators','provider')+edge('M296 104H824','heterogeneous','provider')+node(16,190,280,88,['Model weights','Tens of GB'],'state')+node(832,190,304,88,['GPU memory','Inference model'],'compute',False,'ai-gpu'))
  b+=stage(1,edge('M296 234H824','load-weights','compute')+txt(564,208,'Load before inference','p3-small','middle'))
  b+=stage(2,node(832,314,304,58,'Idle: release the GPU','state',True))
  return b+stage(3,edge('M156 278V408H984V286','reload-weights','compute')+node(350,372,450,66,['Next request: reload model weights','Recurring cold-start overhead'],'danger',True))
 if kind=='llm':
  b=stage(0,txt(0,18,'Near-GPU checkpoints reduce remote loading','p3-label')+node(16,82,320,60,'GPU memory','compute')+node(16,178,320,60,'CPU memory','state')+node(16,274,320,60,'Local SSD','muted')+node(450,82,310,112,['GPU server A','Local checkpoint'],'compute')+node(810,82,310,112,['GPU server B','Remote checkpoint'],'muted'))
  b+=stage(1,edge('M176 274V246','ssd-cpu','compute')+edge('M176 178V150','cpu-gpu','compute')+node(16,370,320,68,['Loading-optimized format','Parallel multi-tier reads'],'provider',True))
  b+=stage(2,edge('M760 140H802','migrate-tokens','provider')+node(530,230,510,58,'Token-based live migration','provider'))
  return b+stage(3,node(450,340,670,98,['Startup-time-aware scheduling','Prefer the server that can start sooner'],'provider'))
 if kind=='torpor':
  b=stage(0,txt(0,18,'Late binding: keep models in host memory until needed','p3-label')+rect(16,62,600,260)+txt(36,90,'CPU / main memory','p3-label')+node(40,128,250,116,'Model A','state')+node(330,128,250,116,'Model B','state')+node(832,128,304,116,['Shared GPU','A or B on demand'],'compute'))
  b+=stage(1,edge('M165 128V110H984V120','swap-a','compute')+txt(816,84,'Request A: load model A','p3-small'))
  b+=stage(2,edge('M456 244V284H984V252','swap-b','compute')+txt(16,344,'Request B: swap models; reuse the GPU','p3-small'))
  return b+stage(3,metric(16,370,600,82,'−70%','User GPU provisioning cost · pilot deployment')+image('tor',832,310,300,136))
 if kind=='alloy':
  b=stage(0,txt(0,18,'Repeated storage transfers between workflow components','p3-label'));xs=[16,256,496,736,976]
  for i,x in enumerate(xs):
   b+=stage(0,node(x,76,160,58,['F1','S3','F2','S3','F3'][i],'state' if i%2 else 'compute'))
   if i<4:b+=stage(0,edge(f'M{x+160} 105H{xs[i+1]-8}',f'old-{i}','state'))
  b+=stage(1,rect(16,214,1120,164,'p3-node p3-dashed provider')+txt(40,240,'Grouped execution','p3-label'))
  for i,x in enumerate([84,450,816]):
   b+=stage(1,node(x,278,240,56,'F'+str(i+1),'compute'))
   if i<2:b+=stage(1,edge(f'M{x+240} 306H{[450,816][i]-8}',f'ref-{i}','provider'))
  b+=stage(2,txt(576,358,'Shared address space · MPK protects the LibOS from user functions','p3-small provider-ink','middle'))
  return b+stage(3,metric(16,394,1120,60,'Up to 78.3×','Speedup in tested intermediate-data-intensive workflows'))
 if kind=='levels':
  b=''
  for i,(name,question,kind_) in enumerate([('Resource scheduling','When to wait, reuse, or allocate?','compute'),('Data orchestration','Where to place computation and data?','state'),('Function composition','Which functions should share a runtime?','provider')]):b+=stage(0,node(16,30+i*138,1120,110,[name,question],kind_))
  return b
 if kind=='cidre':
  b=stage(0,txt(0,18,'A new request arrives while all warm containers are busy','p3-label')+node(16,134,170,74,'Request','compute')+edge('M186 171H292','arrive','neutral'))
  for i,x in enumerate([300,590,880]):b+=stage(0,node(x,78,250,106,[f'Warm {i+1}','Busy'],'warm'))
  b+=stage(1,node(650,242,300,70,['Option A: create a container','Pay a cold start'],'compute',True)+edge('M100 208V328H800V320','new-cold','compute'))
  b+=stage(2,node(300,242,270,70,['Option B: wait briefly','Reuse a warm container'],'warm',True)+edge('M426 184V234','wait-warm','danger'))
  return b+stage(3,txt(16,350,'Cold-start ratio · FaaSCache = 100','p3-small')+rect(190,374,360,16,'p3-bar-base')+txt(16,382,'FaaSCache','p3-small')+rect(190,408,89.64,16,'p3-bar-fill',extra='data-baseline="100" data-value="24.9"')+txt(16,416,'CIDRE','p3-small')+txt(566,416,'24.9','p3-small')+txt(16,446,'Azure workload · 100 GB cache · Fig. 12','p3-tiny')+node(640,356,496,86,['Up to 75.1% lower cold-start ratio','Balance waiting, cold starts, and resources'],'provider',True))
 if kind=='dataflower':
  b=stage(0,txt(0,18,'Control-flow: start after the predecessor completes','p3-label')+txt(16,103,'Function 1','p3-small')+txt(16,155,'Function 2','p3-small')+rect(220,86,400,34,'p3-node compute')+rect(620,138,340,34,'p3-node muted')+edge('M620 120V130','control-ready','compute'))
  b+=stage(1,txt(0,222,'Data-flow: start when required input is ready','p3-label')+txt(16,281,'Function 1','p3-small')+txt(16,333,'Function 2','p3-small')+rect(220,264,400,34,'p3-node compute')+rect(430,316,340,34,'p3-node provider')+edge('M430 298V308','data-ready','provider')+txt(824,282,'Earlier overlap','p3-small provider-ink'))
  return b+stage(2,metric(16,382,530,70,'Up to −35.4%','P99 latency vs. evaluated serverless designs')+metric(606,382,530,70,'Up to 3.8×','Peak throughput in the evaluation'))
 if kind=='locality':
  b=stage(0,txt(0,18,'Locality can concentrate requests on one worker','p3-label'))
  for i,x in enumerate([16,416,816]):b+=stage(0,'<g class="diagram-unit">'+rect(x,70,322,240,'p3-node '+('compute' if i==0 else 'muted'))+txt(x+161,100,f'Worker {i+1}','','middle')+txt(x+161,136,'Cache A' if i==0 else 'Available capacity','p3-small','middle')+'</g>')
  poses=[(36,204),(124,204),(36,258),(124,258),(212,204),(212,258)];jobs=[node(x,y,72,40,'F'+str(i+1),'provider',True,'locality-f'+str(i+1)) for i,(x,y) in enumerate(poses)]
  b+=stage(0,''.join(jobs[:2]));b+=stage(1,''.join(jobs[2:])+txt(176,334,'Hotspot','p3-label danger-ink p3-hotspot','middle'))
  b+=stage(2,edge('M338 164H408','data-balance-a','state')+edge('M177 70V50H977V62','data-balance-b','state')+node(300,346,552,44,'Distribution may require transfers or more storage','state',True),extra='class="p3-distribute"')
  return b+stage(3,node(16,408,330,44,'Data locality','compute',True)+node(410,408,330,44,'Load balancing','state',True)+node(806,408,330,44,'Intermediate memory','provider',True))
 if kind=='fusion':
  b=stage(0,txt(0,18,'Choose grouping with communication, scaling, and latency in mind','p3-label')+txt(16,101,'Separate','p3-small'))
  for i,x in enumerate([220,568,916]):
   b+=stage(0,node(x,76,220,50,'F'+str(i+1),'compute'))
   if i<2:b+=stage(0,edge(f'M{x+220} 101H{[568,916][i]-8}',f'split-{i}','compute'))
  b+=stage(1,txt(16,219,'Fully fused','p3-small')+rect(204,174,948,86,'p3-node p3-dashed provider'))
  for i,x in enumerate([220,568,916]):b+=stage(1,node(x,194,220,50,'F'+str(i+1),'provider'))
  b+=stage(2,node(16,402,1120,50,'TREE-COLD: fully fused −17% cost, but 13× latency vs. optimized','state',True));b+=stage(3,txt(16,337,'Selective fusion','p3-small')+rect(204,292,600,86,'p3-node p3-dashed provider'))
  for i,x in enumerate([220,568,916]):b+=stage(3,node(x,312,220,50,'F'+str(i+1),'provider' if i<2 else 'compute'))
  return b
 if kind=='ada':
  b=stage(0,txt(0,18,'Jointly optimize function fusion and instance configuration','p3-label'))
  for i,x in enumerate([24,430,836]):
   b+=stage(0,node(x,90,292,62,'F'+str(i+1),'compute'))
   if i<2:b+=stage(0,edge(f'M{x+292} 121H{[430,836][i]-8}',f'ada-edge-{i}','compute'))
  b+=stage(1,rect(8,64,750,116,'p3-node p3-dashed provider ada-group-a')+txt(380,210,'Grouping follows changing invocations','p3-small','middle'))
  b+=stage(2,rect(414,64,738,116,'p3-node p3-dashed provider')+node(330,240,806,50,'Incremental migration and workload redirection','provider',True))
  return b+stage(3,image('ada',16,286,280,160)+metric(340,326,400,96,'Up to −49.4%','Allocated resources vs. baselines')+metric(780,326,356,96,'SLOs maintained','In the reported evaluation')+txt(340,447,'Abstract-reported benchmark results','p3-tiny'))
 if kind=='outlook':
  b=stage(0,txt(0,18,'VMs, containers, and functions can coexist','p3-label'))
  for name,x in [('VM',16),('Container',416),('Serverless',816)]:b+=stage(0,node(x,72,320,86,name,'compute'))
  b+=stage(1,node(416,218,320,56,'Workload-aware decisions','provider',True)+edge('M576 158V210','outlook-main','provider'))
  for i,(h,s) in enumerate([('When?','Allocate / reuse resources'),('Where?','Place computation near data'),('How?','Organize function execution')]):
   x=[16,416,816][i];b+=stage(1,node(x,346,320,94,[h,s],'provider',True)+edge(f'M576 274V304H{x+160}V338',f'outlook-{i}','provider'))
  return b
 raise ValueError(kind)
COMMON='''
.part3-content .topic-body{display:block;height:456px}.part3-content .topic-visual{height:456px}
.reveal .slides section.part3-content,.part3-content .slide-inner{background:#fff}
.part3-content svg .p3-text{fill:#111827;font:400 22px "Segoe UI",Arial,sans-serif}
.part3-content svg .p3-label{font-size:24px;font-weight:600}.part3-content svg .p3-small{font-size:18px}.part3-content svg .p3-tiny{font-size:16px;fill:#64748b}.part3-content svg .p3-metric{font-size:32px;font-weight:600}
.part3-content svg .compute-ink{fill:#1d4ed8}.part3-content svg .provider-ink{fill:#0f766e}.part3-content svg .state-ink{fill:#9a5b00}.part3-content svg .danger-ink{fill:#b91c1c}
.part3-content .p3-node{fill:#fff;stroke:#94a3b8;stroke-width:1.5}.part3-content .p3-node.compute{fill:#eff6ff;stroke:#2563eb}.part3-content .p3-node.provider{fill:#edf6f3;stroke:#0f766e}.part3-content .p3-node.state{fill:#fff8ed;stroke:#b26700}.part3-content .p3-node.muted{fill:#f8fafc;stroke:#94a3b8}.part3-content .p3-node.warm,.part3-content .p3-node.danger{fill:#fff5f5;stroke:#c62828}.part3-content .p3-dashed{fill:none!important;stroke-dasharray:7 5}
.part3-content .p3-frame,.part3-content .p3-paper-frame{fill:#fff;stroke:#cbd5e1;stroke-width:1.2}.part3-content .p3-reading{fill:none;stroke:#2563eb;stroke-width:1.2;stroke-opacity:0}
.part3-content .p3-edge{fill:none;stroke:#64748b;stroke-width:1.8;stroke-linejoin:round}.part3-content .p3-edge.compute{stroke:#2563eb}.part3-content .p3-edge.provider{stroke:#0f766e}.part3-content .p3-edge.state{stroke:#b26700}.part3-content .p3-edge.danger{stroke:#c62828}.part3-content .p3-edge.dashed{stroke-dasharray:6 5}
.part3-content .p3-bar-base{fill:#94a3b8}.part3-content .p3-bar-fill{fill:#0f766e}.part3-content .motion-packet{fill:#2563eb}
#topic-36 .locality-f3,#topic-36 .locality-f4,#topic-36 .locality-f5,#topic-36 .locality-f6{transition:transform 700ms ease}
#topic-36:has(.p3-distribute.visible) .locality-f3,#topic-36:has(.p3-distribute.visible) .locality-f4{transform:translate(400px,-54px)}
#topic-36:has(.p3-distribute.visible) .locality-f5{transform:translate(624px,0)}
#topic-36:has(.p3-distribute.visible) .locality-f6{transform:translate(712px,-54px)}
#topic-36:has(.p3-distribute.visible) .p3-hotspot{visibility:hidden}
#topic-38:has(.fragment[data-fragment-index="1"].visible) .ada-group-a{opacity:0}
@media(prefers-reduced-motion:reduce){.part3-content *{transition:none!important}}
@media print{#topic-36 .locality-f3,#topic-36 .locality-f4{transform:translate(400px,-54px)}#topic-36 .locality-f5{transform:translate(624px,0)}#topic-36 .locality-f6{transform:translate(712px,-54px)}#topic-36 .p3-hotspot{visibility:hidden}#topic-38 .ada-group-a{opacity:0}}
html.print-pdf #topic-36 .locality-f3,html.print-pdf #topic-36 .locality-f4{transform:translate(400px,-54px)}html.print-pdf #topic-36 .locality-f5{transform:translate(624px,0)}html.print-pdf #topic-36 .locality-f6{transform:translate(712px,-54px)}html.print-pdf #topic-36 .p3-hotspot{visibility:hidden}html.print-pdf #topic-38 .ada-group-a{opacity:0}
'''
(R/'slides/part3-theme.css').write_text(COMMON,encoding='utf-8')
OPENER_CSS=(R/'slides/20-part-03-overview/styles.css').read_text(encoding='utf-8')
newmap=[];story=[];figures=[]
for folder,ident,title,indices,keys,bindings,kind in SPECS:
 PREFIX=ident;d=R/'slides'/folder;d.mkdir(exist_ok=True);(d/'assets').mkdir(exist_ok=True)
 paragraphs=narration(kind,bindings);divider=kind=='divider'
 if divider:
  diagram='''<svg xmlns="http://www.w3.org/2000/svg" width="432" height="360" viewBox="0 0 432 360" role="img" aria-label="Future directions lead to intelligent execution"><defs><marker id="part3-intro-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="#0f766e" stroke-width="1.5"/></marker></defs><g class="diagram-unit compute"><rect x="16" y="22" width="400" height="66" rx="10" class="diagram-shape"/><text x="216" y="55" text-anchor="middle" dominant-baseline="central">State · Runtime · AI · Isolation</text></g><path d="M216 88V150" class="part-edge" data-flow="part3-intro-a" marker-end="url(#part3-intro-arrow)"/><g class="diagram-unit accent"><rect x="16" y="150" width="400" height="66" rx="10" class="diagram-shape"/><text x="216" y="183" text-anchor="middle" dominant-baseline="central">Scheduling · Data · Fusion</text></g><path d="M216 216V278" class="part-edge" data-flow="part3-intro-b" marker-end="url(#part3-intro-arrow)"/><g class="diagram-unit handler"><rect x="16" y="278" width="400" height="66" rx="10" class="diagram-shape"/><text x="216" y="311" text-anchor="middle" dominant-baseline="central">Intelligent execution</text></g></svg>'''
  markup=f'<section class="deck-slide part-divider" id="part-03" data-section-divider="true" data-part="3" data-duration="20" aria-labelledby="title-part-03"><div class="slide-inner"><div class="part-body"><header class="part-title-block"><p class="part-label">PART 03</p><h1 id="title-part-03">Future Directions &amp;<br><span>Open Research Problems</span></h1><p class="part-subtitle" lang="en">From architectural limits to workload-aware execution.</p></header><figure class="part-visual">{diagram}</figure></div>'+footer(keys)+'</div>{{speaker_notes}}</section>'
  css=OPENER_CSS;cues=[{'cue':'Nối giới hạn và trade-off sang tương lai serverless và các câu hỏi nghiên cứu.','paragraphs':[1,2],'focus':'.diagram-unit','idle':[{'selector':'.diagram-shape','kind':'outline','duration':6500,'stagger':180}],'flows':[['part3-intro-a'],['part3-intro-b']]}]
 else:
  body=draw(kind);body=body.replace('class="p3-stage fragment" data-fragment-index="1" data-step="2" class="p3-distribute"','class="p3-stage fragment p3-distribute" data-fragment-index="1" data-step="2"');diagram=svg(body,title)
  duration=max(45,round(sum(len(p.split()) for p in paragraphs)/2.6))
  markup=f'<section class="deck-slide topic-slide part3-content" id="{ident}" data-animation-version="2" data-visual-kind="chart" data-duration="{duration}" aria-labelledby="title-{ident}"><div class="slide-inner"><header><h1 id="title-{ident}">{ESC(title)}</h1><p class="lede">PART 03. Future Directions &amp; Open Research Problems</p></header><div class="topic-body"><figure class="topic-visual">{diagram}</figure></div>'+footer(keys)+'</div>{{speaker_notes}}</section>'
  css='/* Shared native Part 3 diagram styles: slides/part3-theme.css. */\n';cues=[]
  for k in range(len(bindings)):
   selector=f'.p3-stage[data-step="{k}"]'
   cues.append({'cue':DATA['slides'][bindings[k][0]]['title']+' — đọc và giải thích cơ chế trên hình.','paragraphs':list(range(1,len(paragraphs)+1)) if kind=='levels' else [k+1],'focus':selector,'idle':[{'selector':selector+' .p3-node,'+selector+' .p3-reading','kind':'outline','duration':6500,'stagger':180}]})
   match=re.search(r'<g class="p3-stage(?: fragment)?"(?: data-fragment-index="\d+")? data-step="'+str(k)+r'"[\s\S]*?(?=<g class="p3-stage|$)',body)
   if match:
    active=re.findall(r'data-flow="([^"]+)"',match[0])
    if active:cues[-1]['flows']=[active]
  if kind=='levels':cues[0]['paragraphs']=[1,2,3]
 meaning={'divider': 'Nối các giới hạn và đánh đổi ở Part 2 với hai câu hỏi: serverless có thể phát triển theo những hướng nào, và kỹ sư cần giải quyết những bài toán nghiên cứu nào. Bốn hướng phát triển dẫn đến ba cấp độ quyết định của intelligent execution.', 'vision': 'Đặt tầm nhìn đơn giản hóa cloud programming cạnh những giới hạn mà hai bài Berkeley năm 2019 phân tích. Phép so sánh mức trừu tượng giúp giải thích tiềm năng; phần critique xác định những việc còn phải giải quyết để tiềm năng đó thành hiện thực.', 'state': 'Phân biệt function không giữ state bền vững với nhu cầu dữ liệu của toàn bộ ứng dụng. Khi workflow liên tục dùng lại dữ liệu, vấn đề chuyển từ chỉ cấp compute sang tổ chức đường truy cập state và hạn chế truyền dữ liệu qua mạng.', 'rts': 'Giải thích vì sao cache gần worker cần đi cùng cơ chế điều phối quyền truy cập. RDMA giảm chi phí của đường dữ liệu, còn affinity-aware leasing kết hợp quan hệ function–data với quản lý truy cập đồng thời trong transactional stateful workflows.', 'runtime': 'Chỉ ra nút thắt có thể nằm ở hệ thống điều phối phía dưới function code. Vòng đời FaaS ngắn và churn cao làm các lớp điều phối tổng quát trở nên đắt; Dirigent minh họa hướng thiết kế control plane riêng cho đặc tính đó.', 'ai': 'Đặt lợi ích giải phóng GPU khi idle cạnh chi phí nạp lại trọng số cho request tiếp theo. Các trạng thái cùng một model và GPU làm rõ vì sao cold start của AI không chỉ là khởi tạo một runtime nhỏ.', 'llm': 'Nối ba cơ chế của ServerlessLLM: nạp checkpoint hiệu quả từ các tầng gần GPU, di chuyển phiên suy luận và lập lịch dựa trên thời gian khởi tạo. Mục tiêu là tận dụng vị trí dữ liệu model khi tổ chức thực thi.', 'torpor': 'Giải thích cách chia sẻ GPU giữa nhiều model bằng late binding và model swapping. Model ở host memory, GPU chỉ giữ model cần cho request; kết quả pilot được dùng để minh họa ý nghĩa chi phí trong điều kiện được báo cáo.', 'alloy': 'Tách ranh giới logic giữa các function khỏi yêu cầu phải dùng những address space riêng biệt. AlloyStack kết hợp reference passing trong shared address space với MPK để giảm overhead dữ liệu, giữ đúng phạm vi ranh giới bảo vệ giữa user functions và LibOS.', 'levels': 'Chuyển từ các ví dụ hệ thống sang cách đặt câu hỏi nghiên cứu. Ba cấp độ resource scheduling, data orchestration và function composition là cách tổ chức mạch trình bày, giúp người nghe xác định nơi can thiệp và mục tiêu cần đánh giá.', 'cidre': 'So sánh việc khởi tạo container mới với chờ một warm container đang bận. Hướng chờ chỉ có lợi nếu dự đoán đủ tốt; kết quả CIDRE được đặt cạnh yêu cầu cân bằng waiting time, cold start và tài nguyên giữ lại.', 'dataflower': 'Làm rõ khác biệt giữa phụ thuộc vào việc predecessor hoàn thành và phụ thuộc vào dữ liệu đầu vào đã sẵn sàng. Hai timeline là sơ đồ khái niệm; các mức cải thiện P99 latency và throughput là kết quả benchmark được dẫn riêng.', 'locality': 'Cho thấy tối ưu data locality đơn lẻ có thể làm các request dồn vào một worker. Khi phân phối lại tải, hệ thống phải trả lời thêm câu hỏi về truyền dữ liệu và memory dành cho intermediate state; đây là bài toán cân bằng nhiều mục tiêu.', 'fusion': 'So sánh tách riêng, gộp toàn bộ và gộp có chọn lọc trong cùng workflow. Trường hợp TREE-COLD của FUSIONIZE++ cho thấy giảm chi phí giao tiếp chưa bảo đảm latency tốt; việc chọn grouping cần xét cả cách scale và cấu hình thực thi.', 'ada': 'Nối function fusion với workload thay đổi theo thời gian. AdaFuse đồng thời xét fusion, cấu hình instance và quá trình chuyển deployment; kết quả 49,4% được trình bày đúng phạm vi abstract gốc và không đổi thành tỷ lệ giảm hóa đơn.', 'outlook': 'Đặt VM, container và serverless vào quan hệ cùng tồn tại theo nhu cầu workload. Hướng kết thúc là phối hợp các quyết định khi nào cấp tài nguyên, đặt computation ở đâu và tổ chức function như thế nào, thay vì chỉ tăng hoặc giảm số instance.'}[kind]
 control='\n\n'.join(('Khi vào slide' if i==0 else f'Bấm {i}')+' — '+c['cue']+' Đọc đoạn '+', '.join(map(str,c['paragraphs']))+'.' for i,c in enumerate(cues))
 refs='\n\n'.join('['+REF[k]['title']+']('+REF[k]['url']+').' for k in dict.fromkeys(keys))
 scope='Nguồn nội dung: Serverless_Presentation_part3.html, các trạng thái '+', '.join(str(i+1) for i in indices)+'. Số trang trong bộ hiện tại tính theo slide, không theo trạng thái. Sơ đồ cơ chế là diễn giải từ file nguồn; chuyển động không mô phỏng số đo thời gian hoặc thông lượng.'
 if kind=='ada':scope+=' Kết quả 49,4% được dẫn từ abstract gốc có trong hình do người dùng cung cấp; không suy rộng thành tỷ lệ tổng hóa đơn. Toàn văn paper không được dùng để bổ sung các chi tiết không có trong file nguồn.'
 if kind=='fusion':scope+=' Kết quả −17% cost và 13× latency thuộc TREE-COLD, setup_local so với setup_opt trong bản tác giả của FUSIONIZE++; sơ đồ selective fusion chỉ minh họa một lựa chọn grouping, không khẳng định đó là cấu hình tối ưu đã đo.'
 if kind=='locality':scope+=' Số worker và F1–F6 mang tính minh họa, không phải mẫu thực nghiệm.'
 if kind=='dataflower':scope+=' Các timeline chỉ minh họa quan hệ phụ thuộc và khả năng chồng lấp xử lý; độ dài thanh không biểu diễn latency thực đo. Hai kết quả cải thiện thuộc các benchmark và baseline của DataFlower.'
 if kind=='alloy':scope+=' Phần lời nói mới nhất của file nguồn dùng đường F1/S3 như ví dụ tổng quát; không dựa vào một case study Prime Video chưa có ở Part 1–2 của bộ hiện tại.'
 notes='# '+title+'\n\n**Phần:** 3. **Trạng thái nguồn:** '+', '.join(str(i+1) for i in indices)+'.\n\n### Ý nghĩa và mạch lập luận\n\n'+meaning+'\n\n### Nội dung trên slide\n\n'+'\n'.join('- '+DATA['slides'][i]['title'] for i in indices if i!=5)+'\n\n### Speaker Script\n\n'+'\n\n'.join(paragraphs)+'\n\n### Điều khiển diagram và figure\n\n'+control+'\n\n### Chuyển động khi giữ slide\n\nViền của các phần đang giải thích được nhấn nhẹ khi giữ slide. Dấu di chuyển chỉ thể hiện chiều dữ liệu hoặc quan hệ điều phối; số liệu thực nghiệm giữ nguyên. Reduced motion và PDF bỏ chuyển động.\n\n### Nguồn và phạm vi\n\n'+refs+'\n\n'+scope+'\n'
 for name,content in [('slide.html',markup+'\n'),('styles.css',css),('script.md',notes),('content.md',notes.replace('### Speaker Script','### Nội dung nói')),('animation.json',json.dumps(cues,ensure_ascii=False,indent=2)+'\n')]: (d/name).write_text(content,encoding='utf-8')
 export_css=COMMON.replace('.part3-content svg ','svg ').replace('.part3-content ','svg ')+css
 if divider:export_css+='svg text{fill:#111827;font:400 22px Segoe UI,Arial,sans-serif}'
 standalone=diagram.replace('<defs>','<style>'+export_css+'</style><defs>',1)
 if divider:standalone=standalone.replace('<svg ','<svg id="part-03" ',1)
 standalone=re.sub(r' data-fragment-index="\d+"','',standalone)
 standalone=re.sub(r'(class="[^"]*)\bfragment\b',r'\1',standalone)
 standalone=standalone.replace('href="assets/part3-papers/','href="../../../assets/part3-papers/')
 if kind=='locality':
  for j,delta in [(3,'400 -54'),(4,'400 -54'),(5,'624 0'),(6,'712 -54')]:standalone=standalone.replace('class="diagram-unit locality-f'+str(j)+'"','class="diagram-unit locality-f'+str(j)+'" transform="translate('+delta+')"')
  standalone=standalone.replace('p3-hotspot"','p3-hotspot" visibility="hidden"')
 if kind=='ada':standalone=standalone.replace('provider ada-group-a"','provider ada-group-a" opacity="0"')
 (d/'assets/diagram-on-slide.svg').write_text(standalone,encoding='utf-8')
 newmap.append({'folder':folder,'section':'part3-'+str(len(newmap)).zfill(2),'part':3,'role':'part-divider' if divider else 'content','title':title,'sources':'; '.join('['+REF[k]['title']+']('+REF[k]['url']+')' for k in keys),'references':[REF[k] for k in keys],'assets':['diagram-on-slide.svg'],'source_images':[DATA['images'][k] for k in keys if k in DATA['images']],'source_file':DATA['source'],'source_sha256':DATA['sourceHash'],'source_scene_indices':indices,'page':17+len(newmap),'reveal_stages':len(cues)})
 story.append('## Slide '+str(16+len(newmap))+'. '+title+'\n\n'+meaning+'\n\n'+control+'\n\n');figures.append('## Slide '+str(16+len(newmap))+'. '+title+'\n\n'+refs+'\n\n[Editable diagram](slides/'+folder+'/assets/diagram-on-slide.svg).\n\n')
p=R/'slides/manifest.json';old=json.loads(p.read_text());assert len(old) in [22,32];order=old[:16]+[s[0] for s in SPECS];p.write_text(json.dumps(order,indent=2)+'\n',encoding='utf-8')
p=R/'slides/content-map.json';cm=json.loads(p.read_text(encoding='utf-8'));cm=[x for x in cm if x['folder'] in old[:16]]+newmap;p.write_text(json.dumps(cm,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
refs=existing[:]
for v in REF.values():
 if not any(x['title']==v['title'] for x in refs):refs.append(v)
(R/'slides/references.json').write_text(json.dumps(refs,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(R/'shared/references.md').write_text('# Tài liệu tham chiếu\n\n'+'\n\n'.join('['+v['title']+']('+v['url']+'). '+str(v['year'])+'.' for v in refs)+'\n',encoding='utf-8')
p=R/'shared/layout.html';t=p.read_text(encoding='utf-8').replace('18 topics and three part openers','28 topics and three part openers')
if 'href="slides/part3-theme.css"' not in t:t=t.replace('<link rel="stylesheet" href="slides/motion.css">','<link rel="stylesheet" href="slides/motion.css">\n  <link rel="stylesheet" href="slides/part3-theme.css">')
p.write_text(t,encoding='utf-8')
p=R/'presentation.js';t=p.read_text(encoding='utf-8');t=t.replace("indices.length ? `${visible.size} / ${indices.length} reveals` : 'Opening slide'","`Slide ${h + 1} / ${slides.length}` + (indices.length ? ` · Step ${visible.size} / ${indices.length}` : '')");assert 'Slide ${h + 1} / ${slides.length}' in t;p.write_text(t,encoding='utf-8')
p=R/'slides/00-introduction/script.md';t=p.read_text(encoding='utf-8').replace('Bài dựa trên bốn tài liệu trong project, gồm hai bài năm 2019 về kiến trúc và hai bài năm 2026 về khảo sát cùng phân tích chi phí.','Bài bắt đầu từ các tài liệu về kiến trúc, khảo sát và phân tích chi phí trong project, sau đó mở rộng sang các nghiên cứu mới về stateful serverless, runtime, AI và cách tổ chức workflow.');p.write_text(t,encoding='utf-8')
for filename,blocks in [('storyboard.md',story),('diagram-sources.md',figures)]:
 p=R/filename;t=p.read_text(encoding='utf-8');t=re.split(r'^## Slide 17\.',t,flags=re.M)[0];t=t.replace('22 slide','32 slide').replace('18 slide nội dung','28 slide nội dung');p.write_text(t+'\n'+''.join(blocks),encoding='utf-8')
p=R/'README.md';t=p.read_text(encoding='utf-8').replace('18 slide nội dung','28 slide nội dung').replace('5 slide Modern Serverless Optimization','15 slide Future Directions & Open Research Problems').replace('22 trang','32 trang')
if '64 trạng thái được gom thành 16 slide' not in t:t+='\nPart 3 được thay bằng nội dung của Serverless_Presentation_part3.html: 64 trạng thái được gom thành 16 slide (trang 17–32), gồm một trang mở đầu. Footer và thanh điều khiển đánh số theo slide; Step chỉ biểu diễn bước animation. Hình nguồn nằm trong assets/part3-papers, ánh xạ trạng thái trong slides/content-map.json.\n'
p.write_text(t,encoding='utf-8')
p=R/'design.md';t=p.read_text(encoding='utf-8').replace('18 slide nội dung','28 slide nội dung')
if 'Thay toàn bộ Part 3 cũ bằng 16 slide' not in t:t+='\nPart 3 hiện tại dùng chung nền trắng, khung, màu compute/state/provider và typography với Part 1–2. Thay toàn bộ Part 3 cũ bằng 16 slide được gom từ file nguồn; các trạng thái so sánh là animation trong cùng slide.\n'
p.write_text(t,encoding='utf-8')
p=R/'shared/script-intro.md';t=p.read_text(encoding='utf-8').replace('Phần III giải thích thêm ở tầng scheduling và nối đến các hướng tối ưu.','Phần III nối các giới hạn với hướng phát triển và câu hỏi nghiên cứu: stateful data access, runtime, AI/GPU, isolation, scheduling, data-flow và adaptive fusion.');p.write_text(t,encoding='utf-8')
(R/'qa/part3-import/logical-slide-map.json').write_text(json.dumps(newmap,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Replaced Part 3: 64 source states mapped to 16 logical slides; total 32 slides.')