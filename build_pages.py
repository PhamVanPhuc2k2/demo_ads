"""Builds chuyen-muc.html and chi-tiet.html (run after build.py, reuses index.html header/footer)."""
import html,json,re
E=html.escape
ROOT='/home/phamvanphuc/tnp/demo_ads/'
A=json.load(open(ROOT+'assets/arts.json'))
idx=open(ROOT+'index.html',encoding='utf8').read()

def th(i): return f'<div class="thumb"><img loading="lazy" src="{A[i]["img"]}" alt=""></div>'
def art(i,cls='',d=False,meta='',href='chi-tiet.html'):
    t=E(A[i]['t']); m=f'<div class="meta">{E(meta)}</div>' if meta else ''
    p='<p>Tóm tắt nội dung bài viết hiển thị tại đây, giúp người đọc nắm nhanh thông tin chính của bài.</p>' if d else ''
    if 'row' in cls: return f'<a class="art {cls}" href="{href}">{th(i)}<div><h3>{t}</h3>{m}{p}</div></a>'
    return f'<a class="art {cls}" href="{href}">{th(i)}<h3>{t}</h3>{p}{m}</a>'

class Page:
    def __init__(s): s.pos=[]
    def slot(s,id,name,cls,inner,extra=''):
        s.pos.append(('pr',id,name,cls))
        return f'<div class="tp tinbaipr {cls} {extra}" id="{id}" name="{E(name)}">{inner}</div>'
    def dad(s,id,name,size,cls):
        s.pos.append(('desktop',id,name,size))
        sp=f'<span>{size}</span>' if size else ''
        el=f'<div class="ad {cls} displayads zone-desktop hide_mb" id="{id}" name="{E(name)}"><div><b>{E(name)}</b>{sp}</div></div>'
        return f'<div class="sticky-zone hide_mb">{el}</div>' if id=='sticky-right-1' else el
    def mad(s,id,name,size,cls):
        s.pos.append(('mobile',id,name,size))
        sp=f'<span>{size}</span>' if size else ''
        return f'<div class="ad {cls} displayads zone-mobile hide_pc" id="{id}" name="{E(name)}"><div><b>{E(name)}</b>{sp}</div></div>'
    def ad(s,zone,name,size,cls,env='desktop'):
        id=f'zone-{zone}'; s.pos.append((env,id,name,size))
        vis='hide_mb' if env=='desktop' else 'hide_pc'
        return f'<div class="ad {cls} displayads zone-{env} {vis}" id="{id}" name="{E(name)}"><div><b>{E(name)}</b><span>Zone {zone} · {size}</span></div></div>'
    def pr(s,id,name,typ,inner):
        return f'<div class="pr">{inner}</div>'
    def menu(s,cur):
        g={}
        for e,i,n,z in s.pos: g.setdefault(e,[]).append((i,n,z))
        ORD_D=['floating-left','floating-right','top-banner','right-1','right-2','right-3','sticky-right-1','sticky-right-2','detail-banner-1','tvc-video','detail-banner-2','native-ads','detail-banner-3','bottom-banner','popup']
        ORD_M=['m-top','m-center-1','m-center-2','m-detail-banner-1','m-tvc-video','m-inpage','m-detail-banner-2','m-natives-ads','m-detail-banner-3','m-medium']
        for k,o in (('desktop',ORD_D),('mobile',ORD_M)):
            if k in g: g[k].sort(key=lambda t:o.index(t[0]) if t[0] in o else 99)
        m='<h4>Trang</h4>'+''.join(f'<a href="{h}" class="{"cur" if h==cur else ""}">{n}</a>' for h,n in [('index.html','Trang chủ'),('chuyen-muc.html','Chuyên mục (trang mẫu)'),('tieu-muc.html','Tiểu mục (trang mẫu)'),('chi-tiet.html','Chi tiết bài viết')])
        m+='<h4>Display ads · Desktop</h4><a href="?type=zone-desktop">Tất cả vị trí desktop</a>'+''.join(f'<a href="#{i}">{E(n)}<small>{E(z)}</small></a>' for i,n,z in g.get('desktop',[]))
        m+='<h4>Display ads · Mobile</h4><a href="?type=zone-mobile">Tất cả vị trí mobile</a>'+''.join(f'<a href="#{i}">{E(n)}<small>{E(z)}</small></a>' for i,n,z in g.get('mobile',[]))
        if 'pr' in g: m+='<h4>Tin bài PR</h4><a href="?type=tinbaipr">Tất cả tin bài PR</a>'+''.join(f'<a href="#{i}">{E(n)}</a>' for i,n,z in g['pr'])
        return m

def shell(title,page,main,cur,mob,nav_on):
    h=idx.replace('<body class="pg-home">','<body>')
    h=h.replace('<li class="on home">','<li class="home">').replace('<li class="on">','<li class="">').replace(f'<li class=""><a href="{SLUG.get(nav_on,"#")}.html">{nav_on}</a>',f'<li class="on"><a href="{SLUG.get(nav_on,"#")}.html">{nav_on}</a>',1)
    h=re.sub(r'<title>.*?</title>',f'<title>{E(title)}</title>',h)
    h=re.sub(r'(<aside id="leftMenu">).*?(</aside>)',lambda m:m.group(1)+page.menu(cur)+m.group(2),h,flags=re.S)
    h=h.replace('<span class="tit">Demo ads · Dân Việt<small>Trang chủ</small></span>',f'<span class="tit">Demo ads · Dân Việt<small>{E(title.split(" - ")[0])}</small></span>')
    h=h.replace('<a href="mobile.html">Mobile</a>',f'<a href="mobile.html?p={mob}">Mobile</a>')
    # swap everything between <main> and </main>
    h=re.sub(r'<main>.*?</main>',lambda m:'<main>'+main+'</main>',h,flags=re.S)
    # drop home-only zone-29 header + right-image + keep popup
    h=re.sub(r'<div class="ad masthead[^>]*id="zone-29".*?</div></div>','@@TOP@@',h,count=1,flags=re.S)
    return h

# ---------- shared header ad blocks live in main for these pages ----------
def finalize(h,top):
    h=h.replace('@@TOP@@',top)
    # right-image from home isn't a zone of these pages
    h=re.sub(r'(?s)</main>.*',lambda m:m.group(0),h)
    head,sep,tail=h.partition('</main>')
    tail=re.sub(r'<div class="ad displayads zone-desktop hide_mb (?:right|left)-image[^>]*>.*?</div></div>','',tail,flags=re.S)
    h=head+sep+tail
    return h

# ================= CATEGORIES =================
CATS=[
('chuyen-muc','Thể thao',['U17 World Cup 2026','Bóng chuyền','Bóng đá','Chuyển nhượng','Bên lề','Các môn khác','Phía sau'],[34,51,8,58,12,50,22,33,46,14,44,11,43]),
]
MENU_ALL=['Thời sự','Thế giới','Nhà nông','Hội và Cuộc sống','Kinh tế','Nhà đất','Thể thao','Pháp luật','Văn hóa - Giải trí','Xã hội','Bạn đọc','Media','Chuyển động Sài Gòn','Gia đình','Công nghệ']
_OLD=['Thời sự','Thế giới','Nhà nông','Hội và Cuộc sống','Đại đoàn kết dân tộc','Kinh tế','Thể thao','Văn hóa - Giải trí','Xã hội','Bạn đọc','Nhà đất','Media','Pháp luật','Dân Việt trò chuyện','Gia đình','Đông Tây - Kim Cổ','Khoa học Công nghệ','Radio Nông dân']
SLUG={t:'chuyen-muc' for t in MENU_ALL}
SLUG['Trang chủ']='index'
def sk(c,env='desktop'): return c
def skin_right(page):
    page.pos.append(('desktop','floating-right','Floating Right','160x600'))
    return '<div class="ad displayads zone-desktop hide_mb right-image side-skin" id="floating-right" name="Floating Right"><div><b>Floating Right</b><span>160x600</span></div></div>'
def skin_left(page):
    page.pos.append(('desktop','floating-left','Floating Left','160x600'))
    return '<div class="ad displayads zone-desktop hide_mb left-image side-skin" id="floating-left" name="Floating Left"><div><b>Floating Left</b><span>160x600</span></div></div>'
def floating(page): return ''
def mobile_fixed(page):
    page.pos.append(('mobile','floating-ball-m','Mobile banner nổi (floating, ước đoán)','80 x 80'))
    page.pos.append(('mobile','catfish-m','Mobile banner dính đáy (ước đoán)','320 x 50'))
    return ('<div class="float-ball float-m displayads zone-mobile hide_pc ad" id="floating-ball-m" name="Mobile banner nổi (floating)"><button aria-label="Đóng" onclick="this.parentNode.remove()">×</button><div><b>QC</b><span>floating</span></div></div>'
            '<div class="ad catfish-m displayads zone-mobile hide_pc" id="catfish-m" name="Mobile banner dính đáy"><div><b>Mobile catfish</b><span>320 x 50 · dính đáy</span></div></div>')
def ticker_html():
    return '<div class="ticker2"><span class="tk-l">⚡ Chủ đề nóng</span><div class="tk-i">'+''.join(f'<a href="#">{E(t)}</a>' for t in ['Đưa Nghị quyết 57 vào cuộc sống','Mối họa ốc sên châu Phi','Diễn đàn Bộ Công an - Trung ương Hội Nông dân Việt Nam lắng nghe nông dân nói'])+'</div></div>'
def cat_head(title,subs):
    return f'<div class="cat-head"><h1>{E(title)}</h1>'+''.join(f'<a href="#">{E(s)}</a>' for s in subs)+'</div>'

def dn_carousel(ids):
    cards=''.join(f'<a class="dn-card" href="chi-tiet.html">{th(i)}<b>{E(A[i]["t"])}</b><em>💬 {n}</em></a>' for i,n in zip(ids,(6,21,3)))
    return f'<section class="dn-c"><h3>Tin đọc nhiều</h3><div class="dn-row">{cards}</div><span class="dn-prev">‹</span><span class="dn-next">›</span></section>'
def dn_side(ids):
    return '<div class="docnhieu-s"><h4>☆ Tin đọc nhiều</h4><ol>'+''.join(f'<li><span class="n">{n+1}</span><a href="chi-tiet.html"><b>{E(A[i]["t"])}</b>{th(i)}</a></li>' for n,i in enumerate(ids))+'</ol></div>'

def build_cat(slug,title,subs,ids,kind='cm'):
    c=Page()
    K='CHUYÊN MỤC' if kind=='cm' else 'TIỂU MỤC'; cls='top-chuyenmuc' if kind=='cm' else 'top-tieumuc'; P=kind
    top77=c.dad('top-banner','Top Banner','1920x250 , 980x250','masthead')
    b87=b35=''
    left36=skin_left(c)
    right=skin_right(c); fl=''
    m79=c.mad('m-top','Top Banner','640x320','m-top'); mc1=c.mad('m-center-1','Center Banner 1','','m-center'); mc2=''; mbot=c.mad('m-medium','Medium Banner','','m-center')
    z62=c.dad('right-1','Right 1','300x250','mrec')
    r2=c.dad('right-2','Right 2','300x600','big'); r3=c.dad('right-3','Right 3','300x600','big')
    z86=c.dad('sticky-right-1','Sticky Right 1','300x600','big sticky-ad')
    z71=z31=z34=''
    z33=c.dad('bottom-banner','Bottom Banner','980x90','center')
    sp='<div class="pr" id="boxphiasau"><div><small>Chuyên mục tài trợ</small><b>PHÍA SAU</b></div></div>'
    main_a=f'<a class="ch-main" href="chi-tiet.html">{th(ids[0])}<span class="cl">{E(title)}</span><h2>{E(A[ids[0]]["t"])}</h2><p>Tóm tắt nội dung bài viết hiển thị tại đây, giúp người đọc nắm nhanh thông tin chính của bài viết nổi bật nhất của chuyên mục.</p></a>'
    side_a=lambda i:f'<a href="chi-tiet.html">{th(i)}<div><h3>{E(A[i]["t"])}</h3><span class="cl">{E(title)}</span></div></a>'
    sl=(lambda id,nm,inner: c.slot(id,nm,cls,inner)) if kind=='tm' else (lambda id,nm,inner: f'<div class="tp">{inner}</div>')
    hero=('<div class="cat-hero o0">'+sl(f'{P}-top1',f'TOP 1 {K}',main_a)
          +'<div class="ch-side">'+sl(f'{P}-top2-1',f'TOP 2 {K}',side_a(ids[1]))+sl(f'{P}-top2-2',f'TOP 2 {K}',side_a(ids[2]))+'</div></div>')
    top3=c.slot(f'{P}-top3',f'TOP 3 {K}',cls,art(ids[3],'row big-row',True,title),'o3 top3')
    listing=''
    for n,i in enumerate(ids[4:13]):
        listing+=art(i,'row big-row',True,title)
    more='<div class="more o7"><button class="btn-g">Xem thêm</button></div>'
    side_c='<div class="side-date">Thứ Ba, ngày 01/12/2026</div>'+z62+r2+r3+z86+dn_side((38,39,40,41,42))
    tk=ticker_html().replace('class="ticker2"','class="ticker2 o2"')
    page_title=title if kind=='cm' else title
    main_c=f'''<div class="wrap pad30">
 {b87}{b35}{m79}
 {cat_head(title,subs).replace('class="cat-head"','class="cat-head tm"') if kind=='tm' else cat_head(title,subs)}
 {left36}{right}
 <div class="two"><div class="stack flexcol">{hero}{dn_carousel((43,12,15)).replace('class="dn-c"','class="dn-c o1"')}{tk}{top3}{mc1.replace('class="ad ','class="ad o-mc1 ')}{sp.replace('class="pr"','class="pr o4"')}<section class="stream o5">{listing}</section><div class="o6">{mbot}</div>{more}{z31.replace('class="ad ','class="ad o8 ')}</div><aside class="col-ads">{side_c}</aside></div>
 {z33}{z34}
</div>{fl}'''
    pc=shell(f'Demo vị trí quảng cáo {"chuyên mục" if kind=="cm" else "tiểu mục"} {title} - Dân Việt',c,main_c,slug+'.html',slug,'Thể thao' if kind=='cm' else 'Thời sự')
    open(ROOT+slug+'.html','w',encoding='utf8').write(finalize(pc,top77))

for s,t,sb,ids in CATS: build_cat(s,t,sb,ids)
build_cat('tieu-muc','Hồ sơ - Tư liệu độc quyền',[],[56,17,66,19,20,21,23,41,38,57,59,27,64],kind='tm')

# ================= DETAIL =================
d=Page()
top73=d.dad('top-banner','Top Banner','1920x250 , 980x250','masthead')
m60=d.mad('m-top','Top Banner','640x320','m-top')
z62d=d.dad('right-1','Right 1','300x250','mrec')
z71d=d.dad('right-2','Right 2','300x600','big'); z63=d.dad('right-3','Right 3','300x600','big')
z31d=d.dad('sticky-right-1','Sticky Right 1','300x600','big sticky-ad')
z54=d.dad('detail-banner-1','DETAIL ARTICLE BANNER 1','660 X 250 , 660 X 150','inread')
tvc=d.dad('tvc-video','TVC Video INSTREAM VIDEO','','inread tvc')
z65=d.dad('detail-banner-2','DETAIL ARTICLE BANNER 2','660 X 250 , 660 X 150','inread')
z52=d.dad('detail-banner-3','DETAIL ARTICLE BANNER 3','660 X 250 , 660 X 150','inread')
z33d=d.dad('bottom-banner','Bottom Banner','980x90','center')
mb1=d.mad('m-detail-banner-1','DETAIL ARTICLE BANNER 1','','m-wide')
mtvc=d.mad('m-tvc-video','TVC Video INSTREAM VIDEO','','m-wide')
minp=d.mad('m-inpage','INPAGE','','m-inpage')
mb2=d.mad('m-detail-banner-2','DETAIL ARTICLE BANNER 2','','m-wide')
mnat=d.mad('m-natives-ads','NATIVES ADS','300 X 250','m-natives')
mb3=d.mad('m-detail-banner-3','DETAIL ARTICLE BANNER 3','','m-wide')
fl=''; skl=skin_left(d); skr=skin_right(d)
box_pr=d.pr('boxtaitro-bai','Box tài trợ cuối bài','boxtaitro','<b>Box tài trợ nội dung</b><br><small>Tin bài + logo nhà tài trợ</small>')

P=['Sáng 1/12, tại Hà Nội, Hội nghị toàn quốc về vị trí việc làm, xây dựng đội ngũ cán bộ, công chức, viên chức và quản lý biên chế đã diễn ra với sự tham dự của lãnh đạo Đảng, Nhà nước.',
'Hội nghị được tổ chức theo hình thức trực tiếp kết hợp trực tuyến tới hàng nghìn điểm cầu tại các ban, bộ, ngành, tổ chức chính trị - xã hội ở Trung ương và các tỉnh, thành phố, xã, phường, đặc khu trên cả nước.',
'Theo báo cáo, các bộ, ngành và địa phương cần hoàn thành phương án biên chế giai đoạn 2027-2031 trước ngày 5/12, làm căn cứ để tính ngược nhu cầu nhân lực theo từng nhiệm vụ.',
'Kết luận của Bộ Chính trị nêu rõ, bảo đảm sự thống nhất giữa cơ cấu tổ chức, chức năng nhiệm vụ và số lượng người làm việc; kiên quyết loại bỏ tình trạng "một người làm nhiều việc nhưng không rõ trách nhiệm".',
'Nhiều đại biểu đề xuất cần có cơ chế đãi ngộ tương xứng để thu hút người tài, đồng thời tăng cường kiểm tra, giám sát việc thực hiện để tránh tình trạng hình thức.',
'Hội nghị cũng thảo luận các giải pháp về đào tạo, bồi dưỡng đội ngũ cán bộ cơ sở, đặc biệt ở cấp xã sau sắp xếp đơn vị hành chính.',
'(Nội dung bài viết trên chỉ mang tính minh họa cho trang demo vị trí quảng cáo.)']
body=z54+f'<p>{E(P[0])}</p>'+mtvc+f'<p>{E(P[1])}</p>'+''.join(f'<p>{E(x)}</p>' for x in P[2:4])+minp
body+=f'<figure><img loading="lazy" src="{A[0]["img"]}" alt=""><figcaption>Hội nghị toàn quốc về vị trí việc làm, xây dựng đội ngũ cán bộ và quản lý biên chế diễn ra sáng 1/12. Ảnh: Dân Việt</figcaption></figure>'+tvc
body+=''.join(f'<p>{E(x)}</p>' for x in P[4:])
refs='<div class="box-related"><h2>Tham khảo thêm</h2>'+''.join(art(i,'row') for i in (52,24,25))+'</div>'
tags=''.join(f'<a class="chip" href="#">{E(t)}</a>' for t in ['biên chế','vị trí việc làm','cán bộ','Hội nghị toàn quốc'])
def native(id,title,items,cols=2):
    cards=''.join(f'<a class="nv-c" href="#">{th(i)}<b>{E(A[i]["t"])}</b><em>{sp}</em></a>' for i,sp in items)
    return d.pr(id,'Native ads - '+title+' (mgid, ước đoán)','boxtaitro native',f'<div class="nv-h"><h3>{E(title)}</h3><span class="mg">mgid ▷</span></div><div class="nv-g">{cards}</div>')
samecat=('<section class="samecat"><h2 class="b-h">Tin cùng chuyên mục</h2><div class="sc-grid">'+''.join(art(i) for i in (28,35,44,15))+'</div></section>')
d.pos.append(('desktop','native-ads','NATIVE ADS','600 X 300'))
nv1=('<div class="pr native displayads zone-desktop hide_mb" id="native-ads" name="NATIVE ADS"><div class="nv-h"><h3>Tin Quảng Cáo</h3><span class="mg">mgid ▷</span></div><div class="nv-g">'+''.join(f'<a class="nv-c" href="#">{th(i)}<b>{E(A[i]["t"])}</b><em>{sp}</em></a>' for i,sp in [(63,'VPBANK'),(77,'SÂM NHUNG ĐẠI BỔ'),(78,'VPBANK'),(65,'VPBANK')])+'</div></div>')
nv2=''
more_r=('<section class="noibat"><h2 class="b-h g">Tin nổi bật</h2>'+art(62,'lg',True,'')+''.join(art(i,'row big-row',False,'Thời sự') for i in (43,12,15,44))+'</section>')
share_bar='<div class="share-bar"><span class="sh-fb">f Chia sẻ</span><i class="tw">t</i><i class="in">in</i></div>'
tags_bar='<div class="kw"><span>Từ khóa:</span>'+''.join(f'<a href="#">{E(t)}</a>' for t in ['Tổng Bí thư','Chủ tịch nước Tô Lâm','Bộ Chính trị','phương án biên chế'])+'</div>'
fbbox='<div class="fb-box"><p>Mời các bạn đồng hành cùng báo Dân Việt trên mạng xã hội Facebook để nhanh chóng cập nhật những tin tức mới và chính xác nhất.</p><div class="fb-card"><div class="fb-av">D</div><div><b>Báo Dân Việt</b><span>Theo dõi Trang</span></div></div></div>'
comments='<div class="cmt"><h3>Ý kiến ( 0 )</h3><div class="cmt-in">Chia sẻ ý kiến của bạn</div></div>'
after=share_bar+tags_bar+fbbox+comments
article=f'''<article class="detail">
<div class="m-date">🕘 Thứ ba, ngày 01/12/2026 09:05 GMT+7</div>
<h1>{E(A[0]["t"])}</h1>
<div class="byline"><span class="au">👤 <b>Hoàng Thành</b></span><span class="dt">🕘 Thứ ba, 01/12/2026 09:05 GMT+7</span></div>
<p class="sapo">Tổng Bí thư, Chủ tịch nước, Thủ tướng Chính phủ, Chủ tịch Quốc hội và Thường trực Ban Bí thư chủ trì hội nghị toàn quốc về hoàn thiện hệ thống vị trí việc làm trong hệ thống chính trị gắn với xây dựng đội ngũ cán bộ và quản lý biên chế.</p>
<div class="share"><span class="sh-fb">f Chia sẻ</span><span class="sh-cm">💬 Bình luận 0</span><span class="sh-gn">Dân Việt trên <b>Google</b> News</span></div>
<ul class="rel-line"><li><a href="#">Bộ Chính trị yêu cầu hoàn thành phương án biên chế giai đoạn 2027-2031 trước ngày 5/12</a></li></ul>
<div class="ban-m">{mb1}</div>
<div class="body">{body}</div>
{z65}{mb2}
{refs}
{after}
</article>'''
def rank_img(i,n): return f'<li><span class="n">{n}</span><a href="#"><b>{E(A[i]["t"])}</b>{th(i)}</a></li>'
rank_box='<div class="docnhieu-s"><h4>☆ Tin đọc nhiều</h4><ol>'+''.join(rank_img(i,n+1) for n,i in enumerate((38,39,40,41,42)))+'</ol></div>'
side_d='<div class="side-date">Thứ Ba, ngày 01/12/2026</div>'+z62d+z71d+z63+z31d+rank_box
main_d=f'''<div class="wrap">
 {m60}
 {ticker_html().replace('ticker2','ticker2 t-art')}
 <div class="pad30">{cat_head('Thời sự',['Kính đa tròng','Chính trị','Nóng 24/7','Hồ sơ - Tư liệu','Bảo vệ nền tảng tư tưởng của Đảng'])}</div>
 <div class="art-two pad30"><div class="stack">{article}{nv1}{mnat}{z52}{mb3}{box_pr}{samecat}{more_r}</div><aside class="col-ads">{side_d}</aside></div>
 {z33d}
</div>{skl}{skr}'''
pd=shell('Demo vị trí quảng cáo chi tiết bài viết - Dân Việt',d,main_d,'chi-tiet.html','chi-tiet','Thời sự')
open(ROOT+'chi-tiet.html','w',encoding='utf8').write(finalize(pd,top73))


# ================= patch index: links to new pages =================
h=idx
h=re.sub(r'(<aside id="leftMenu">)',r'\1<h4>Trang</h4><a href="index.html" class="cur">Trang chủ</a><a href="chuyen-muc.html">Chuyên mục (trang mẫu)</a><a href="tieu-muc.html">Tiểu mục (trang mẫu)</a><a href="chi-tiet.html">Chi tiết bài viết</a>',h,count=1) if 'Chuyên mục (Thể thao)' not in h else h
h=h.replace('<a class="art" href="#">','<a class="art" href="chi-tiet.html">').replace('<a class="art lg" href="#">','<a class="art lg" href="chi-tiet.html">')
h=re.sub(r'<a class="(art [^"]*)" href="#">',r'<a class="\1" href="chi-tiet.html">',h)

h=h.replace('<a href="mobile.html">Mobile</a>','<a href="mobile.html?p=index">Mobile</a>')
open(ROOT+'index.html','w',encoding='utf8').write(h)
print('pages built',len(CATS)+2)
